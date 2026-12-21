#!/usr/bin/env python3
"""Install named-VM unit definitions only; never enable, start or promote code."""
import argparse
from dataclasses import dataclass
import hashlib
import importlib.util
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

DEPENDENCY_SHA256 = 'a3c7565d77e952c7aaa3d3c943fe65b734b429d30fd7956862843a9613254fad'
JAVA = '/usr/lib/jvm/java-21-openjdk-amd64/bin/java'
PORTS = {'discovery': 8761, 'config': 8888, 'auth': 8081, 'organisation': 8082,
         'patient': 8083, 'scheduling': 8084, 'clinical': 8085, 'communication': 8086,
         'notification': 8087, 'file': 8088, 'audit': 8089, 'gateway': 8079}
DOMAINS = ('auth', 'organisation', 'patient', 'scheduling', 'clinical',
           'communication', 'notification', 'file', 'audit')
PRODUCERS = ('auth', 'organisation', 'patient', 'scheduling', 'clinical', 'communication', 'file')
MODULES = {service: service + '-service' for service in DOMAINS}
MODULES.update(discovery='discovery-server', config='config-server', gateway='api-gateway')


def dependency():
    path = Path(__file__).with_name('azure_runtime_secrets.py')
    if hashlib.sha256(path.read_bytes()).hexdigest() != DEPENDENCY_SHA256:
        raise RuntimeError('Reviewed companion helper differs; stop before importing it.')
    name = '_sahha_reviewed_runtime_secrets'
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    return module


try:
    secrets = dependency()
except (OSError, RuntimeError):
    if __name__ == '__main__':
        print('STOP: the reviewed azure_runtime_secrets.py must be present beside this helper.', file=sys.stderr)
        raise SystemExit(1)
    raise


@dataclass(frozen=True)
class Layout:
    settings: Path = Path('/etc/sahha/services')
    units: Path = Path('/etc/systemd/system')
    scratch: Path = Path('/run')


def platform_properties(service):
    secrets.require(service in PORTS, 'Unknown application service.')
    values = {'server.address': '127.0.0.1', 'server.port': str(PORTS[service]),
              'server.shutdown': 'graceful', 'spring.lifecycle.timeout-per-shutdown-phase': '30s',
              'eureka.instance.prefer-ip-address': 'true', 'eureka.instance.ip-address': '127.0.0.1',
              'eureka.instance.hostname': '127.0.0.1'}
    imports = ['classpath:health-policy.properties']
    if service not in ('discovery', 'config', 'audit'):
        imports.append('classpath:api-policy.properties')
    if service not in ('discovery', 'config'):
        imports.append('configserver:http://127.0.0.1:8888')
        values.update({'spring.cloud.config.enabled': 'true',
                       'spring.cloud.config.request-connect-timeout': '2000',
                       'spring.cloud.config.request-read-timeout': '5000'})
    if service == 'config':
        values['spring.cloud.config.server.native.search-locations'] = 'classpath:/config-repository'
    if service == 'gateway':
        # Nginx is the only public ingress and overwrites all forwarded headers.
        # Native Netty keeps numeric addresses resolved for Gateway's IP filter.
        values['server.forward-headers-strategy'] = 'native'
    values['spring.config.import'] = ','.join(imports)
    if service in PRODUCERS:
        values[f'sahha.{service}.outbox.publisher-enabled'] = 'true'
    if service == 'scheduling':
        values['sahha.scheduling.clinical-consumer.enabled'] = 'true'
    if service == 'notification':
        for consumer in ('appointment', 'communication', 'referral'):
            values[f'sahha.notification.{consumer}-consumer.enabled'] = 'true'
    return secrets.render(values)


