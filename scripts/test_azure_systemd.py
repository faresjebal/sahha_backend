"""Unit generation and non-destructive installation checks; no live systemd here."""
from contextlib import contextmanager, redirect_stdout, redirect_stderr
import hashlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import azure_systemd as systemd

ROOT = Path(__file__).resolve().parents[1]/'infrastructure/.state/systemd-tests'
REPO = Path(__file__).resolve().parents[1]


def directives(text):
    section = None
    result = {}
    for line in text.splitlines():
        if line.startswith('['):
            section = line[1:-1]
        elif line and not line.startswith('#'):
            key, value = line.split('=', 1)
            result.setdefault((section, key), []).append(value)
    return result


@contextmanager
def fixture():
    ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='fixture-', dir=ROOT) as temporary:
        root = Path(temporary)
        assert root.resolve().is_relative_to(ROOT.resolve())
        layout = systemd.Layout(settings=root/'settings', units=root/'units', scratch=root/'run')
        for directory in (layout.settings, layout.units, layout.scratch):
            directory.mkdir()
        with patch.object(systemd, 'preflight'), patch.object(systemd, 'verify_syntax') as syntax, \
             patch.object(systemd, 'command') as command, \
             patch.object(systemd.secrets, 'require_path'), patch.object(systemd.secrets, 'validate_info'), \
             patch.object(systemd.secrets, 'group_id', return_value=0):
            yield root, layout, syntax, command


def hashes(root):
    return {str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).digest()
            for path in root.rglob('*') if path.is_file()}


class GeneratedPolicy(unittest.TestCase):
    def test_exactly_twelve_private_identities_and_application_jars(self):
        self.assertEqual(len(systemd.PORTS), 12)
        self.assertEqual(len(set(systemd.PORTS.values())), 12)
        for service in systemd.PORTS:
            unit = directives(systemd.unit(service))
            self.assertEqual(unit['Service', 'User'], ['sahha-'+service])
            self.assertEqual(unit['Service', 'Group'], ['sahha-'+service])
            self.assertNotIn(('Service', 'SupplementaryGroups'), unit)
            start = unit['Service', 'ExecStart'][0]
            self.assertTrue(start.startswith(systemd.JAVA+' '))
            self.assertTrue(start.endswith('/backend/'+systemd.MODULES[service]+'.jar'))
            self.assertNotIn('/bin/bash', start)
            self.assertNotIn(('Service', 'EnvironmentFile'), unit)

    def test_credential_references_are_service_scoped_and_origin_required(self):
        for service in systemd.PORTS:
            unit = directives(systemd.unit(service))
            credentials = unit['Service', 'LoadCredential']
            infrastructure = service in ('discovery', 'config')
            if service in systemd.DOMAINS:
                self.assertEqual(len(credentials), 3)
                self.assertTrue(any('/'+service+'-dependencies.properties' in value for value in credentials))
                for other in set(systemd.DOMAINS)-{service}:
                    self.assertFalse(any('/'+other+'-dependencies.properties' in value for value in credentials))
            else:
                self.assertFalse(any('dependencies.properties' in value for value in credentials))
            self.assertEqual(any('public-origin.properties' in value for value in credentials), not infrastructure)
            self.assertEqual(any('public-origin.properties' in value for value in unit['Unit', 'ConditionFileNotEmpty']), not infrastructure)
            for value in unit['Service', 'Environment']:
                self.assertNotIn('PASSWORD=', value)
                self.assertNotIn('PRIVATE_KEY=', value)

    def test_loopback_health_imports_profiles_and_consumer_producer_flags(self):
        for service in systemd.PORTS:
            text = systemd.platform_properties(service)
            props = dict(line.split('=', 1) for line in text.splitlines() if line and not line.startswith('#'))
            self.assertEqual(props['server.address'], '127.0.0.1')
            self.assertEqual(props['eureka.instance.ip-address'], '127.0.0.1')
            self.assertEqual(props['server.port'], str(systemd.PORTS[service]))
            imports = props['spring.config.import'].split(',')
            for entry in imports:
                if entry.startswith('classpath:'):
                    resource = REPO/systemd.MODULES[service]/'src/main/resources'/entry[len('classpath:'):]
                    self.assertTrue(resource.is_file(), 'Imported policy missing from the actual module')
            self.assertIn('classpath:health-policy.properties', imports)
            self.assertEqual('configserver:http://127.0.0.1:8888' in imports, service not in ('discovery', 'config'))
            self.assertEqual(f'sahha.{service}.outbox.publisher-enabled=true' in text, service in systemd.PRODUCERS)
            environment = directives(systemd.unit(service))['Service', 'Environment']
            self.assertFalse(any('SPRING_PROFILES_ACTIVE=local' in value for value in environment))
        notification = systemd.platform_properties('notification')
        for kind in ('appointment', 'communication', 'referral'):
            self.assertIn(f'sahha.notification.{kind}-consumer.enabled=true', notification)
        self.assertIn('sahha.scheduling.clinical-consumer.enabled=true', systemd.platform_properties('scheduling'))

    def test_limits_leave_host_memory_and_do_not_disable_java_jit(self):
        total = 0
        for service in systemd.PORTS:
            unit = directives(systemd.unit(service))
            total += int(unit['Service', 'MemoryMax'][0][:-1])
            self.assertEqual(unit['Service', 'NoNewPrivileges'], ['true'])
            self.assertEqual(unit['Service', 'ProtectSystem'], ['strict'])
            self.assertEqual(unit['Service', 'ProtectHome'], ['true'])
            self.assertNotIn(('Service', 'MemoryDenyWriteExecute'), unit)
            self.assertEqual(unit['Service', 'Restart'], ['on-failure'])
        self.assertEqual(total, 8832)
        self.assertLess(total, 10*1024)

    def test_reviewed_companion_hash_is_pinned(self):
        digest = hashlib.sha256(Path(systemd.secrets.__file__).read_bytes()).hexdigest()
        self.assertEqual(digest, systemd.DEPENDENCY_SHA256)

    def test_only_gateway_consumes_nginx_sanitised_forwarding(self):
        for service in systemd.PORTS:
            self.assertEqual('server.forward-headers-strategy=native\n' in systemd.platform_properties(service),
                             service == 'gateway')


