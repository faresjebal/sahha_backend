#!/usr/bin/python3 -I
"""Fixed Sahha VM release boundary. Install/check do not activate applications.

Agent privilege: activate one strict release ID; never arbitrary paths/commands.
Code rollback does not reverse Flyway migrations or restore database contents.
"""
from contextlib import contextmanager, ExitStack
from dataclasses import dataclass
import hashlib
import http.client
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import signal
import socket
import ssl
import stat
import subprocess
import sys
import tempfile
import time

HOST = 'sahha-demo-fares.spaincentral.cloudapp.azure.com'
PORTS = {'discovery': 8761, 'config': 8888, 'auth': 8081, 'organisation': 8082,
         'patient': 8083, 'scheduling': 8084, 'clinical': 8085, 'communication': 8086,
         'notification': 8087, 'file': 8088, 'audit': 8089, 'gateway': 8079}
MODULES = {name: name+'-service' for name in PORTS}
MODULES.update(discovery='discovery-server', config='config-server', gateway='api-gateway')
UNITS = tuple('sahha-'+name+'.service' for name in PORTS)
BRANCHES = ('refs/heads/main', 'refs/heads/feature/organisation-service')
RELEASE_PATTERN = r'b[1-9][0-9]{0,19}-[0-9a-f]{12}'
ALLOWED = {'.html', '.js', '.css', '.svg', '.png', '.jpg', '.jpeg', '.webp', '.ico',
           '.woff', '.woff2', '.ttf', '.txt', '.json'}
MAX_FILE = 512*1024*1024
MAX_TOTAL = 3*1024*1024*1024
MAX_MANIFEST = 2*1024*1024
MAX_FILES = 5000
ENV = {'PATH': '/usr/sbin:/usr/bin:/sbin:/bin', 'LC_ALL': 'C', 'HOME': '/root'}
PRE_RESET_HELPER_SHA256 = '476d87ac31e3e8989ee4d9b6753e2da20ed458dd5859ef55d87640c74891b4af'
# Generated from the reviewed local definitions; tests tie these to their source.
DEFINITION_HASHES = {'/etc/sahha/services/discovery-platform.properties': 'cd08fb96c24fbb97cfcae98fffaed55cb6db8f5eff46a5958507286a3138bca2',
 '/etc/systemd/system/sahha-discovery.service': 'c9f17aaaad6058f3e3f0cd905a5db72e6ce2710c8e91f5ebff3eca71c7dd3c32',
 '/etc/sahha/services/config-platform.properties': '8233d623e876c13ef12ea1c73eebfd4f3a5eccef47b818afc83ffa7ce4c81e96',
 '/etc/systemd/system/sahha-config.service': 'e0c43deda69c45d052d0ac090cf11b38ef4a9baffc05068a9666acf78b693677',
 '/etc/sahha/services/auth-platform.properties': 'fa6c511e7d58bee4bce4a848012635b42f7dc66792f7752d6224e8edce3c0f05',
 '/etc/systemd/system/sahha-auth.service': '02820c80be4f7fcfde97ce21bbc07b166a98e06cf4be21be5f72d490e22a4757',
 '/etc/sahha/services/organisation-platform.properties': 'ca381c5076de6248669a1c0bdf71ed8792f0fde6e83b20e2f6fb0b5cf09b6de0',
 '/etc/systemd/system/sahha-organisation.service': 'cea476084bc6b2d1b0440f3fc82984753b5261b0a82b08c5fd95b875883a8f79',
 '/etc/sahha/services/patient-platform.properties': '29c601038fba112ef8fc13e3e9a16bd914ea66dcc9647f8c5a53db3d359320fd',
 '/etc/systemd/system/sahha-patient.service': 'c521c7e8ec74d0a744da9493af68657e98a03c3e3fc7ee906b0762479a5bc61b',
 '/etc/sahha/services/scheduling-platform.properties': '9eb03782b46fd4b68e4328a09535498bb82bf87547a57db3541a8556cd2c0b36',
 '/etc/systemd/system/sahha-scheduling.service': '1bfcedfd01d387752a250a20cd2f70b377addbd59fb497ff9d84bd32f22dc1e2',
 '/etc/sahha/services/clinical-platform.properties': '6c800a128c8c3828ecb39a7b7cde4a49c00710b673ba9a065fb7f94e16b33f4d',
 '/etc/systemd/system/sahha-clinical.service': 'bb85643c620f9d3ff7927aeb05c2a22ab684fe10931305d6b29baf99555a39b1',
 '/etc/sahha/services/communication-platform.properties': 'b9ec4ec56d72597ad1e82d447877df388215a1b652488bbf5edb0cb09f3ccfa8',
 '/etc/systemd/system/sahha-communication.service': '4af2240f113aacd1e5df6b5d79e9b71a60cb8bfd76b095c01cadaaf87350675a',
 '/etc/sahha/services/notification-platform.properties': '0d07ea1736b9cafa296bc80fe5f591f92b299565cd99293a1dee92368dbe2bf7',
 '/etc/systemd/system/sahha-notification.service': '9bb75ba569576c3dd6c2b589322909e022941f91c1770d326c02399127256b9e',
 '/etc/sahha/services/file-platform.properties': '8d216d06ac1878a52ad0fbdd784b0690c25b9f38583049f9e53bf6376508df76',
 '/etc/systemd/system/sahha-file.service': '4845e63feaeb170d62b1afbacb809421ac182b2ed8e4889ef4bc701ebf191c00',
 '/etc/sahha/services/audit-platform.properties': '1dfd2e3c13ec0931b5172b8d51f24c2aa7ebce066b52c570ddee8d9b51cad13a',
 '/etc/systemd/system/sahha-audit.service': '23b938b5369f7cccd6bfa9b2d21b0ec3af3361395279a5286e1c20ac2efe5044',
 '/etc/sahha/services/gateway-platform.properties': '53ebcc14520ad49dc1c925b2cbbbabe01c0a9ea0084d00d0a003e40906ffc96c',
 '/etc/systemd/system/sahha-gateway.service': '843522a002d1a12724c62e32d320c7b6a92c98136192d58e44d055f94fe5dac2'}