def unit(service, layout=Layout()):
    secrets.require(service in PORTS, 'Unknown application service.')
    infrastructure = service in ('discovery', 'config')
    profile = 'native' if service == 'config' else ('default' if service == 'discovery' else 'platform')
    jar = '/opt/sahha/current/backend/' + MODULES[service] + '.jar'
    dependencies = ['network-online.target']
    if service == 'config':
        dependencies.append('sahha-discovery.service')
    elif not infrastructure:
        dependencies.extend(('sahha-discovery.service', 'sahha-config.service'))
    if service in DOMAINS:
        dependencies.append('postgresql.service')
    if service in DOMAINS[:-1]:
        dependencies.append('kafka.service')
    if service in ('auth', 'communication'):
        dependencies.append('redis-server.service')
    if service == 'file':
        dependencies.append('seaweedfs.service')
    lines = ['[Unit]', f'Description=Sahha {MODULES[service]}',
             'Wants=' + ' '.join(dependencies), 'After=' + ' '.join(dependencies),
             'StartLimitIntervalSec=300', 'StartLimitBurst=5', f'ConditionFileNotEmpty={jar}']
    if not infrastructure:
        lines.append('ConditionFileNotEmpty=' + (layout.settings/'public-origin.properties').as_posix())
    lines.extend(['', '[Service]', 'Type=simple', f'User=sahha-{service}', f'Group=sahha-{service}',
                  'WorkingDirectory=/opt/sahha/current/backend',
                  'LoadCredential=platform.properties:' + (layout.settings/(service+'-platform.properties')).as_posix()])
    locations = ['file:%d/platform.properties']
    if not infrastructure:
        lines.append('LoadCredential=origin.properties:' + (layout.settings/'public-origin.properties').as_posix())
        locations.append('file:%d/origin.properties')
    if service in DOMAINS:
        lines.append('LoadCredential=runtime.properties:' + (layout.settings/(service+'-dependencies.properties')).as_posix())
        locations.append('file:%d/runtime.properties')
    maximum_heap = 384 if service in DOMAINS else 256
    memory_max = 768 if service in DOMAINS else 640
    lines.extend(['Environment=SPRING_CONFIG_ADDITIONAL_LOCATION=' + ','.join(locations),
                  'Environment=SPRING_PROFILES_ACTIVE=' + profile,
                  'Environment=EUREKA_URL=http://127.0.0.1:8761/eureka/',
                  'UnsetEnvironment=JAVA_TOOL_OPTIONS JDK_JAVA_OPTIONS _JAVA_OPTIONS',
                  f'ExecStart={JAVA} -Xms64m -Xmx{maximum_heap}m -XX:MaxMetaspaceSize=192m '
                  f'-XX:MaxDirectMemorySize=96m -XX:+ExitOnOutOfMemoryError -jar {jar}',
                  'Restart=on-failure', 'RestartSec=10', 'TimeoutStopSec=60',
                  'UMask=0077', 'NoNewPrivileges=true', 'PrivateTmp=true', 'PrivateDevices=true',
                  'ProtectSystem=strict', 'ProtectHome=true', 'ProtectKernelTunables=true',
                  'ProtectKernelModules=true', 'ProtectControlGroups=true',
                  'RestrictSUIDSGID=true', 'RestrictRealtime=true', 'LockPersonality=true',
                  'CapabilityBoundingSet=', 'AmbientCapabilities=',
                  f'MemoryHigh={memory_max-128}M', f'MemoryMax={memory_max}M',
                  'LimitNOFILE=65536', 'StandardOutput=journal', 'StandardError=journal',
                  '', '[Install]', 'WantedBy=multi-user.target', ''])
    return '\n'.join(lines)


def command_label(arguments):
    labels = {('systemctl', '--version'): 'systemctl version check',
              ('systemctl', 'list-unit-files'): 'systemctl unit inventory',
              ('systemctl', 'daemon-reload'): 'systemctl daemon-reload',
              ('systemd-analyze', 'verify'): 'systemd unit syntax check'}
    return labels.get((Path(arguments[0]).name, arguments[1] if len(arguments) > 1 else ''), 'host command')


