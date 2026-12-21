"""Release boundary failure-path tests; host operations are mocked on Windows."""
from contextlib import contextmanager, redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
import os
from pathlib import Path
from pathlib import PurePosixPath
import re
import stat
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import azure_release as release
import azure_https
import azure_systemd

ROOT = Path(__file__).resolve().parents[1]/'infrastructure/.state/release-tests'
ID = 'b123-'+'a'*12
OLD = 'b122-'+'b'*12


def manifest():
    files, payloads = [], {}
    for name in ['backend/'+module+'.jar' for module in release.MODULES.values()] + ['frontend/index.html']:
        content = b'PK\x03\x04synthetic-jar' if name.startswith('backend/') else b'<html>Synthetic frontend</html>'
        payloads[name] = content
        files.append({'path': name, 'size': len(content), 'sha256': hashlib.sha256(content).hexdigest()})
    return {'schema': 'sahha-release-v1', 'release_id': ID, 'source_commit': 'a'*40,
            'source_branch': release.BRANCHES[1], 'build_id': '123', 'files': files}, payloads


def encoded(value):
    return json.dumps(value).encode('utf-8')


@contextmanager
def fixture():
    ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='fixture-', dir=ROOT) as temporary:
        root = Path(temporary)
        layout = release.Layout(base=root/'opt', staging=root/'agent/staging', helper=root/'sbin/sahha-release',
                                sudoers=root/'sudoers.d/60-sahha-release', lock=root/'lock')
        for directory in (layout.releases, layout.staging, layout.helper.parent, layout.sudoers.parent):
            directory.mkdir(parents=True)
        yield root, layout


class ManifestBoundary(unittest.TestCase):
    def accept(self, value):
        return release.parse_manifest(encoded(value), ID)

    def test_current_pipeline_contract_and_exact_payload_set(self):
        value, payloads = manifest()
        parsed, entries, directories, total = self.accept(value)
        self.assertEqual(parsed, value)
        self.assertEqual(set(entries), set(payloads))
        self.assertEqual(directories, {'backend', 'frontend'})
        self.assertEqual(total, sum(map(len, payloads.values())))

    def test_rejects_duplicate_members_and_file_paths(self):
        value, _ = manifest()
        raw = encoded(value).replace(b'"schema":', b'"schema":"sahha-release-v1","schema":', 1)
        with self.assertRaises(release.ReleaseError): release.parse_manifest(raw, ID)
        value['files'].append(deepcopy(value['files'][0]))
        with self.assertRaises(release.ReleaseError): self.accept(value)

    def test_identity_branch_and_schema_cannot_be_substituted(self):
        for key, bad in [('schema', 'other'), ('release_id', OLD), ('source_commit', 'a'*39),
                         ('source_branch', 'refs/pull/1/merge'), ('build_id', '0123'), ('build_id', 123)]:
            value, _ = manifest()
            value[key] = bad
            with self.subTest(key=key, value=bad), self.assertRaises(release.ReleaseError): self.accept(value)

    def test_unsafe_paths_extensions_and_hidden_inputs_are_refused(self):
        for name in ('frontend/../secrets.json', '/frontend/index.html', 'frontend\\index.html',
                     'frontend//a.js', 'frontend/./a.js', 'frontend/.env.json', 'frontend/data.pem',
                     'backend/unknown.jar', 'frontend/a b.js', 'frontend/'+'a/'*13+'a.js'):
            value, _ = manifest()
            value['files'][-1]['path'] = name
            with self.subTest(name=name), self.assertRaises(release.ReleaseError): self.accept(value)

    def test_incomplete_backend_and_missing_or_empty_frontend_are_refused(self):
        for change in ('backend', 'frontend', 'empty'):
            value, _ = manifest()
            if change == 'backend': value['files'].pop(0)
            elif change == 'frontend': value['files'][-1]['path'] = 'frontend/other.html'
            else: value['files'][-1]['size'] = 0
            with self.subTest(change=change), self.assertRaises(release.ReleaseError): self.accept(value)

    def test_size_types_hashes_and_resource_limits_are_enforced(self):
        for field, bad in [('size', True), ('size', -1), ('size', release.MAX_FILE+1),
                           ('sha256', 'A'*64), ('sha256', 'invalid')]:
            value, _ = manifest()
            value['files'][-1][field] = bad
            with self.subTest(field=field, value=bad), self.assertRaises(release.ReleaseError): self.accept(value)
        value, _ = manifest()
        with patch.object(release, 'MAX_TOTAL', 1), self.assertRaises(release.ReleaseError): self.accept(value)
        with patch.object(release, 'MAX_FILES', 12), self.assertRaises(release.ReleaseError): self.accept(value)
        with patch.object(release, 'MAX_MANIFEST', 1), self.assertRaises(release.ReleaseError): self.accept(value)

    def test_file_and_directory_collision_is_refused(self):
        value, _ = manifest()
        value['files'].append({'path': 'frontend/index.html/a.js', 'size': 0, 'sha256': hashlib.sha256(b'').hexdigest()})
        with self.assertRaises(release.ReleaseError): self.accept(value)

    def test_release_arguments_reject_extra_commands_and_path_traversal_before_host_access(self):
        for arguments in ([], ['activate', '../x'], ['activate', ID, 'install'], ['activate', ID+' x'],
                          ['activate', 'b0-'+'a'*12], ['activate', 'b1-'+'A'*12], ['sh']):
            with patch.object(release, 'preflight') as preflight, self.subTest(arguments=arguments), \
                 self.assertRaises(release.ReleaseError):
                release.main(arguments)
            preflight.assert_not_called()