HTTPS_HASHES = ('01b2cf11f7a7943825b755077c3271609d56511b75661907afc0fd17b8ea920d', '328f2bcdabed703af429a38f492ee7bf50fa025a9d2876fb51184c94789d5d51')
ORIGIN_HASH = '33d9732c9081af27c4c42cdea12ff93bd10646e753b5294bc9095d5ce385355b'
SUDOERS = ('# Sahha agent may activate only a validated release ID.\n'
           'sahha-deploy ALL=(root) NOPASSWD: /usr/local/sbin/sahha-release '
           '^activate b[1-9][0-9]{0,19}-[0-9a-f]{12}$\n')


class ReleaseError(Exception):
    """Messages contain only fixed text and validated public service/release IDs."""


def require(condition, message):
    if not condition:
        raise ReleaseError(message)


@dataclass(frozen=True)
class Layout:
    base: Path = Path('/opt/sahha')
    staging: Path = Path('/var/lib/sahha-deploy/staging')
    helper: Path = Path('/usr/local/sbin/sahha-release')
    sudoers: Path = Path('/etc/sudoers.d/60-sahha-release')
    lock: Path = Path('/run/sahha-release.lock')

    @property
    def releases(self):
        return self.base/'releases'

    @property
    def current(self):
        return self.base/'current'


def command(arguments, label, timeout=90):
    try:
        result = subprocess.run(arguments, capture_output=True, text=True, timeout=timeout,
                                env=ENV, cwd='/', stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError):
        raise ReleaseError(label+' unavailable or timed out; raw diagnostics suppressed.') from None
    require(result.returncode == 0, label+' failed (exit '+str(result.returncode)+'); raw diagnostics suppressed.')
    return result.stdout


def metadata(info, uid, *, directory=False, mode=None):
    kind = stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode)
    require(kind and info.st_uid == uid and (uid != 0 or info.st_gid == 0)
            and not info.st_mode & (0o022 if uid == 0 else 0o002)
            and (directory or info.st_nlink == 1)
            and (mode is None or stat.S_IMODE(info.st_mode) == mode),
            'Unsafe release/configuration ownership, permissions, type or link.')


def protected_file(path, mode=0o644, limit=MAX_MANIFEST):
    try:
        metadata(path.lstat(), 0, mode=mode)
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb') as stream:
            metadata(os.fstat(stream.fileno()), 0, mode=mode)
            data = stream.read(limit+1)
    except (OSError, ReleaseError):
        # Called only for fixed administrative filenames, never artifact paths.
        raise ReleaseError('Protected-file type/owner/mode/read check failed: '+path.name) from None
    require(len(data) <= limit, 'Protected configuration exceeds its size limit.')
    return data


def root_directory(path):
    try:
        metadata(path.lstat(), 0, directory=True)
    except (OSError, ReleaseError):
        raise ReleaseError('Required root directory is missing or unsafe: '+path.as_posix()) from None


