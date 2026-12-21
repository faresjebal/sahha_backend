#!/usr/bin/env python3
"""Attach the issued hostname certificate to the existing managed Nginx site."""
from dataclasses import dataclass
import hashlib
import importlib.util
import os
from pathlib import Path
import stat
import subprocess
import sys

HTTP_SHA256 = 'ffe0b465e084c85c8b84a84427eb78436d5429fcfa4862ea6dd37a1c6dd1dbe1'


def reviewed_http():
    path = Path(__file__).with_name('azure_http.py')
    if hashlib.sha256(path.read_bytes()).hexdigest() != HTTP_SHA256:
        raise ValueError('Upload both reviewed HTTP and HTTPS helpers; companion differs.')
    name = '_sahha_https_reviewed_http'
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    return module


try:
    http = reviewed_http()
except (OSError, ValueError):
    if __name__ == '__main__':
        print('STOP: upload both reviewed HTTP and HTTPS helpers before setup.', file=sys.stderr)
        raise SystemExit(1)
    raise
HOST = http.HOST


@dataclass(frozen=True)
class Layout:
    base: http.Layout = http.Layout()
    certificates: Path = Path('/etc/letsencrypt')

    @property
    def hook(self):
        return self.certificates/'renewal-hooks/deploy/50-sahha-nginx-reload'


def configuration(large_hash=False):
    prefix = 'server_names_hash_bucket_size 128;\n' if large_hash else ''
    return prefix + rf'''# Sahha managed HTTPS frontend and Gateway edge.
map $http_upgrade $sahha_connection_upgrade {{
    default upgrade;
    '' close;
}}

server {{
    listen 80;
    listen [::]:80;
    server_name {HOST};
    server_tokens off;
    access_log off;

    location ^~ /.well-known/acme-challenge/ {{
        root /var/www/sahha-acme;
        default_type text/plain;
        try_files $uri =404;
    }}
    location / {{
        return 308 https://{HOST}$request_uri;
    }}
}}

server {{
    listen 443 ssl;
    listen [::]:443 ssl;
    server_name {HOST};
    server_tokens off;
    access_log off;
    ssl_certificate /etc/letsencrypt/live/{HOST}/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/{HOST}/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_session_cache shared:SahhaTLS:10m;
    ssl_session_timeout 1d;
    ssl_session_tickets off;
    client_max_body_size 12m;
    add_header X-Content-Type-Options nosniff always;
    add_header X-Frame-Options DENY always;
    add_header Referrer-Policy no-referrer always;
    add_header Cache-Control no-store always;

    root /opt/sahha/current/frontend;
    index index.html;

    location ^~ /.well-known/acme-challenge/ {{
        root /var/www/sahha-acme;
        default_type text/plain;
        try_files $uri =404;
    }}

    location ^~ /api/ {{
        proxy_pass http://127.0.0.1:8079;
        proxy_http_version 1.1;
        proxy_set_header Host {HOST};
        proxy_set_header Forwarded '';
        proxy_set_header X-Forwarded-For $remote_addr;
        proxy_set_header X-Forwarded-Host {HOST};
        proxy_set_header X-Forwarded-Proto https;
        proxy_set_header X-Forwarded-Port 443;
        proxy_set_header X-Forwarded-Prefix '';
        proxy_set_header X-Forwarded-Ssl '';
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $sahha_connection_upgrade;
        proxy_connect_timeout 5s;
        proxy_read_timeout 75s;
        proxy_send_timeout 75s;
        proxy_buffering off;
        proxy_cache off;
    }}

    location = /actuator {{ return 404; }}
    location ^~ /actuator/ {{ return 404; }}
    location = /eureka {{ return 404; }}
    location ^~ /eureka/ {{ return 404; }}
    location ~ /\. {{ return 404; }}
    location /assets/ {{ try_files $uri =404; }}
    location / {{ try_files $uri /index.html =503; }}
}}
'''


def renewal_hook():
    return f'''#!/bin/sh
set -eu
if [ "${{RENEWED_LINEAGE:-}}" != "/etc/letsencrypt/live/{HOST}" ]; then
    exit 0
fi
/usr/sbin/nginx -t >/dev/null 2>&1
/usr/bin/systemctl reload nginx.service
'''


def read_ascii(path):
    return path.read_bytes().decode('ascii')


def require_directory(path):
    info = path.lstat()
    http.require(stat.S_ISDIR(info.st_mode) and info.st_uid == 0 and info.st_gid == 0
                 and not stat.S_IMODE(info.st_mode) & 0o022,
                 'Certificate directory ownership, permissions or type is unsafe.')


