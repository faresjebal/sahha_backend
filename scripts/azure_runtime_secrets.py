#!/usr/bin/env python3
"""Prepare per-service private properties from existing named-VM credentials.

No credential rotation, daemon configuration change, service start or publication.
Future systemd units must LoadCredential only their own properties file.
"""
import argparse
import base64
from dataclasses import dataclass
import hmac
import json
import os
from pathlib import Path
import re
import shlex
import socket
import ssl
import stat
import subprocess
import sys
import tempfile

SERVICES = ('auth', 'organisation', 'patient', 'scheduling', 'clinical',
            'communication', 'notification', 'file', 'audit')
KAFKA_SERVICES = SERVICES[:-1]
ACCOUNTS = SERVICES + ('gateway', 'discovery', 'config')
BUCKET = 'sahha-medical-files'
OPENSSL = Path('/usr/bin/openssl')
MAIL_KEYS = frozenset(('sahha.auth.mail.enabled', 'sahha.auth.mail.from-name',
    'sahha.auth.mail.from-email', 'sahha.auth.mail.frontend-base-url',
    'spring.mail.host', 'spring.mail.port', 'spring.mail.username', 'spring.mail.password',
    'spring.mail.protocol', 'spring.mail.properties.mail.smtp.auth',
    'spring.mail.properties.mail.smtp.starttls.enable',
    'spring.mail.properties.mail.smtp.starttls.required'))
MAIL_ORIGIN = 'https://sahha-demo-fares.spaincentral.cloudapp.azure.com'


@dataclass(frozen=True)
class Paths:
    runtime: Path = Path('/etc/sahha/services')
    database: Path = Path('/etc/sahha/database')
    kafka: Path = Path('/etc/sahha/kafka-services')
    redis: Path = Path('/etc/redis/redis.conf')
    storage: Path = Path('/etc/seaweedfs/s3.json')
    ca: Path = Path('/etc/kafka/tls/ca.crt')


class SetupError(Exception):
    """Only fixed diagnostics and public service names may be displayed."""


def require(condition, message):
    if not condition:
        raise SetupError(message)


def group_id(name):
    import grp
    return grp.getgrnam(name).gr_gid


def validate_info(info, *, group=0, mode=0o600, directory=False):
    kind = stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode)
    require(kind and info.st_uid == 0 and info.st_gid == group
            and stat.S_IMODE(info.st_mode) == mode
            and (directory or info.st_nlink == 1),
            'Unexpected source/target ownership, mode, type or link; nothing replaced.')


def require_path(path, *, group='root', mode=0o600, directory=False):
    validate_info(path.lstat(), group=group_id(group), mode=mode, directory=directory)


def read_protected(path, *, group='root', mode=0o600, limit=65536):
    # Validate the opened object as well as refusing symlinks before opening.
    require_path(path, group=group, mode=mode)
    descriptor = os.open(path, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0))
    with os.fdopen(descriptor, 'r', encoding='utf-8', newline='') as stream:
        validate_info(os.fstat(stream.fileno()), group=group_id(group), mode=mode)
        content = stream.read(limit + 1)
    require(len(content) <= limit, 'Protected source is unexpectedly large.')
    return content


def check_identities():
    import grp
    import pwd
    uids, gids = set(), set()
    for service in ACCOUNTS:
        name = 'sahha-' + service
        entry = pwd.getpwnam(name)
        group = grp.getgrgid(entry.pw_gid)
        require(entry.pw_uid > 0 and entry.pw_gid > 0
                and entry.pw_uid not in uids and entry.pw_gid not in gids
                and entry.pw_dir == '/nonexistent' and entry.pw_shell == '/usr/sbin/nologin'
                and group.gr_name == name and set(group.gr_mem) <= {name}
                and set(os.getgrouplist(name, entry.pw_gid)) == {entry.pw_gid},
                'Unexpected application identity or extra group; accounts not changed.')
        uids.add(entry.pw_uid)
        gids.add(entry.pw_gid)


def preflight(paths):
    require(sys.platform == 'linux', 'Run with sudo on sahha-demo-vm only.')
    require(os.geteuid() == 0 and socket.gethostname().split('.')[0] == 'sahha-demo-vm',
            'Run with sudo on sahha-demo-vm only.')
    check_identities()
    for directory in (paths.runtime.parent, paths.runtime, paths.database, paths.kafka):
        require_path(directory, mode=0o700, directory=True)
    require_path(paths.storage.parent, group='seaweedfs', mode=0o750, directory=True)
    require_path(paths.ca.parent, group='kafka', mode=0o750, directory=True)


