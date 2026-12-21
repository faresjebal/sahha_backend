#!/usr/bin/env python3
"""Prepare only the fixed HTTP-01 bootstrap site on the named demo VM."""
from dataclasses import dataclass
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys
import tempfile

HOST = 'sahha-demo-fares.spaincentral.cloudapp.azure.com'
PROBE = 'sahha-acme-ready\n'


@dataclass(frozen=True)
class Layout:
    nginx: Path = Path('/etc/nginx')
    www: Path = Path('/var/www')

    @property
    def site(self):
        return self.nginx/'conf.d/sahha-demo.conf'

    @property
    def webroot(self):
        return self.www/'sahha-acme'

    @property
    def challenge(self):
        return self.webroot/'.well-known/acme-challenge'


def configuration(large_hash=False):
    prefix = 'server_names_hash_bucket_size 128;\n' if large_hash else ''
    return prefix + f'''# Sahha HTTP-01 bootstrap; HTTPS application publication is a later step.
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
        return 503;
    }}
}}
'''


def require(condition, message):
    if not condition:
        raise ValueError(message)


class HostnameHashError(ValueError):
    """Nginx explicitly rejected the bucket size for its configured hostnames."""


def diagnostic_hint(stderr):
    text = stderr.lower()
    categories = (
        ('server_names_hash_bucket_size', 'hostname hash bucket is too small or duplicated'),
        ('server_names_hash_max_size', 'hostname hash table limit reached'),
        ('conflicting server name', 'conflicting hostname in another server block'),
        ('duplicate', 'duplicate configuration directive or listener'),
        ('unknown directive', 'unsupported configuration directive'),
        ('not allowed here', 'directive in an invalid context'),
        ('permission denied', 'configuration or webroot permission denied'),
        ('address already in use', 'listener address already in use'),
        ('no such file', 'required configuration path missing'),
        ('unexpected', 'configuration syntax error'),
    )
    hints = [label for marker, label in categories if marker in text]
    match = re.search(r'/etc/nginx/conf\.d/sahha-demo\.conf:(\d+)', stderr)
    if match:
        hints.append('managed site line ' + match[1])
    return '; '.join(hints) or 'unclassified native configuration error'


def check_path(path, *, directory=False, mode=0o644):
    info = path.lstat()
    require((stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode))
            and info.st_uid == 0 and info.st_gid == 0 and stat.S_IMODE(info.st_mode) == mode
            and (directory or info.st_nlink == 1),
            'Unexpected owner, mode, type or link at a managed HTTP path; existing files retained.')


def command(arguments, label):
    result = subprocess.run(arguments, capture_output=True, text=True, timeout=30,
                            env={'PATH': '/usr/sbin:/usr/bin:/sbin:/bin', 'LC_ALL': 'C'})
    stderr = result.stderr.lower()
    if result.returncode != 0 or 'conflicting server name' in stderr:
        message = label + ' failed (exit ' + str(result.returncode) + '): ' + diagnostic_hint(result.stderr)
        message += '. Raw diagnostics suppressed.'
        if 'could not build server_names_hash' in stderr and 'server_names_hash_bucket_size' in stderr:
            raise HostnameHashError(message)
        raise ValueError(message)
    return result.stdout


def preflight(layout):
    require(sys.platform == 'linux' and os.geteuid() == 0
            and socket.gethostname().split('.')[0] == 'sahha-demo-vm',
            'Run with sudo on sahha-demo-vm only.')
    require(Path('/usr/sbin/nginx').is_file() and Path('/usr/bin/certbot').is_file(),
            'Install the native Nginx and Certbot packages first.')
    for directory in (layout.nginx, layout.nginx/'conf.d', layout.www):
        check_path(directory, directory=True, mode=0o755)
    check_path(layout.nginx/'nginx.conf')
    text = (layout.nginx/'nginx.conf').read_text(encoding='utf-8')
    require(re.search(r'(?m)^\s*include\s+/etc/nginx/conf\.d/\*\.conf\s*;', text),
            'The expected Ubuntu conf.d include is absent; inspect before changing Nginx.')
    require(command(['/usr/bin/systemctl', 'show', 'nginx.service', '-p', 'ActiveState', '--value'],
                    'Nginx state query').strip() == 'active', 'Nginx is not active; inspect service startup first.')
    command(['/usr/sbin/nginx', '-t'], 'Existing Nginx configuration test')