def unit_states():
    result = {}
    for name in PORTS:
        unit = 'sahha-'+name+'.service'
        output = command(['/usr/bin/systemctl', 'show', unit, '--no-pager',
                          '-p', 'FragmentPath', '-p', 'DropInPaths', '-p', 'NeedDaemonReload',
                          '-p', 'UnitFileState', '-p', 'ActiveState'], 'Definition inspection for '+name)
        fields = dict(line.split('=', 1) for line in output.splitlines() if '=' in line)
        require(fields.get('FragmentPath') == '/etc/systemd/system/'+unit
                and fields.get('DropInPaths') == '' and fields.get('NeedDaemonReload') == 'no'
                and fields.get('UnitFileState') in ('enabled', 'disabled')
                and fields.get('ActiveState') in ('active', 'inactive', 'failed'),
                'Unexpected loaded definition/state for '+name+'; no application changed.')
        result[name] = fields
    return result


def preflight(layout):
    require(sys.platform == 'linux' and os.geteuid() == 0
            and socket.gethostname().split('.')[0] == 'sahha-demo-vm',
            'Run with sudo on sahha-demo-vm only.')
    import pwd
    account = pwd.getpwnam('sahha-deploy')
    require(account.pw_uid > 0 and account.pw_dir == '/var/lib/sahha-deploy'
            and account.pw_shell == '/usr/sbin/nologin'
            and os.getgrouplist(account.pw_name, account.pw_gid) == [account.pw_gid],
            'Unexpected deployment identity or supplemental groups.')
    for directory in ('/', '/usr', '/usr/local', '/usr/local/sbin', '/etc', '/etc/sudoers.d',
                      '/etc/systemd', '/etc/systemd/system', '/etc/sahha', '/etc/sahha/services',
                      '/etc/nginx', '/etc/nginx/conf.d', '/var', '/var/lib', '/run', '/opt'):
        root_directory(Path(directory))
    root_directory(layout.base)
    root_directory(layout.releases)
    for directory in (layout.staging.parent, layout.staging):
        metadata(directory.lstat(), account.pw_uid, directory=True)
    require(len(DEFINITION_HASHES) == 24 and len(HTTPS_HASHES) == 2, 'Reviewed definition pins are incomplete.')
    for filename, digest in DEFINITION_HASHES.items():
        path = Path(filename)
        mode = 0o600 if path.suffix == '.properties' else 0o644
        require(hashlib.sha256(protected_file(path, mode)).hexdigest() == digest,
                'Installed application definition differs: '+path.name)
    origin = Path('/etc/sahha/services/public-origin.properties')
    require(hashlib.sha256(protected_file(origin, 0o600)).hexdigest() == ORIGIN_HASH,
            'Shared public origin differs; no application changed.')
    for service in tuple(PORTS)[2:-1]:
        metadata(Path('/etc/sahha/services/'+service+'-dependencies.properties').lstat(), 0, mode=0o600)
    site = protected_file(Path('/etc/nginx/conf.d/sahha-demo.conf'))
    require(hashlib.sha256(site).hexdigest() in HTTPS_HASHES,
            'Managed HTTPS site differs; no application changed.')
    command(['/usr/sbin/nginx', '-t'], 'HTTPS configuration validation', 15)
    command(['/usr/bin/systemctl', 'is-active', '--quiet', 'nginx.service'], 'Nginx state check', 15)
    return account.pw_uid, unit_states()