def hex_secret(value, length=64):
    require(isinstance(value, str) and re.fullmatch('[0-9a-f]{' + str(length) + '}', value),
            'Unexpected saved credential format; no credentials changed.')
    return value


def database_settings(service, content):
    prefix = service.upper() + '_DB_'
    url = 'jdbc:postgresql://127.0.0.1:5432/sahha_' + service
    username = 'sahha_' + service + '_app'
    lines = content.splitlines()
    require(len(lines) == 3 and lines[2].startswith(prefix + 'PASSWORD='),
            'Unexpected database source structure.')
    password = hex_secret(lines[2][len(prefix + 'PASSWORD='):])
    expected = f'{prefix}URL={url}\n{prefix}USERNAME={username}\n{prefix}PASSWORD={password}\n'
    require(hmac.compare_digest(content, expected), 'Database source differs from the existing service contract.')
    return {'spring.datasource.url': url, 'spring.datasource.username': username,
            'spring.datasource.password': password,
            'spring.datasource.hikari.pool-name': 'Sahha' + service.capitalize() + 'Pool',
            'spring.datasource.hikari.maximum-pool-size': '5',
            'spring.datasource.hikari.minimum-idle': '1',
            'spring.jpa.hibernate.ddl-auto': 'validate', 'spring.jpa.open-in-view': 'false',
            'spring.jpa.properties.hibernate.jdbc.time_zone': 'UTC',
            'spring.flyway.enabled': 'true', 'spring.flyway.locations': 'classpath:db/migration',
            'spring.flyway.validate-on-migrate': 'true'}


def redis_password(content):
    passwords = []
    for line in content.splitlines():
        fields = line.strip().split(None, 1)
        if not fields or fields[0].startswith('#'):
            continue
        directive = fields[0].lower()
        require(directive not in ('include', 'aclfile', 'user'),
                'Redis includes or ACL directives need review; existing configuration preserved.')
        if directive == 'requirepass':
            tokens = shlex.split(line, comments=True, posix=True)
            require(len(tokens) == 2, 'Unexpected Redis password directive.')
            passwords.append(hex_secret(tokens[1]))
    require(len(passwords) == 1, 'Expected one existing Redis requirepass directive.')
    return passwords[0]


def storage_settings(content):
    identities = json.loads(content)['identities']
    require(isinstance(identities, list) and len(identities) == 1,
            'Expected the existing single bucket-scoped storage identity.')
    identity = identities[0]
    require(identity['name'] == 'sahha-file-service' and identity['actions'] == ['Admin:' + BUCKET]
            and len(identity['credentials']) == 1, 'Unexpected storage identity or bucket scope.')
    pair = identity['credentials'][0]
    return {'sahha.file.storage.provider': 'seaweedfs',
            'sahha.file.storage.endpoint': 'http://127.0.0.1:8333',
            'sahha.file.storage.region': 'us-east-1', 'sahha.file.storage.bucket': BUCKET,
            'sahha.file.storage.access-key': hex_secret(pair['accessKey'], 32),
            'sahha.file.storage.secret-key': hex_secret(pair['secretKey'])}


def public_ca(content):
    certificate = content.strip() + '\n'
    require(re.fullmatch(r'-----BEGIN CERTIFICATE-----\n(?:[A-Za-z0-9+/=]+\n)+-----END CERTIFICATE-----\n', certificate),
            'Expected exactly one public CA certificate, without private material.')
    try:
        ssl.create_default_context(cadata=certificate)
    except (ssl.SSLError, ValueError):
        raise SetupError('Public CA certificate cannot be loaded; raw diagnostics suppressed.') from None
    return certificate


def openssl(arguments, data):
    environment = {key: os.environ[key] for key in ('PATH', 'SystemRoot', 'WINDIR', 'TEMP', 'TMP') if key in os.environ}
    try:
        result = subprocess.run([str(OPENSSL), *arguments], input=data,
                                capture_output=True, timeout=20, env={**environment, 'LC_ALL': 'C'})
    except (OSError, subprocess.SubprocessError):
        raise SetupError('Key validation unavailable; raw diagnostics suppressed.') from None
    require(result.returncode == 0, 'Key validation failed; existing files preserved; raw diagnostics suppressed.')
    return result.stdout