def diagnostic_hints(output):
    # Return only fixed labels and directives from our generated non-secret text.
    # Never relay raw messages, file contents, command arguments or arbitrary paths.
    hints = []
    categories = (('Unknown key', 'unrecognized setting'), ('Unknown lvalue', 'unrecognized setting'),
                  ('Failed to parse', 'invalid setting value'), ('not executable', 'executable unavailable'),
                  ('not found', 'missing unit or executable'), ('No such file', 'missing path'),
                  ('Permission denied', 'permission denied'), ('Failed to connect to bus', 'system bus unavailable'),
                  ('ordering cycle', 'dependency ordering cycle'), ('unrecognized option', 'unsupported tool option'))
    for marker, label in categories:
        if marker in output and label not in hints:
            hints.append(label)
    for service in PORTS:
        name = 'sahha-' + service + '.service'
        for match in re.finditer(re.escape(name) + r':(\d+):', output):
            number = int(match[1])
            lines = unit(service).splitlines()
            if 0 < number <= len(lines) and '=' in lines[number - 1]:
                key = lines[number - 1].partition('=')[0]
                hints.append(name + ' line ' + str(number) + ' (' + key + ')')
        if name in output and not any(hint.startswith(name + ' line ') for hint in hints):
            hints.append(name)
    return '; '.join(dict.fromkeys(hints))[:1200]


def command(arguments, timeout=30):
    label = command_label(arguments)
    try:
        result = subprocess.run(arguments, capture_output=True, text=True, timeout=timeout,
                                env={'PATH': '/usr/sbin:/usr/bin:/sbin:/bin', 'LC_ALL': 'C'})
    except subprocess.TimeoutExpired:
        raise secrets.SetupError(label + ' timed out; no raw service diagnostics displayed.') from None
    except (OSError, subprocess.SubprocessError):
        raise secrets.SetupError(label + ' unavailable; no raw service diagnostics displayed.') from None
    if result.returncode != 0:
        hints = diagnostic_hints(result.stderr)
        raise secrets.SetupError(label + ' failed (exit ' + str(result.returncode) + '). '
                                 + (hints + '. ' if hints else '') + 'Raw service diagnostics suppressed.')
    return result.stdout


def application_inventory(layout):
    # systemd 255 returns ENOENT for a filtered list with no matches. Query the
    # populated system service inventory and apply our scope filter here instead.
    # Real command failures still propagate; never accept exit 1 as an empty list.
    found = command(['/usr/bin/systemctl', 'list-unit-files', '--type=service', '--no-legend',
                     '--no-pager'])
    expected = {'sahha-'+service+'.service' for service in PORTS}
    managed = set()
    for line in found.splitlines():
        name = line.split()[0] if line.split() else ''
        if name in expected:
            secrets.require(os.path.lexists(layout.units/name), 'Unexpected pre-existing vendor/runtime unit; inspect it first.')
            managed.add(name)
    return managed


def preflight(layout):
    secrets.preflight(secrets.Paths(runtime=layout.settings))
    secrets.require_path(layout.units, mode=0o755, directory=True)
    for service in DOMAINS:
        secrets.require_path(layout.settings/(service+'-dependencies.properties'))
    version = command(['/usr/bin/systemctl', '--version'])
    match = re.match(r'systemd (\d+)', version)
    secrets.require(match and int(match[1]) >= 250, 'Systemd 250 or newer required; no packages installed.')
    try:
        java = subprocess.run([JAVA, '-version'], capture_output=True, text=True, timeout=15,
                              env={'PATH': '/usr/bin:/bin', 'LC_ALL': 'C'})
    except (OSError, subprocess.SubprocessError):
        raise secrets.SetupError('Existing Java 21 unavailable; no packages installed.') from None
    secrets.require(java.returncode == 0 and re.search(r'version "21[.\"]', java.stderr),
                    'Existing Java 21 not verified; no packages installed.')
    application_inventory(layout)
    for base in (layout.units, Path('/run/systemd/system'), Path('/usr/lib/systemd/system')):
        for service in PORTS:
            secrets.require(not os.path.lexists(base/('sahha-'+service+'.service.d')),
                            'Existing application drop-ins require review; no override removed.')