def check_certificates(layout):
    root = layout.certificates
    for path in (root, root/'live', root/'live'/HOST, root/'archive', root/'archive'/HOST):
        require_directory(path)
    archive = (root/'archive'/HOST).resolve(strict=True)
    for name, mode in (('fullchain.pem', 0o644), ('privkey.pem', 0o600)):
        path = root/'live'/HOST/name
        link = path.lstat()
        http.require(link.st_uid == 0 and link.st_gid == 0 and stat.S_ISLNK(link.st_mode),
                     'Certificate lineage is not a root-owned Certbot link.')
        resolved = path.resolve(strict=True)
        http.require(resolved.parent == archive, 'Certificate link leaves its managed archive.')
        http.check_path(resolved, mode=mode)
    certificate = root/'live'/HOST/'fullchain.pem'
    http.command(['/usr/bin/openssl', 'x509', '-in', str(certificate), '-noout', '-checkend', '86400'],
                 'Certificate validity check')
    status = http.command(['/usr/bin/openssl', 'x509', '-in', str(certificate), '-noout', '-checkhost', HOST],
                          'Certificate hostname check')
    http.require('does match certificate' in status and HOST in status,
                 'The certificate does not match the fixed public hostname.')


def install(layout=Layout()):
    http.preflight(layout.base)
    check_certificates(layout)
    site = layout.base.site
    http.check_path(site)
    previous = read_ascii(site)
    known = (http.configuration(), http.configuration(True), configuration(), configuration(True))
    http.require(previous in known, 'Existing managed site differs; HTTPS setup preserved it.')
    large_hash = previous.startswith('server_names_hash_bucket_size 128;\n')
    expected = configuration(large_hash)
    hook = layout.hook
    expected_hook = renewal_hook()
    for directory in (hook.parent.parent, hook.parent):
        require_directory(directory)
    if os.path.lexists(hook):
        http.check_path(hook, mode=0o755)
        http.require(read_ascii(hook) == expected_hook,
                     'Existing renewal hook differs; nothing replaced.')
    created_hook = not os.path.lexists(hook)
    changed_site = previous != expected
    try:
        if created_hook:
            http.write_new(hook, expected_hook)
            hook.chmod(0o755)
        http.check_path(hook, mode=0o755)
        http.require(read_ascii(hook) == expected_hook, 'Renewal hook readback failed.')
        http.command(['/bin/sh', '-n', str(hook)], 'Renewal hook shell syntax check')
        if changed_site:
            http.replace_managed(site, previous, expected)
        http.command(['/usr/sbin/nginx', '-t'], 'HTTPS configuration and certificate/key check')
        http.command(['/usr/bin/env', 'RENEWED_LINEAGE=/etc/letsencrypt/live/'+HOST,
                      '/bin/sh', str(hook)], 'HTTPS reload through renewal hook')
        http.command(['/usr/bin/systemctl', 'enable', '--now', 'certbot.timer'], 'Certificate renewal timer activation')
    except Exception:
        rollback_failed = False
        if changed_site and site.is_file() and read_ascii(site) == expected:
            http.replace_managed(site, expected, previous)
            try:
                http.command(['/usr/sbin/nginx', '-t'], 'Rollback configuration check')
                http.command(['/usr/bin/systemctl', 'reload', 'nginx.service'], 'Rollback reload')
            except Exception:
                rollback_failed = True
        if created_hook and hook.is_file() and not hook.is_symlink() and read_ascii(hook) == expected_hook:
            hook.unlink()
        if rollback_failed:
            raise ValueError('HTTPS setup failed; prior site restored on disk but rollback reload needs inspection.') from None
        raise
    print('PASS: HTTPS site installed/retained; certificate/key configuration validated and Nginx reloaded.')
    print('PASS: targeted root-owned renewal reload hook installed/retained; certbot.timer enabled/started.')
    print('Frontend release path and loopback Gateway/API/WebSocket routing are configured.')


def main():
    if sys.argv[1:]:
        print('STOP: fixed HTTPS setup accepts no arguments.', file=sys.stderr)
        return 1
    try:
        install()
    except ValueError as error:
        print('STOP: ' + str(error), file=sys.stderr)
        return 1
    except (OSError, UnicodeError, subprocess.SubprocessError):
        print('STOP: HTTPS setup failed on a required file/path; raw contents suppressed.', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