def signing_settings(content):
    names = ('AUTH_JWT_EPHEMERAL_KEY_ENABLED', 'AUTH_JWT_PRIVATE_KEY_BASE64', 'AUTH_JWT_PUBLIC_KEY_BASE64')
    lines = content.splitlines()
    require(len(lines) == 3, 'Unexpected Auth signing source structure.')
    values = []
    for name, line in zip(names, lines):
        key, separator, value = line.partition('=')
        require(key == name and separator == '=', 'Unexpected Auth signing source fields.')
        values.append(value)
    require(values[0] == 'false' and content == ''.join(f'{name}={value}\n' for name, value in zip(names, values)),
            'Auth signing keys must retain their canonical non-ephemeral settings.')
    private = base64.b64decode(values[1], validate=True)
    public = base64.b64decode(values[2], validate=True)
    require(1000 <= len(private) <= 20000 and 200 <= len(public) <= 10000
            and base64.b64encode(private).decode('ascii') == values[1]
            and base64.b64encode(public).decode('ascii') == values[2], 'Unexpected signing-key encoding.')
    canonical = openssl(['pkcs8', '-topk8', '-nocrypt', '-inform', 'DER', '-outform', 'DER'], private)
    require(hmac.compare_digest(canonical, private), 'Expected unencrypted PKCS#8 signing key.')
    openssl(['rsa', '-inform', 'DER', '-check', '-noout'], private)
    derived = openssl(['pkey', '-inform', 'DER', '-pubout', '-outform', 'DER'], private)
    require(hmac.compare_digest(derived, public), 'Existing signing-key pair does not match.')
    details = openssl(['rsa', '-pubin', '-inform', 'DER', '-text', '-noout'], public)
    bits = re.search(rb'Public-Key:\s*\((\d+) bit\)', details)
    require(bits is not None and int(bits.group(1)) >= 2048, 'Existing RSA signing keys must be at least 2048 bits.')
    return {'sahha.auth.jwt.ephemeral-key-enabled': 'false',
            'sahha.auth.jwt.private-key-base64': values[1], 'sahha.auth.jwt.public-key-base64': values[2]}


def validate_mail_settings(values):
    require(isinstance(values, dict) and set(values) == MAIL_KEYS,
            'Incomplete or unexpected Auth mail settings; contents suppressed.')
    require(all(isinstance(value, str) and 0 < len(value) <= 4096
                and value == value.strip() and '${' not in value
                and all(32 <= ord(character) < 127 for character in value)
                for value in values.values()), 'Invalid Auth mail value; contents suppressed.')
    fixed = {'sahha.auth.mail.enabled': 'true', 'sahha.auth.mail.frontend-base-url': MAIL_ORIGIN,
             'spring.mail.host': 'smtp-relay.brevo.com', 'spring.mail.port': '587',
             'spring.mail.protocol': 'smtp', 'spring.mail.properties.mail.smtp.auth': 'true',
             'spring.mail.properties.mail.smtp.starttls.enable': 'true',
             'spring.mail.properties.mail.smtp.starttls.required': 'true'}
    require(all(values[key] == value for key, value in fixed.items()),
            'Auth mail must use the reviewed HTTPS origin and authenticated Brevo STARTTLS.')
    require(re.fullmatch(r'[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+', values['sahha.auth.mail.from-email']) is not None
            and not values['sahha.auth.mail.from-email'].endswith(('.invalid', '.test')),
            'A configured sender address is required; contents suppressed.')
    require(not any(values[key].lower().startswith(('replace-', 'your-'))
                    for key in ('spring.mail.username', 'spring.mail.password', 'sahha.auth.mail.from-email')),
            'Mail placeholders are not valid credentials; contents suppressed.')
    return dict(values)


def retained_mail_settings(content):
    """Retain only the reviewed root-owned Auth mail fields across later init/check.

    Other runtime credentials are still independently derived from their sources
    and byte-compared by prepare; SMTP fields never flow into other services.
    """
    values = {}
    for line in content.splitlines():
        key, separator, raw = line.partition('=')
        if not key.startswith(('sahha.auth.mail.', 'spring.mail.')):
            continue
        require(separator and key in MAIL_KEYS and key not in values,
                'Unexpected or duplicate Auth mail property; contents suppressed.')
        value, index = '', 0
        while index < len(raw):
            if raw[index] == '\\':
                index += 1
                require(index < len(raw) and raw[index] == '\\',
                        'Unexpected Auth mail escaping; contents suppressed.')
            value += raw[index]
            index += 1
        values[key] = value
    return validate_mail_settings(values) if values else {}