def targets(layout):
    result = {}
    for service in PORTS:
        result[layout.settings/(service+'-platform.properties')] = (0o600, platform_properties(service))
        result[layout.units/('sahha-'+service+'.service')] = (0o644, unit(service, layout))
    return result


def verify_syntax(layout, contents):
    with tempfile.TemporaryDirectory(prefix='sahha-unit-review-', dir=layout.scratch) as directory:
        directory = Path(directory)
        secrets.require(directory.resolve().parent == layout.scratch.resolve(), 'Unexpected review directory.')
        files = []
        for path, (_, content) in contents.items():
            if path.parent == layout.units:
                target = directory/path.name
                target.write_text(content, encoding='ascii', newline='\n')
                files.append(str(target))
        command(['/usr/bin/systemd-analyze', 'verify', '--man=no', '--recursive-errors=no', *files])


def write_new(path, content, mode):
    descriptor, temporary = tempfile.mkstemp(prefix='.sahha-unit-', dir=path.parent)
    temporary = Path(temporary)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            if hasattr(os, 'fchmod'):
                os.fchmod(stream.fileno(), mode)
            else:
                os.chmod(temporary, mode)
            stream.write(content.encode('ascii'))
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(temporary, path, follow_symlinks=False)
        except FileExistsError:
            raise secrets.SetupError('A target appeared concurrently; existing file preserved.') from None
    finally:
        temporary.unlink(missing_ok=True)
    if hasattr(os, 'O_DIRECTORY'):
        descriptor = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)


def legacy_gateway_properties():
    return platform_properties('gateway').replace('server.forward-headers-strategy=native\n', '')


def upgrade_gateway(path, expected):
    # One explicitly reviewed transition; unknown settings are never overwritten.
    secrets.require(secrets.read_protected(path) == legacy_gateway_properties(),
                    'Gateway settings changed concurrently; existing file preserved.')
    descriptor, temporary = tempfile.mkstemp(prefix='.sahha-gateway-', dir=path.parent)
    temporary = Path(temporary)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            if hasattr(os, 'fchmod'):
                os.fchmod(stream.fileno(), 0o600)
            stream.write(expected.encode('ascii'))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def prepare(action, layout=Layout()):
    preflight(layout)
    contents = targets(layout)
    present = set()
    upgrades = set()
    for path, (mode, content) in contents.items():
        if os.path.lexists(path):
            existing = secrets.read_protected(path, mode=mode)
            if (path == layout.settings/'gateway-platform.properties'
                    and existing == legacy_gateway_properties()):
                upgrades.add(path)
            else:
                secrets.require(existing == content,
                                'Existing application unit/settings differ; all existing files preserved.')
            present.add(path)
    secrets.require(action != 'verify' or len(present) == len(contents), 'Definitions incomplete; verify installs nothing.')
    secrets.require(action != 'verify' or not upgrades, 'Gateway proxy setting needs the reviewed install upgrade.')
    verify_syntax(layout, contents)
    print('PASS: twelve definitions passed systemd-analyze verify.')
    if action == 'install':
        for path, (mode, content) in contents.items():
            if path not in present:
                write_new(path, content, mode)
            elif path in upgrades:
                upgrade_gateway(path, content)
            secrets.require(secrets.read_protected(path, mode=mode) == content, 'Definition readback differs; stop before activation.')
        command(['/usr/bin/systemctl', 'daemon-reload'])
    for service in PORTS:
        print(f'PASS: sahha-{service}.service ' + ('installed/retained.' if action == 'install' else 'reviewed.'))
    print('No application was enabled or started; no release was promoted.')
    print('Activation requires a verified release; Gateway/domain services also require public-origin.properties.')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('check', 'install', 'verify'))
    args = parser.parse_args(argv)
    try:
        prepare(args.action)
        return 0
    except secrets.SetupError as error:
        print('STOP: ' + str(error), file=sys.stderr)
    except (OSError, ValueError, KeyError, TypeError):
        print('STOP: definition preparation failed; raw diagnostics suppressed. Review prerequisites.', file=sys.stderr)
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