class Installation(unittest.TestCase):
    def call(self, action, layout):
        output = io.StringIO()
        with redirect_stdout(output):
            systemd.prepare(action, layout)
        return output.getvalue()

    def test_check_and_missing_verify_do_not_install_or_reload(self):
        with fixture() as (root, layout, syntax, command):
            before = hashes(root)
            self.call('check', layout)
            syntax.assert_called_once()
            with self.assertRaises(systemd.secrets.SetupError): self.call('verify', layout)
            self.assertTrue(before == hashes(root))
            command.assert_not_called()

    def test_first_install_accepts_zero_sahha_matches_in_system_service_inventory(self):
        with fixture() as (_, layout, __, command):
            def systemctl(arguments):
                if 'sahha-*.service' in arguments:
                    raise systemd.secrets.SetupError('systemd 255 no-match exit')
                return 'redis-server.service enabled enabled\nssh.service enabled enabled\n'
            command.side_effect = systemctl
            self.assertEqual(systemd.application_inventory(layout), set())

    def test_inventory_still_rejects_managed_unit_outside_expected_directory(self):
        with fixture() as (_, layout, __, command):
            command.return_value = 'sahha-auth.service enabled enabled\n'
            with self.assertRaises(systemd.secrets.SetupError): systemd.application_inventory(layout)

    def test_inventory_recognizes_existing_local_unit_without_other_services(self):
        with fixture() as (_, layout, __, command):
            (layout.units/'sahha-auth.service').write_text('local definition\n')
            command.return_value = 'sahha-auth.service disabled enabled\nredis-server.service enabled enabled\n'
            self.assertEqual(systemd.application_inventory(layout), {'sahha-auth.service'})

    def test_inventory_does_not_suppress_actual_command_failure(self):
        with fixture() as (root, layout, __, command):
            command.side_effect = systemd.secrets.SetupError('systemctl unit inventory failed')
            before = hashes(root)
            with self.assertRaises(systemd.secrets.SetupError): systemd.application_inventory(layout)
            self.assertTrue(before == hashes(root))

    def test_install_and_repeat_preserve_contents_and_only_reload(self):
        with fixture() as (root, layout, _, command):
            self.call('install', layout)
            self.assertEqual(len(list(layout.units.iterdir())), 12)
            self.assertEqual(len(list(layout.settings.iterdir())), 12)
            before = hashes(root)
            self.call('install', layout)
            self.call('verify', layout)
            self.assertTrue(before == hashes(root))
            self.assertEqual(command.call_count, 2)
            for call in command.call_args_list:
                self.assertEqual(call.args[0], ['/usr/bin/systemctl', 'daemon-reload'])

    def test_existing_conflict_blocks_all_installation(self):
        with fixture() as (root, layout, syntax, command):
            (layout.units/'sahha-gateway.service').write_text('retain existing\n')
            before = hashes(root)
            with self.assertRaises(systemd.secrets.SetupError): self.call('install', layout)
            self.assertTrue(before == hashes(root))
            syntax.assert_not_called()
            command.assert_not_called()

    def test_known_gateway_upgrade_is_explicit_and_no_app_is_restarted(self):
        with fixture() as (root, layout, _, command):
            self.call('install', layout)
            path = layout.settings/'gateway-platform.properties'
            path.write_bytes(systemd.legacy_gateway_properties().encode('ascii'))
            before = hashes(root)
            self.call('check', layout)
            self.assertEqual(before, hashes(root))
            with self.assertRaises(systemd.secrets.SetupError): self.call('verify', layout)
            self.call('install', layout)
            self.assertEqual(path.read_bytes(), systemd.platform_properties('gateway').encode('ascii'))
            self.assertEqual(set(before) - {str(path.relative_to(root))},
                             {name for name in hashes(root) if name != str(path.relative_to(root))})
            self.assertTrue(all(call.args[0] == ['/usr/bin/systemctl', 'daemon-reload']
                                for call in command.call_args_list))

    def test_gateway_upgrade_refuses_unknown_settings(self):
        with fixture() as (_, layout, _, command):
            self.call('install', layout)
            path = layout.settings/'gateway-platform.properties'
            path.write_bytes((systemd.legacy_gateway_properties()+'unexpected=true\n').encode('ascii'))
            command.reset_mock()
            with self.assertRaises(systemd.secrets.SetupError): self.call('install', layout)
            self.assertTrue(path.read_bytes().endswith(b'unexpected=true\n'))
            command.assert_not_called()

    def test_syntax_failure_prevents_persistent_writes(self):
        with fixture() as (root, layout, syntax, command):
            syntax.side_effect = systemd.secrets.SetupError('Syntax verification failed')
            before = hashes(root)
            with self.assertRaises(systemd.secrets.SetupError): self.call('install', layout)
            self.assertTrue(before == hashes(root))
            command.assert_not_called()

    def test_atomic_commit_preserves_existing_target(self):
        with fixture() as (_, layout, _, __):
            path = layout.units/'existing.service'
            path.write_bytes(b'preserve')
            with self.assertRaises(systemd.secrets.SetupError): systemd.write_new(path, 'replace', 0o644)
            self.assertTrue(path.read_bytes() == b'preserve')
            self.assertEqual(len(list(layout.units.iterdir())), 1)

    def test_non_linux_preflight_stops_before_host_queries(self):
        with patch.object(systemd.secrets.sys, 'platform', 'win32'), patch.object(systemd, 'command') as command:
            with self.assertRaises(systemd.secrets.SetupError): systemd.preflight(systemd.Layout())
            command.assert_not_called()

    def test_command_failure_never_echoes_raw_service_diagnostics(self):
        result = type('Result', (), {'returncode': 1, 'stdout': 'sentinel-secret', 'stderr': 'sentinel-secret'})()
        with patch.object(systemd.subprocess, 'run', return_value=result):
            with self.assertRaises(systemd.secrets.SetupError) as error: systemd.command(['systemd-analyze', 'verify'])
        self.assertNotIn('sentinel-secret', str(error.exception))
        self.assertIn('systemd unit syntax check failed (exit 1)', str(error.exception))

    def test_failed_host_steps_have_distinct_fixed_labels(self):
        for arguments, label in ((['/usr/bin/systemctl', '--version'], 'systemctl version check'),
                                 (['/usr/bin/systemctl', 'list-unit-files'], 'systemctl unit inventory'),
                                 (['/usr/bin/systemctl', 'daemon-reload'], 'systemctl daemon-reload')):
            result = type('Result', (), {'returncode': 1, 'stdout': 'sentinel-secret', 'stderr': 'sentinel-secret'})()
            with patch.object(systemd.subprocess, 'run', return_value=result):
                with self.assertRaises(systemd.secrets.SetupError) as error: systemd.command(arguments)
            self.assertIn(label + ' failed (exit 1)', str(error.exception))
            self.assertNotIn('sentinel-secret', str(error.exception))

    def test_parser_hints_report_generated_setting_without_raw_values(self):
        lines = systemd.unit('auth').splitlines()
        number = next(index for index, line in enumerate(lines, 1) if line.startswith('ProtectSystem='))
        raw = f'/run/private-path/sahha-auth.service:{number}: Failed to parse sentinel-secret\n'
        raw += 'Unrelated private password: sentinel-secret\n'
        hints = systemd.diagnostic_hints(raw)
        self.assertIn('invalid setting value', hints)
        self.assertIn(f'sahha-auth.service line {number} (ProtectSystem)', hints)
        self.assertNotIn('sentinel-secret', hints)
        self.assertNotIn('/run/private-path', hints)

    def test_unit_diagnostic_location_does_not_allow_arbitrary_error_text(self):
        hints = systemd.diagnostic_hints('sahha-auth.service:999999999: sentinel-secret\n')
        self.assertEqual(hints, 'sahha-auth.service')


if __name__ == '__main__':
    unittest.main()