def compose(paths):
    results = {service: database_settings(service, read_protected(paths.database / (service + '.env')))
               for service in SERVICES}
    require(len({settings['spring.datasource.password'] for settings in results.values()}) == len(SERVICES),
            'Existing database passwords must be independent.')
    ca = public_ca(read_protected(paths.ca, group='kafka', mode=0o640))
    passwords = []
    for service in KAFKA_SERVICES:
        directory = paths.kafka / service
        require_path(directory, mode=0o700, directory=True)
        password = hex_secret(read_protected(directory / 'password'))
        passwords.append(password)
        results[service].update({
            'spring.kafka.bootstrap-servers': '127.0.0.1:9092',
            'spring.kafka.properties.security.protocol': 'SASL_SSL',
            'spring.kafka.properties.sasl.mechanism': 'SCRAM-SHA-512',
            'spring.kafka.properties.sasl.jaas.config':
                'org.apache.kafka.common.security.scram.ScramLoginModule required '
                f'username="sahha-{service}-service" password="{password}";',
            'spring.kafka.properties.ssl.truststore.type': 'PEM',
            'spring.kafka.properties.ssl.truststore.certificates': ca,
            'spring.kafka.properties.ssl.endpoint.identification.algorithm': 'https'})
    require(len(set(passwords)) == len(KAFKA_SERVICES), 'Existing Kafka passwords must be independent.')
    redis = redis_password(read_protected(paths.redis, group='redis', mode=0o640, limit=1048576))
    for service in ('auth', 'communication'):
        results[service].update({'spring.data.redis.host': '127.0.0.1', 'spring.data.redis.port': '6379',
                                 'spring.data.redis.username': '', 'spring.data.redis.password': redis})
    results['file'].update(storage_settings(read_protected(paths.storage, group='seaweedfs', mode=0o640)))
    results['auth'].update(signing_settings(read_protected(paths.runtime / 'auth-signing.env')))
    auth_target = paths.runtime / 'auth-dependencies.properties'
    if os.path.lexists(auth_target):
        results['auth'].update(retained_mail_settings(read_protected(auth_target)))
    return results


def render(settings):
    def escape(value):
        require(isinstance(value, str) and all(character in '\n\r\t' or 32 <= ord(character) < 127 for character in value),
                'Unexpected property character; nothing written.')
        return value.replace('\\', '\\\\').replace('\n', '\\n').replace('\r', '\\r').replace('\t', '\\t')
    require(all(re.fullmatch(r'[a-z][a-z0-9._-]*', key) for key in settings), 'Unexpected property name.')
    return '# Private per-service runtime properties; keep outside release artifacts.\n' + ''.join(
        key + '=' + escape(settings[key]) + '\n' for key in sorted(settings))


def write_new(path, content):
    descriptor, temporary = tempfile.mkstemp(prefix='.runtime-secrets-', dir=path.parent)
    temporary = Path(temporary)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            if hasattr(os, 'fchmod'):
                os.fchmod(stream.fileno(), 0o600)
            else:
                os.chmod(temporary, 0o600)  # Windows fixtures only; CLI refuses Windows.
            stream.write(content.encode('ascii'))
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(temporary, path, follow_symlinks=False)
        except FileExistsError:
            raise SetupError('Runtime target appeared concurrently; existing file preserved.') from None
    finally:
        temporary.unlink(missing_ok=True)
    if hasattr(os, 'O_DIRECTORY'):
        descriptor = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)


def prepare(command, paths=Paths()):
    preflight(paths)
    contents = {service: render(values) for service, values in compose(paths).items()}
    targets = {service: paths.runtime / (service + '-dependencies.properties') for service in SERVICES}
    present = set()
    # Validate every pre-existing target before creating any missing file.
    for service, target in targets.items():
        if os.path.lexists(target):
            require(hmac.compare_digest(read_protected(target), contents[service]),
                    'Existing runtime settings differ; all existing files preserved.')
            present.add(service)
    require(command != 'verify' or len(present) == len(SERVICES), 'Runtime settings incomplete; verify creates nothing.')
    for service, target in targets.items():
        if command == 'init' and service not in present:
            write_new(target, contents[service])
            require(hmac.compare_digest(read_protected(target), contents[service]), 'Runtime readback differs; no file replaced.')
            action = 'created'
        else:
            action = 'retained' if service in present else 'absent (check only)'
        print(f'PASS: {service} private runtime settings {action}.')
    print('PASS: existing credentials validated; 9 databases, 8 Kafka identities, Redis only Auth/Communication, S3 only File.')
    print('Signing keys only in Auth settings. Source credentials unchanged; no service started.')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('check', 'init', 'verify'))
    args = parser.parse_args(argv)
    try:
        prepare(args.command)
        return 0
    except SetupError as error:
        print('STOP: ' + str(error), file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, TypeError, UnicodeError):
        # Never show arbitrary parser, OS or OpenSSL diagnostics with secret data.
        print('STOP: private runtime preparation failed; source credentials and existing targets preserved. '
              'Check the named VM, accounts, protected source files and expected credential formats.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