def write_new(path, content):
    descriptor, temporary = tempfile.mkstemp(prefix='.sahha-http-', dir=path.parent)
    temporary = Path(temporary)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            if hasattr(os, 'fchmod'):
                os.fchmod(stream.fileno(), 0o644)
            else:
                os.chmod(temporary, 0o644)  # Fixture support only; CLI refuses Windows.
            stream.write(content.encode('ascii'))
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, path, follow_symlinks=False)
    finally:
        temporary.unlink(missing_ok=True)


def replace_managed(path, previous, content):
    check_path(path)
    require(path.read_text(encoding='ascii') == previous, 'Managed site changed concurrently; nothing replaced.')
    descriptor, temporary = tempfile.mkstemp(prefix='.sahha-http-', dir=path.parent)
    temporary = Path(temporary)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            if hasattr(os, 'fchmod'):
                os.fchmod(stream.fileno(), 0o644)
            else:
                os.chmod(temporary, 0o644)
            stream.write(content.encode('ascii'))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def install(layout=Layout()):
    preflight(layout)
    expected = configuration()
    original = None
    if os.path.lexists(layout.site):
        check_path(layout.site)
        original = layout.site.read_text(encoding='ascii')
        require(original in (configuration(), configuration(large_hash=True)),
                'Existing Sahha Nginx configuration differs; nothing replaced.')
        expected = original
    probe = layout.challenge/'sahha-connectivity-check'
    # Check every existing managed object before creating anything.
    for directory in (layout.webroot, layout.webroot/'.well-known', layout.challenge):
        if os.path.lexists(directory):
            check_path(directory, directory=True, mode=0o755)
    if os.path.lexists(probe):
        check_path(probe)
        require(probe.read_text(encoding='ascii') == PROBE, 'Existing connectivity probe differs; nothing replaced.')
    for directory in (layout.webroot, layout.webroot/'.well-known', layout.challenge):
        if not os.path.lexists(directory):
            directory.mkdir(mode=0o755)
            directory.chmod(0o755)
        check_path(directory, directory=True, mode=0o755)
    if not os.path.lexists(probe):
        write_new(probe, PROBE)
    created_site = not os.path.lexists(layout.site)
    if created_site:
        write_new(layout.site, expected)
    try:
        check_path(layout.site)
        require(layout.site.read_text(encoding='ascii') == expected, 'Managed site readback failed.')
        check_path(probe)
        require(probe.read_text(encoding='ascii') == PROBE, 'Probe readback failed.')
        try:
            command(['/usr/sbin/nginx', '-t'], 'Staged Nginx configuration test')
        except HostnameHashError:
            require(expected == configuration(), 'Nginx hostname hash still fails with a 128-byte bucket.')
            larger = configuration(large_hash=True)
            replace_managed(layout.site, expected, larger)
            expected = larger
            print('Nginx reported insufficient hostname hash space; retrying this managed site with bucket size 128.')
            command(['/usr/sbin/nginx', '-t'], 'Adjusted Nginx configuration test')
        command(['/usr/bin/systemctl', 'reload', 'nginx.service'], 'Nginx reload')
    except Exception:
        # Only remove the new file this invocation created; no pre-existing site
        # or package configuration is deleted or rewritten.
        if created_site and layout.site.is_file() and not layout.site.is_symlink():
            if layout.site.read_text(encoding='ascii') == expected:
                layout.site.unlink()
        elif original is not None and expected != original:
            replace_managed(layout.site, expected, original)
        raise
    print('PASS: fixed hostname HTTP-01 site installed/retained; nginx -t and reload succeeded.')
    print('PASS: ACME connectivity probe prepared with root-owned directories/files.')
    print('HTTP application requests return 503 until HTTPS publication is configured.')


def main():
    if sys.argv[1:]:
        print('STOP: this fixed HTTP setup command accepts no arguments.', file=sys.stderr)
        return 1
    try:
        install()
    except ValueError as error:
        print('STOP: ' + str(error), file=sys.stderr)
        return 1
    except (OSError, UnicodeError, subprocess.SubprocessError):
        print('STOP: HTTP setup unavailable; raw file/service diagnostics suppressed.', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