@contextmanager
def release_lock(path):
    import fcntl
    fd = os.open(path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    try:
        metadata(os.fstat(fd), 0, mode=0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ReleaseError('Another release operation is running; nothing changed.') from None
        yield
    finally:
        os.close(fd)


def atomic_new(path, data, mode):
    fd, temporary = tempfile.mkstemp(prefix='.sahha-install-', dir=path.parent)
    temporary = Path(temporary)
    try:
        with os.fdopen(fd, 'wb') as stream:
            os.fchmod(stream.fileno(), mode)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, path, follow_symlinks=False)
    finally:
        temporary.unlink(missing_ok=True)


def atomic_replace(path, expected, data, mode):
    """Replace only reviewed bytes in an already verified root-owned directory."""
    require(protected_file(path, mode) == expected, 'Helper changed concurrently; existing file preserved.')
    fd, temporary = tempfile.mkstemp(prefix='.sahha-upgrade-', dir=path.parent)
    temporary = Path(temporary)
    try:
        with os.fdopen(fd, 'wb') as stream:
            os.fchmod(stream.fileno(), mode)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        require(protected_file(path, mode) == expected, 'Helper changed concurrently; existing file preserved.')
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def install(layout):
    require(os.environ.get('SUDO_USER') != 'sahha-deploy', 'Agent cannot install or edit its privilege boundary.')
    code = Path(__file__).read_bytes()
    require(code.startswith(b'#!/usr/bin/python3 -I\n'), 'Isolated Python entry point is required.')
    expected = ((layout.helper, code, 0o755), (layout.sudoers, SUDOERS.encode('ascii'), 0o440))
    previous = None
    for path, content, mode in expected:
        if os.path.lexists(path):
            existing = protected_file(path, mode)
            if path == layout.helper and existing != content and hashlib.sha256(existing).hexdigest() == PRE_RESET_HELPER_SHA256:
                previous = existing
            else:
                require(existing == content, 'Existing helper/sudo policy differs; preserved.')
    version = command(['/usr/bin/sudo', '-V'], 'Sudo version check', 15)
    match = re.search(r'Sudo version (\d+)\.(\d+)\.(\d+)', version)
    require(match and tuple(map(int, match.groups())) >= (1, 9, 10),
            'Sudo 1.9.10 or newer is required for the exact argument expression.')
    with tempfile.TemporaryDirectory(prefix='sahha-sudo-review-', dir='/run') as review:
        path = Path(review)/'policy'
        path.write_bytes(SUDOERS.encode('ascii'))
        os.chmod(path, 0o440)
        command(['/usr/sbin/visudo', '-cf', str(path)], 'Narrow sudo policy validation', 15)
    filesystem_probe()
    created = []
    upgraded = False
    try:
        for path, data, mode in expected:
            if not os.path.lexists(path):
                atomic_new(path, data, mode)
                created.append(path)
        command(['/usr/sbin/visudo', '-c'], 'Complete sudo configuration validation', 15)
        if previous is not None:
            atomic_replace(layout.helper, previous, code, 0o755)
            upgraded = True
        check_installed(layout)
    except Exception:
        if upgraded:
            try:
                atomic_replace(layout.helper, code, previous, 0o755)
            except Exception:
                raise ReleaseError('Helper upgrade failed and prior-version recovery needs inspection.') from None
        for path in reversed(created):
            path.unlink()
        raise
    if upgraded:
        print('PASS: reviewed prior release helper upgraded with the first-start reset fix.')
    print('PASS: isolated root-owned release helper and exact-argument sudo policy installed/retained.')
    print('PASS: twelve loaded unit/settings definitions, shared origin and HTTPS edge match the reviewed policy.')
    print('No application was enabled/started; no release was copied or promoted.')


def check_installed(layout):
    require(protected_file(layout.helper, 0o755) == Path(__file__).read_bytes(),
            'Installed release helper differs from the reviewed source.')
    require(protected_file(layout.sudoers, 0o440) == SUDOERS.encode('ascii'), 'Installed sudo policy differs.')


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'Duplicate JSON member in release manifest.')
        result[key] = value
    return result


def parse_manifest(data, release_id):
    require(re.fullmatch(RELEASE_PATTERN, release_id) and len(data) <= MAX_MANIFEST,
            'Invalid release ID or oversized manifest.')
    manifest = json.loads(data.decode('utf-8'), object_pairs_hook=unique_object)
    require(isinstance(manifest, dict) and set(manifest) ==
            {'schema', 'release_id', 'source_commit', 'source_branch', 'build_id', 'files'},
            'Unexpected release manifest structure.')
    commit, build = manifest['source_commit'], manifest['build_id']
    require(manifest['schema'] == 'sahha-release-v1' and manifest['release_id'] == release_id
            and isinstance(commit, str) and re.fullmatch('[0-9a-f]{40}', commit)
            and isinstance(build, str) and re.fullmatch('[1-9][0-9]{0,19}', build)
            and release_id == 'b'+build+'-'+commit[:12] and manifest['source_branch'] in BRANCHES,
            'Release identity/branch does not match the deployment contract.')
    files = manifest['files']
    require(isinstance(files, list) and 13 <= len(files) <= MAX_FILES, 'Unexpected release file count.')
    backend = {'backend/'+module+'.jar' for module in MODULES.values()}
    expected, directories, total = {}, set(), 0
    for entry in files:
        require(isinstance(entry, dict) and set(entry) == {'path', 'size', 'sha256'}, 'Invalid release file entry.')
        name, size, digest = entry['path'], entry['size'], entry['sha256']
        require(isinstance(name, str) and 0 < len(name) <= 240 and name not in expected
                and re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*(/[A-Za-z0-9_][A-Za-z0-9_.-]*)+', name),
                'Duplicate or unsafe release path.')
        path = PurePosixPath(name)
        require(len(path.parts) <= 12 and (name in backend or
                (path.parts[0] == 'frontend' and path.suffix.lower() in ALLOWED)), 'Unexpected release payload type.')
        require(type(size) is int and 0 <= size <= MAX_FILE and isinstance(digest, str)
                and re.fullmatch('[0-9a-f]{64}', digest), 'Invalid size/checksum in release manifest.')
        require(name not in backend or size > 4, 'Backend JAR is empty.')
        total += size
        require(total <= MAX_TOTAL, 'Release exceeds its total size limit.')
        expected[name] = entry
        directories.update(parent.as_posix() for parent in path.parents if parent.as_posix() != '.')
    require(backend.issubset(expected) and 'frontend/index.html' in expected
            and expected['frontend/index.html']['size'] > 0 and not directories.intersection(expected),
            'Release is incomplete or file/directory paths overlap.')
    return manifest, expected, directories, total