class FileBoundary(unittest.TestCase):
    def test_metadata_refuses_root_write_permissions_symlinks_and_hardlinks(self):
        safe = dict(st_mode=stat.S_IFREG | 0o644, st_uid=0, st_gid=0, st_nlink=1)
        release.metadata(SimpleNamespace(**safe), 0)
        for key, bad in [('st_mode', stat.S_IFREG | 0o666), ('st_mode', stat.S_IFLNK | 0o777),
                         ('st_mode', stat.S_IFIFO | 0o600), ('st_nlink', 2), ('st_uid', 997), ('st_gid', 1)]:
            value = safe | {key: bad}
            with self.subTest(key=key, bad=bad), self.assertRaises(release.ReleaseError):
                release.metadata(SimpleNamespace(**value), 0)

    def test_source_group_write_is_allowed_but_world_write_is_refused(self):
        value = dict(st_mode=stat.S_IFREG | 0o664, st_uid=997, st_gid=987, st_nlink=1)
        release.metadata(SimpleNamespace(**value), 997)
        value['st_mode'] = stat.S_IFREG | 0o666
        with self.assertRaises(release.ReleaseError): release.metadata(SimpleNamespace(**value), 997)

    def test_streamed_copy_hash_truncation_growth_and_jar_type(self):
        with fixture() as (root, _):
            value, payloads = manifest()
            entry = value['files'][0]
            path = root/'payload'
            content = payloads[entry['path']]
            for payload, allowed in ((content, True), (content[:-1], False), (content+b'X', False),
                                     (b'X'*len(content), False)):
                path.write_bytes(payload)
                with path.open('rb') as source:
                    if allowed:
                        output = io.BytesIO()
                        release.stream_payload(source, entry, output)
                        self.assertEqual(output.getvalue(), payload)
                    else:
                        with self.assertRaises(release.ReleaseError): release.stream_payload(source, entry)
            path.write_bytes(b'not-a-jar')
            bad = entry | {'size': path.stat().st_size, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
            with path.open('rb') as source, self.assertRaises(release.ReleaseError): release.stream_payload(source, bad)

    def test_mutation_after_read_is_detected_even_if_hashed_bytes_match(self):
        with fixture() as (root, _):
            value, payloads = manifest()
            entry = value['files'][0]
            path = root/'payload'
            path.write_bytes(payloads[entry['path']])
            original_stat = path.stat()
            after = SimpleNamespace(st_dev=original_stat.st_dev, st_ino=original_stat.st_ino,
                                    st_size=original_stat.st_size, st_mtime_ns=original_stat.st_mtime_ns+1,
                                    st_ctime_ns=original_stat.st_ctime_ns, st_nlink=original_stat.st_nlink)
            with path.open('rb') as source, patch.object(release.os, 'fstat', side_effect=[original_stat, after]), \
                 self.assertRaises(release.ReleaseError):
                release.stream_payload(source, entry)

    @unittest.skipUnless(os.name == 'posix' and hasattr(os, 'geteuid') and os.geteuid() == 0,
                         'Linux root FD probes run automatically during VM installation')
    def test_native_directory_fd_and_link_rejection(self):
        release.filesystem_probe()


class PolicyPins(unittest.TestCase):
    def test_pins_match_actual_twelve_unit_and_platform_definitions(self):
        expected = {path.as_posix(): hashlib.sha256(content.encode('ascii')).hexdigest()
                    for path, (_, content) in azure_systemd.targets(azure_systemd.Layout()).items()}
        self.assertEqual(release.DEFINITION_HASHES, expected)
        self.assertEqual(release.HTTPS_HASHES, tuple(hashlib.sha256(azure_https.configuration(value).encode('ascii')).hexdigest()
                                                   for value in (False, True)))
        self.assertEqual(release.ORIGIN_HASH, hashlib.sha256((ROOT.parents[2]/'infrastructure/azure/public-origin.properties').read_bytes()).hexdigest())

    def test_definition_filenames_are_absolute_linux_paths_even_when_prepared_on_windows(self):
        for name in release.DEFINITION_HASHES:
            self.assertTrue(PurePosixPath(name).is_absolute())
            self.assertNotIn('\\', name)
            self.assertTrue(name.startswith(('/etc/systemd/system/sahha-', '/etc/sahha/services/')))

    def test_sudo_policy_accepts_only_activate_and_one_release_id(self):
        argument_expression = release.SUDOERS.split('/usr/local/sbin/sahha-release ', 1)[1].strip()
        for arguments, accepted in [('activate '+ID, True), ('install', False), ('check', False),
                                     ('activate '+ID+' other', False), ('activate ../etc', False),
                                     ('activate '+ID+'\ninstall', False)]:
            self.assertEqual(bool(re.fullmatch(argument_expression, arguments)), accepted)
        self.assertTrue(Path(release.__file__).read_bytes().startswith(b'#!/usr/bin/python3 -I\n'))

    def test_non_linux_or_wrong_host_is_rejected_before_file_or_command_access(self):
        with patch.object(release.sys, 'platform', 'win32'), patch.object(release, 'command') as command:
            with self.assertRaises(release.ReleaseError): release.preflight(release.Layout())
            command.assert_not_called()

    def test_command_errors_do_not_expose_raw_diagnostics(self):
        result = SimpleNamespace(returncode=1, stdout='sentinel-secret', stderr='sentinel-secret')
        with patch.object(release.subprocess, 'run', return_value=result) as run:
            with self.assertRaises(release.ReleaseError) as error: release.command(['/usr/bin/systemctl', 'start'], 'Start reviewed service')
        self.assertNotIn('sentinel-secret', str(error.exception))
        self.assertFalse(run.call_args.kwargs.get('shell', False))
        self.assertEqual(run.call_args.kwargs['env'], release.ENV)
        self.assertEqual(run.call_args.kwargs['cwd'], '/')


class Activation(unittest.TestCase):
    def states(self, active=False):
        return {name: {'ActiveState': 'active' if active else 'inactive',
                       'UnitFileState': 'enabled' if active else 'disabled'} for name in release.PORTS}

    @contextmanager
    def flow(self, previous=None):
        with fixture() as (_, layout), patch.object(release, 'current_release', return_value=previous), \
             patch.object(release, 'snapshot') as snapshot, patch.object(release, 'set_current') as pointer, \
             patch.object(release, 'start_release') as start, patch.object(release, 'command') as command, \
             redirect_stdout(io.StringIO()):
            yield layout, snapshot, pointer, start, command

    def test_success_verifies_snapshot_then_stops_switches_starts_and_enables(self):
        with self.flow() as (layout, snapshot, pointer, start, command):
            release.activate(layout, ID, 997, self.states())
            snapshot.assert_called_once_with(layout, ID, 997)
            pointer.assert_called_once_with(layout, ID)
            start.assert_called_once()
            self.assertEqual(command.call_args_list[0].args[0][:2], ['/usr/bin/systemctl', 'stop'])
            self.assertEqual(command.call_args_list[-1].args[0], ['/usr/bin/systemctl', 'enable', *release.UNITS])

    def test_bad_snapshot_does_not_touch_pointer_or_any_application(self):
        with self.flow() as (layout, snapshot, pointer, start, command):
            snapshot.side_effect = release.ReleaseError('Invalid checksum')
            with self.assertRaises(release.ReleaseError): release.activate(layout, ID, 997, self.states())
            pointer.assert_not_called()
            command.assert_not_called()
            start.assert_not_called()

    def test_first_failure_stops_applications_removes_pointer_and_keeps_disabled(self):
        with self.flow() as (layout, _, pointer, start, command):
            start.side_effect = release.ReleaseError('Readiness timeout')
            with self.assertRaisesRegex(release.ReleaseError, 'Readiness timeout'):
                release.activate(layout, ID, 997, self.states())
            self.assertEqual([call.args[1] for call in pointer.call_args_list], [ID, None])
            commands = [call.args[0] for call in command.call_args_list]
            self.assertEqual(sum(args[1] == 'stop' for args in commands), 2)
            self.assertTrue(any(args[1] == 'disable' for args in commands))
            self.assertFalse(any(args[1] == 'enable' for args in commands))

    def test_previous_release_is_restored_and_rechecked_after_failure(self):
        with self.flow(OLD) as (layout, _, pointer, start, command):
            start.side_effect = [release.ReleaseError('New release failed'), None]
            with self.assertRaisesRegex(release.ReleaseError, 'New release failed'):
                release.activate(layout, ID, 997, self.states(True))
            self.assertEqual([call.args[1] for call in pointer.call_args_list], [ID, OLD])
            self.assertEqual(start.call_count, 2)
            self.assertTrue(any(call.args[0][1] == 'enable' for call in command.call_args_list))

    def test_enable_failure_rolls_back_first_activation(self):
        with self.flow() as (layout, _, pointer, start, command):
            def fail_enable(arguments, *args):
                if arguments[1] == 'enable': raise release.ReleaseError('Enable failed')
                return ''
            command.side_effect = fail_enable
            with self.assertRaisesRegex(release.ReleaseError, 'Enable failed'):
                release.activate(layout, ID, 997, self.states())
            self.assertEqual(pointer.call_args.args[1], None)

    def test_failed_recovery_has_distinct_diagnostic(self):
        with self.flow(OLD) as (layout, _, pointer, start, command):
            start.side_effect = release.ReleaseError('Unavailable')
            with self.assertRaisesRegex(release.ReleaseError, 'automatic code recovery failed'):
                release.activate(layout, ID, 997, self.states(True))

    def test_active_apps_without_managed_pointer_are_preserved(self):
        with self.flow() as (layout, snapshot, pointer, start, command):
            with self.assertRaises(release.ReleaseError): release.activate(layout, ID, 997, self.states(True))
            snapshot.assert_not_called()
            command.assert_not_called()
            pointer.assert_not_called()

    def test_incomplete_current_release_state_is_preserved(self):
        with self.flow(OLD) as (layout, snapshot, pointer, start, command):
            states = self.states(True)
            states['auth']['ActiveState'] = 'failed'
            with self.assertRaises(release.ReleaseError): release.activate(layout, ID, 997, states)
            snapshot.assert_not_called()
            command.assert_not_called()

    def test_start_order_awaits_infrastructure_then_domains_then_gateway(self):
        events = []
        def record_command(args, label, timeout):
            events.append(('command', args))
            return ''
        def record_wait(predicate, label, deadline, maximum): events.append(('wait', label))
        with fixture() as (_, layout), patch.object(release, 'command', side_effect=record_command), \
             patch.object(release, 'wait_for', side_effect=record_wait):
            release.start_release(layout, release.time.monotonic()+500)
        starts = [value for kind, value in events if kind == 'command' and value[1] == 'start']
        self.assertEqual(starts[0][-1], 'sahha-discovery.service')
        self.assertEqual(starts[1][-1], 'sahha-config.service')
        self.assertEqual(len(starts[2][2:]), 9)
        self.assertEqual(starts[3][-1], 'sahha-gateway.service')
        self.assertLess(events.index(('wait', 'discovery readiness')), events.index(('command', starts[1])))
        self.assertLess(events.index(('wait', 'Nine domain readiness endpoints')), events.index(('command', starts[3])))

    def test_first_start_does_not_reset_stopped_or_unloaded_units(self):
        def host(arguments, *unused):
            if arguments[1] == 'reset-failed':
                raise release.ReleaseError('Unit not loaded')
            return ''
        with fixture() as (_, layout), patch.object(release, 'command', side_effect=host) as command, \
             patch.object(release, 'wait_for'):
            release.start_release(layout, release.time.monotonic()+500)
        self.assertFalse(any(call.args[0][1] == 'reset-failed' for call in command.call_args_list))
        self.assertTrue(any(call.args[0][-1] == 'sahha-discovery.service' for call in command.call_args_list))

    def test_reset_targets_only_failed_managed_units_and_never_global_or_unrelated(self):
        for inventory, expected in [('', []), ('redis-server.service loaded failed failed Redis\n', []),
                                    ('sahha-auth.service loaded failed failed Sahha\n'
                                     'redis-server.service loaded failed failed Redis\n', ['sahha-auth.service'])]:
            def host(arguments, *unused):
                return inventory if arguments[1] == 'list-units' else ''
            with fixture() as (_, layout), patch.object(release, 'command', side_effect=host) as command, \
                 patch.object(release, 'wait_for'):
                release.start_release(layout, release.time.monotonic()+500)
            resets = [call.args[0][2:] for call in command.call_args_list if call.args[0][1] == 'reset-failed']
            self.assertEqual(resets, [expected] if expected else [])

    def test_inventory_and_real_reset_failures_still_abort_before_application_start(self):
        for failed_action in ('list-units', 'reset-failed'):
            def host(arguments, *unused):
                if arguments[1] == failed_action: raise release.ReleaseError('Real host failure')
                return 'sahha-auth.service loaded failed failed Sahha\n'
            with fixture() as (_, layout), patch.object(release, 'command', side_effect=host) as command, \
                 patch.object(release, 'wait_for'), self.assertRaisesRegex(release.ReleaseError, 'Real host failure'):
                release.start_release(layout, release.time.monotonic()+500)
            self.assertFalse(any(call.args[0][1] == 'start' for call in command.call_args_list))


class Ingress(unittest.TestCase):
    def test_operational_contract_rejects_any_private_jwks_member(self):
        config = {'propertySources': [{'source': {'sahha.platform.config-version': 'native-v1'}}]}
        registry = {'applications': {'application': [
            {'name': module.upper(), 'instance': {'status': 'UP', 'ipAddr': '127.0.0.1'}}
            for module in release.MODULES.values() if module != 'discovery-server']}}
        public = {'kty': 'RSA', 'n': 'synthetic-public-modulus', 'e': 'AQAB'}
        for keys, accepted in [([public], True), ([], False), ([public, public | {'d': 'synthetic-private'}], False)]:
            responses = [(200, encoded(config)), (200, encoded(registry)), (200, encoded({'keys': keys}))]
            with patch.object(release, 'up', return_value=True), patch.object(release, 'request', side_effect=responses):
                self.assertEqual(release.operational_contract(), accepted)

    def test_frontend_must_match_promoted_bytes_and_private_api_must_deny_anonymous(self):
        with fixture() as (_, layout):
            (layout.current/'frontend').mkdir(parents=True)
            body = b'<html>Reviewed release</html>'
            (layout.current/'frontend/index.html').write_bytes(body)
            for response, accepted in [([(200, body), (401, b'')], True),
                                        ([(200, b'Other release')], False),
                                        ([(200, body), (200, b'private data')], False)]:
                with patch.object(release, 'request', side_effect=response):
                    self.assertEqual(release.ingress_contract(layout), accepted)


class Installation(unittest.TestCase):
    @contextmanager
    def environment(self):
        original = tempfile.TemporaryDirectory
        with fixture() as (_, layout), patch.object(release, 'command') as command, \
             patch.object(release, 'filesystem_probe') as probe, \
             patch.object(release, 'protected_file', side_effect=lambda path, *args: path.read_bytes()), \
             patch.object(release, 'atomic_new', side_effect=lambda path, data, mode: path.write_bytes(data)), \
             patch.object(release.tempfile, 'TemporaryDirectory', wraps=tempfile.TemporaryDirectory) as directory, \
             patch.dict(os.environ, {'SUDO_USER': 'azureuser'}), redirect_stdout(io.StringIO()):
            directory.side_effect = lambda **kwargs: original(prefix='sudo-review-', dir=layout.base)
            command.return_value = 'Sudo version 1.9.15p5\n'
            yield layout, command, probe

    def test_install_and_repeat_validate_sudo_and_do_not_start_or_enable_anything(self):
        with self.environment() as (layout, command, probe):
            release.install(layout)
            before = (layout.helper.read_bytes(), layout.sudoers.read_bytes())
            release.install(layout)
            self.assertEqual(before, (layout.helper.read_bytes(), layout.sudoers.read_bytes()))
            self.assertEqual(layout.sudoers.read_text(), release.SUDOERS)
            probe.assert_called()
            self.assertFalse(any('systemctl' in call.args[0][0] for call in command.call_args_list))

    def test_unknown_helper_or_policy_is_preserved_before_any_privilege_change(self):
        for which in ('helper', 'sudoers'):
            with self.environment() as (layout, command, probe):
                path = getattr(layout, which)
                path.write_bytes(b'preserve unknown file')
                with self.assertRaises(release.ReleaseError): release.install(layout)
                self.assertEqual(path.read_bytes(), b'preserve unknown file')
                probe.assert_not_called()
                command.assert_not_called()

    def test_full_sudo_failure_removes_only_files_created_by_this_install(self):
        with self.environment() as (layout, command, probe):
            original = Path(release.__file__).read_bytes()
            layout.helper.write_bytes(original)
            def commands(args, *unused):
                if args == ['/usr/sbin/visudo', '-c']: raise release.ReleaseError('Full policy check failed')
                return 'Sudo version 1.9.15p5\n'
            command.side_effect = commands
            with self.assertRaises(release.ReleaseError): release.install(layout)
            self.assertEqual(layout.helper.read_bytes(), original)
            self.assertFalse(layout.sudoers.exists())

    def test_native_probe_failure_prevents_granting_sudo(self):
        with self.environment() as (layout, command, probe):
            probe.side_effect = release.ReleaseError('Native FD probe failed')
            with self.assertRaises(release.ReleaseError): release.install(layout)
            self.assertFalse(layout.helper.exists())
            self.assertFalse(layout.sudoers.exists())

    def test_agent_cannot_install_the_privilege_boundary(self):
        with self.environment() as (layout, command, probe), patch.dict(os.environ, {'SUDO_USER': 'sahha-deploy'}):
            with self.assertRaises(release.ReleaseError): release.install(layout)
            command.assert_not_called()

    def test_reviewed_prior_helper_upgrades_and_policy_remains_exact(self):
        old = b'synthetic previously reviewed helper'
        def replace(path, expected, data, mode):
            self.assertEqual(path.read_bytes(), expected)
            path.write_bytes(data)
        with self.environment() as (layout, command, probe), \
             patch.object(release, 'PRE_RESET_HELPER_SHA256', hashlib.sha256(old).hexdigest()), \
             patch.object(release, 'atomic_replace', side_effect=replace) as replacement:
            layout.helper.write_bytes(old)
            layout.sudoers.write_text(release.SUDOERS, encoding='ascii', newline='\n')
            release.install(layout)
            self.assertEqual(layout.helper.read_bytes(), Path(release.__file__).read_bytes())
            self.assertEqual(layout.sudoers.read_text(), release.SUDOERS)
            replacement.assert_called_once()
            release.install(layout)
            replacement.assert_called_once()

    def test_failed_upgrade_readback_restores_known_prior_helper_and_retains_policy(self):
        old = b'synthetic previously reviewed helper'
        def replace(path, expected, data, mode):
            self.assertEqual(path.read_bytes(), expected)
            path.write_bytes(data)
        with self.environment() as (layout, command, probe), \
             patch.object(release, 'PRE_RESET_HELPER_SHA256', hashlib.sha256(old).hexdigest()), \
             patch.object(release, 'atomic_replace', side_effect=replace), \
             patch.object(release, 'check_installed', side_effect=release.ReleaseError('Readback failed')):
            layout.helper.write_bytes(old)
            layout.sudoers.write_text(release.SUDOERS, encoding='ascii', newline='\n')
            with self.assertRaisesRegex(release.ReleaseError, 'Readback failed'): release.install(layout)
            self.assertEqual(layout.helper.read_bytes(), old)
            self.assertEqual(layout.sudoers.read_text(), release.SUDOERS)

    def test_concurrent_helper_change_is_preserved_by_atomic_upgrade(self):
        with fixture() as (_, layout), patch.object(release, 'protected_file', side_effect=lambda path, *args: path.read_bytes()):
            layout.helper.write_bytes(b'concurrent version')
            with self.assertRaises(release.ReleaseError):
                release.atomic_replace(layout.helper, b'expected old bytes', b'replacement', 0o755)
            self.assertEqual(layout.helper.read_bytes(), b'concurrent version')


if __name__ == '__main__':
    unittest.main()