@contextmanager
def opened_directory(path, uid, *, parent_fd=None):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent_fd)
    try:
        metadata(os.fstat(fd), uid, directory=True)
        yield fd
    finally:
        os.close(fd)


@contextmanager
def opened_file(root_fd, relative, uid):
    with ExitStack() as stack:
        parts = PurePosixPath(relative).parts
        parent = root_fd
        for part in parts[:-1]:
            parent = stack.enter_context(opened_directory(part, uid, parent_fd=parent))
        fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        stream = stack.enter_context(os.fdopen(fd, 'rb'))
        metadata(os.fstat(fd), uid)
        yield stream


def inventory(fd, uid, expected, directories, prefix='', found=None):
    found = set() if found is None else found
    with os.scandir(fd) as entries:
        for entry in entries:
            name = prefix+entry.name
            require(name in expected or name == 'manifest.json' or name in directories,
                    'Release contains an unlisted file or directory.')
            info = entry.stat(follow_symlinks=False)
            if stat.S_ISDIR(info.st_mode):
                require(name in directories, 'Release directory is not in the manifest tree.')
                with opened_directory(entry.name, uid, parent_fd=fd) as child:
                    inventory(child, uid, expected, directories, name+'/', found)
            else:
                metadata(info, uid)
                require(name == 'manifest.json' or name in expected, 'Unexpected release leaf.')
                found.add(name)
    if not prefix:
        require(found == set(expected) | {'manifest.json'}, 'Release tree is incomplete.')


def stream_payload(stream, entry, destination=None):
    before = os.fstat(stream.fileno())
    require(before.st_size == entry['size'], 'Release input size differs from its manifest.')
    digest, remaining = hashlib.sha256(), entry['size']
    header = b''
    while remaining:
        block = stream.read(min(1024*1024, remaining))
        require(block, 'Release input was truncated during copy.')
        if not header:
            header = block[:4]
        digest.update(block)
        if destination is not None:
            destination.write(block)
        remaining -= len(block)
    require(not stream.read(1) and digest.hexdigest() == entry['sha256'], 'Release input checksum differs.')
    if entry['path'].startswith('backend/'):
        require(header == b'PK\x03\x04', 'Backend payload is not a JAR/ZIP file.')
    after = os.fstat(stream.fileno())
    require((before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns, before.st_ctime_ns, before.st_nlink) ==
            (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns, after.st_ctime_ns, after.st_nlink),
            'Release input changed during verification/copy.')


def inspect_open_release(fd, uid, release_id, destination=None):
    with opened_file(fd, 'manifest.json', uid) as stream:
        data = stream.read(MAX_MANIFEST+1)
    manifest, expected, directories, total = parse_manifest(data, release_id)
    inventory(fd, uid, expected, directories)
    if destination is not None:
        require(shutil.disk_usage(destination).free >= total + 512*1024*1024,
                'Insufficient release disk space; no application changed.')
    for name, entry in expected.items():
        with opened_file(fd, name, uid) as stream:
            if destination is None:
                stream_payload(stream, entry)
            else:
                target = destination.joinpath(*PurePosixPath(name).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open('xb') as output:
                    stream_payload(stream, entry, output)
                    output.flush()
                    os.fsync(output.fileno())
                os.chmod(target, 0o644)
    if destination is not None:
        with (destination/'manifest.json').open('xb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(destination/'manifest.json', 0o644)
        for directory in directories:
            os.chmod(destination/directory, 0o755)
    return manifest


def verified_release(layout, release_id):
    require(re.fullmatch(RELEASE_PATTERN, release_id), 'Invalid release ID.')
    with opened_directory(layout.releases/release_id, 0) as fd:
        return inspect_open_release(fd, 0, release_id)


def filesystem_probe():
    # Exercise the actual Linux FD boundary before granting agent sudo rights.
    # All fixtures live in this new root-only /run directory and contain no keys.
    with tempfile.TemporaryDirectory(prefix='sahha-release-fd-review-', dir='/run') as temporary:
        base = Path(temporary)
        source, target = base/'source', base/'copy'
        source.mkdir(mode=0o700)
        target.mkdir(mode=0o700)
        files = []
        for name in ['backend/'+value+'.jar' for value in MODULES.values()] + ['frontend/index.html']:
            path = source/name
            path.parent.mkdir(exist_ok=True)
            content = b'PK\x03\x04synthetic-review' if name.startswith('backend/') else b'<html>Synthetic</html>'
            path.write_bytes(content)
            os.chmod(path, 0o644)
            files.append({'path': name, 'size': len(content), 'sha256': hashlib.sha256(content).hexdigest()})
        manifest = {'schema': 'sahha-release-v1', 'release_id': 'b1-'+'0'*12, 'build_id': '1',
                    'source_commit': '0'*40, 'source_branch': BRANCHES[0], 'files': files}
        (source/'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
        os.chmod(source/'manifest.json', 0o644)
        with opened_directory(source, 0) as fd:
            inspect_open_release(fd, 0, manifest['release_id'], target)
        with opened_directory(target, 0) as fd:
            inspect_open_release(fd, 0, manifest['release_id'])
        leaf = source/'frontend/index.html'
        original = leaf.read_bytes()
        leaf.write_bytes(b'x'*len(original))
        with opened_directory(source, 0) as fd:
            try:
                inspect_open_release(fd, 0, manifest['release_id'])
            except ReleaseError:
                pass
            else:
                raise ReleaseError('Native checksum rejection probe failed.')
        leaf.unlink()
        os.symlink(target/'frontend/index.html', leaf)
        with opened_directory(source, 0) as fd:
            try:
                with opened_file(fd, 'frontend/index.html', 0):
                    pass
            except OSError:
                pass
            else:
                raise ReleaseError('Native symlink rejection probe failed.')
        leaf.unlink()
        os.link(target/'frontend/index.html', leaf)
        with opened_directory(source, 0) as fd:
            try:
                with opened_file(fd, 'frontend/index.html', 0):
                    pass
            except ReleaseError:
                pass
            else:
                raise ReleaseError('Native hard-link rejection probe failed.')
    print('PASS: native directory-FD copy, checksum and symlink/hard-link rejection probes.', flush=True)


def snapshot(layout, release_id, uid):
    target = layout.releases/release_id
    if os.path.lexists(target):
        existing = verified_release(layout, release_id)
        # A build ID is immutable. Do not silently reuse different bytes under
        # the same ID; a root administrator can recover a retained code release.
        if os.path.lexists(layout.staging/release_id) or os.environ.get('SUDO_USER') == 'sahha-deploy':
            with opened_directory(layout.staging.parent, uid) as home:
                with opened_directory(layout.staging.name, uid, parent_fd=home) as staging:
                    with opened_directory(release_id, uid, parent_fd=staging) as fd:
                        with opened_file(fd, 'manifest.json', uid) as stream:
                            staged, _, _, _ = parse_manifest(stream.read(MAX_MANIFEST+1), release_id)
            require(staged == existing, 'Stored release ID conflicts with this staged manifest; preserved.')
        return
    temporary = Path(tempfile.mkdtemp(prefix='.incoming-', dir=layout.releases))
    try:
        # Every untrusted source component is opened relative to held directory FDs.
        # No Path.resolve/copytree is used across the agent/root boundary.
        with opened_directory(layout.staging.parent, uid) as home:
            with opened_directory(layout.staging.name, uid, parent_fd=home) as staging:
                with opened_directory(release_id, uid, parent_fd=staging) as fd:
                    inspect_open_release(fd, uid, release_id, temporary)
        os.chmod(temporary, 0o755)
        os.rename(temporary, target)
    except BaseException:
        # Only this freshly-created directory inside the verified root releases
        # directory is ever recursively removed. No staging/current/data cleanup.
        if temporary.is_dir() and temporary.parent == layout.releases and temporary.name.startswith('.incoming-'):
            shutil.rmtree(temporary)
        raise
    verified_release(layout, release_id)
    print('PASS: immutable root-owned release snapshot verified: '+release_id, flush=True)


def current_release(layout):
    if not os.path.lexists(layout.current):
        return None
    info = layout.current.lstat()
    require(stat.S_ISLNK(info.st_mode) and info.st_uid == 0, 'Current pointer is not a managed root link.')
    target = os.readlink(layout.current)
    relative = target.removeprefix('releases/')
    require(target == 'releases/'+relative and re.fullmatch(RELEASE_PATTERN, relative), 'Unsafe current release pointer.')
    verified_release(layout, relative)
    return relative


def set_current(layout, release_id):
    if release_id is None:
        if os.path.lexists(layout.current):
            require(layout.current.is_symlink(), 'Refusing to remove an unmanaged current path.')
            layout.current.unlink()
        return
    fd, name = tempfile.mkstemp(prefix='.current-', dir=layout.base)
    os.close(fd)
    temporary = Path(name)
    temporary.unlink()
    try:
        os.symlink('releases/'+release_id, temporary)
        os.replace(temporary, layout.current)
    finally:
        temporary.unlink(missing_ok=True)


def request(port, path, *, tls=False, limit=256*1024):
    connection = None
    try:
        if tls:
            connection = http.client.HTTPSConnection(HOST, port, timeout=3,
                                                     context=ssl.create_default_context())
            # Local ingress probe keeps hostname/SNI/CA validation, without a
            # public-IP hairpin or dependence on system proxy environment.
            connection._create_connection = lambda address, timeout, source_address=None: socket.create_connection(
                ('127.0.0.1', port), timeout, source_address)
        else:
            connection = http.client.HTTPConnection('127.0.0.1', port, timeout=3)
        connection.request('GET', path, headers={'Accept': 'application/json'})
        response = connection.getresponse()
        body = response.read(limit+1)
        require(len(body) <= limit, 'Operational response exceeds its size limit.')
        return response.status, body
    except (OSError, http.client.HTTPException):
        return 0, b''
    finally:
        if connection is not None:
            connection.close()


def up(service):
    code, body = request(PORTS[service], '/actuator/health/readiness')
    try:
        return code == 200 and json.loads(body).get('status') == 'UP'
    except (ValueError, AttributeError):
        return False


def wait_for(predicate, label, deadline, maximum):
    end = min(deadline, time.monotonic()+maximum)
    while time.monotonic() < end:
        if predicate():
            print('PASS: '+label, flush=True)
            return
        time.sleep(2)
    raise ReleaseError(label+' did not become ready; raw application diagnostics suppressed.')


def operational_contract():
    for name in PORTS:
        if not up(name):
            return False
    code, data = request(8888, '/api-gateway/platform')
    try:
        config = json.loads(data)
        sources = config.get('propertySources', [])
        if code != 200 or not any(source.get('source', {}).get('sahha.platform.config-version') == 'native-v1'
                                  for source in sources):
            return False
        code, data = request(8761, '/eureka/apps')
        apps = json.loads(data).get('applications', {}).get('application', [])
        apps = [apps] if isinstance(apps, dict) else apps
        registered = set()
        for app in apps:
            instances = app.get('instance', [])
            instances = [instances] if isinstance(instances, dict) else instances
            if any(instance.get('status') == 'UP' and instance.get('ipAddr') == '127.0.0.1'
                   for instance in instances):
                registered.add(app.get('name', '').lower())
        if code != 200 or not (set(MODULES.values())-{'discovery-server'}).issubset(registered):
            return False
        code, data = request(8081, '/.well-known/jwks.json')
        keys = json.loads(data).get('keys', [])
        if code != 200 or not isinstance(keys, list) or not keys or not all(
                isinstance(key, dict) and key.get('kty') == 'RSA' and key.get('n') and key.get('e')
                and not set(key).intersection({'d', 'p', 'q', 'dp', 'dq', 'qi', 'oth'}) for key in keys):
            return False
    except (ValueError, TypeError, AttributeError):
        return False
    return True


def ingress_contract(layout):
    code, data = request(443, '/', tls=True, limit=2*1024*1024)
    if code != 200 or data != (layout.current/'frontend/index.html').read_bytes():
        return False
    code, _ = request(443, '/api/v1/organisations/memberships', tls=True)
    return code == 401


def start_release(layout, deadline):
    def bounded(arguments, label, maximum):
        remaining = deadline-time.monotonic()
        require(remaining > 0, 'Application activation readiness deadline exceeded.')
        return command(arguments, label, min(maximum, max(1, remaining)))
    # ResetFailedUnit does not load units. A just-stopped/never-started service
    # may have been garbage-collected even though its unit file is installed.
    # Failed units remain loaded; never call reset-failed with an empty list,
    # which would reset unrelated services globally.
    output = bounded(['/usr/bin/systemctl', 'list-units', '--all', '--type=service', '--state=failed',
                      '--no-legend', '--no-pager', '--plain'], 'Managed application failure inventory', 20)
    failed = {line.split()[0] for line in output.splitlines() if line.split()}
    selected = [unit for unit in UNITS if unit in failed]
    if selected:
        bounded(['/usr/bin/systemctl', 'reset-failed', *selected], 'Managed application failure reset', 20)
    for service in ('discovery', 'config'):
        bounded(['/usr/bin/systemctl', 'start', 'sahha-'+service+'.service'], 'Start '+service, 45)
        wait_for(lambda: up(service), service+' readiness', deadline, 100)
    domains = tuple(PORTS)[2:-1]
    bounded(['/usr/bin/systemctl', 'start', *('sahha-'+name+'.service' for name in domains)],
            'Start domain applications', 60)
    wait_for(lambda: all(up(name) for name in domains), 'Nine domain readiness endpoints', deadline, 250)
    bounded(['/usr/bin/systemctl', 'start', 'sahha-gateway.service'], 'Start gateway', 45)
    wait_for(lambda: up('gateway'), 'Gateway readiness', deadline, 90)
    wait_for(operational_contract, 'Native configuration, discovery registrations and public-only JWKS', deadline, 120)
    wait_for(lambda: ingress_contract(layout), 'Verified TLS frontend and anonymous API denial', deadline, 30)


def restore_enabled(states):
    for value in ('disabled', 'enabled'):
        units = ['sahha-'+name+'.service' for name in PORTS if states[name]['UnitFileState'] == value]
        if units:
            command(['/usr/bin/systemctl', 'disable' if value == 'disabled' else 'enable', *units],
                    'Restore previous application boot policy', 30)


def activate(layout, release_id, uid, states):
    previous = current_release(layout)
    if previous is None:
        require(all(state['ActiveState'] != 'active' and state['UnitFileState'] == 'disabled'
                    for state in states.values()), 'Unexpected active/enabled applications without a managed release.')
    else:
        require(all(state['ActiveState'] == 'active' for state in states.values()),
                'Existing release is not fully active; inspect before replacing it.')
    snapshot(layout, release_id, uid)
    print('Previous code release: '+(previous or '(none)')+'; candidate: '+release_id, flush=True)
    touched = False
    try:
        touched = True
        command(['/usr/bin/systemctl', 'stop', *reversed(UNITS)], 'Stop managed applications before promotion', 90)
        set_current(layout, release_id)
        start_release(layout, time.monotonic()+510)
        command(['/usr/bin/systemctl', 'enable', *UNITS], 'Enable verified applications at boot', 45)
    except Exception as error:
        if touched:
            try:
                command(['/usr/bin/systemctl', 'stop', *reversed(UNITS)], 'Stop failed application release', 90)
                set_current(layout, previous)
                restore_enabled(states)
                if previous is not None:
                    start_release(layout, time.monotonic()+240)
                print('PASS: '+('Previous code release restored: '+previous if previous else
                                'First activation undone; application services stopped and current pointer removed.'), flush=True)
            except Exception:
                raise ReleaseError('Activation and automatic code recovery failed; inspect managed service states. '
                                   'Database contents were not rolled back.') from None
        raise ReleaseError(str(error) if isinstance(error, ReleaseError) else
                           'Activation failed; code recovery completed; raw diagnostics suppressed.') from None
    print('PASS: release active and twelve applications enabled: '+release_id, flush=True)
    print('Operational checks passed; SMTP, real-time workflows and role acceptance remain separate checks.', flush=True)


def main(argv=None):
    arguments = sys.argv[1:] if argv is None else argv
    require(arguments in (['install'], ['check']) or
            (len(arguments) == 2 and arguments[0] == 'activate' and re.fullmatch(RELEASE_PATTERN, arguments[1])),
            'Usage: install | check | activate b<build-id>-<12 lowercase commit digits>.')
    os.umask(0o077)
    layout = Layout()
    uid, states = preflight(layout)
    with release_lock(layout.lock):
        if arguments == ['install']:
            install(layout)
        else:
            check_installed(layout)
            if arguments == ['check']:
                current = current_release(layout)
                print('PASS: installed release boundary and loaded application/HTTPS definitions verified.')
                print('Current release: '+(current or '(none; applications not activated)'))
                print('Check only; no application or release changed.')
            else:
                require(Path(__file__) == layout.helper, 'Activation requires the installed root-owned helper.')
                activate(layout, arguments[1], uid, states)
    return 0


if __name__ == '__main__':
    def interrupted(signum, frame):
        raise ReleaseError('Release operation interrupted.')
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGINT, interrupted)
    try:
        raise SystemExit(main())
    except ReleaseError as error:
        print('STOP: '+str(error), file=sys.stderr)
    except (OSError, ValueError, KeyError, TypeError, RecursionError):
        print('STOP: release boundary check failed; raw diagnostics suppressed.', file=sys.stderr)
    raise SystemExit(1)
