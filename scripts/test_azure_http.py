"""Check HTTP setup retention/rollback; no native Nginx is executed here."""
from contextlib import contextmanager, redirect_stdout
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import azure_http as http

FIXTURES = Path(__file__).resolve().parents[1]/'infrastructure/.state/http-tests'


@contextmanager
def fixture():
    FIXTURES.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='fixture-', dir=FIXTURES) as temporary:
        root = Path(temporary).resolve()
        assert root.is_relative_to(FIXTURES.resolve())
        layout = http.Layout(nginx=root/'nginx', www=root/'www')
        (layout.nginx/'conf.d').mkdir(parents=True)
        layout.www.mkdir()
        with patch.object(http, 'preflight'), patch.object(http, 'check_path'), \
             patch.object(http, 'command') as command, redirect_stdout(io.StringIO()):
            yield layout, command


class HttpTests(unittest.TestCase):
    def test_configuration_only_exposes_challenge_and_returns_503_for_application(self):
        config = http.configuration()
        self.assertIn('server_name '+http.HOST+';', config)
        self.assertIn('location ^~ /.well-known/acme-challenge/', config)
        self.assertIn('try_files $uri =404;', config)
        self.assertIn('access_log off;', config)
        self.assertIn('return 503;', config)
        self.assertNotIn('proxy_pass', config)

    def test_create_and_repeat_retain_same_bytes(self):
        with fixture() as (layout, command):
            http.install(layout)
            first = layout.site.read_bytes()
            http.install(layout)
            self.assertEqual(layout.site.read_bytes(), first)
            self.assertEqual((layout.challenge/'sahha-connectivity-check').read_text(), http.PROBE)
            self.assertEqual(command.call_count, 4)

    def test_existing_site_conflict_prevents_other_writes(self):
        with fixture() as (layout, command):
            layout.site.write_text('unrelated configuration')
            with self.assertRaisesRegex(ValueError, 'differs'):
                http.install(layout)
            self.assertEqual(layout.site.read_text(), 'unrelated configuration')
            self.assertFalse(layout.webroot.exists())
            command.assert_not_called()

    def test_failed_nginx_test_removes_only_new_site(self):
        with fixture() as (layout, command):
            command.side_effect = ValueError('simulated syntax failure')
            sentinel = layout.nginx/'conf.d/unrelated.conf'
            sentinel.write_text('preserve')
            with self.assertRaisesRegex(ValueError, 'simulated'):
                http.install(layout)
            self.assertFalse(layout.site.exists())
            self.assertEqual(sentinel.read_text(), 'preserve')
            self.assertEqual(command.call_count, 1)

    def test_reload_failure_preserves_preexisting_site(self):
        with fixture() as (layout, command):
            layout.site.write_text(http.configuration())
            command.side_effect = ['', ValueError('simulated reload failure')]
            with self.assertRaisesRegex(ValueError, 'reload'):
                http.install(layout)
            self.assertEqual(layout.site.read_text(), http.configuration())

    def test_probe_conflict_is_preserved_before_site_creation(self):
        with fixture() as (layout, command):
            layout.challenge.mkdir(parents=True)
            probe = layout.challenge/'sahha-connectivity-check'
            probe.write_text('preserve')
            with self.assertRaisesRegex(ValueError, 'probe differs'):
                http.install(layout)
            self.assertEqual(probe.read_text(), 'preserve')
            self.assertFalse(layout.site.exists())
            command.assert_not_called()

    def test_atomic_writer_never_overwrites_an_existing_file(self):
        with fixture() as (layout, command):
            layout.site.write_text('preserve')
            with self.assertRaises(FileExistsError):
                http.write_new(layout.site, 'new content')
            self.assertEqual(layout.site.read_text(), 'preserve')
            self.assertEqual(list(layout.site.parent.glob('.sahha-http-*')), [])

    def test_host_guard_precedes_package_and_filesystem_work(self):
        with patch.object(http.sys, 'platform', 'win32'), patch.object(http, 'check_path') as metadata:
            with self.assertRaisesRegex(ValueError, 'sahha-demo-vm only'):
                http.preflight(http.Layout())
            metadata.assert_not_called()

    def test_explicit_hash_error_enables_larger_bucket_and_repeat_retains_it(self):
        with fixture() as (layout, command):
            command.side_effect = [http.HostnameHashError('hostname hash failed'), '', '']
            http.install(layout)
            self.assertEqual(layout.site.read_text(), http.configuration(large_hash=True))
            self.assertEqual(command.call_count, 3)
            command.side_effect = None
            http.install(layout)
            self.assertEqual(layout.site.read_text().count('server_names_hash_bucket_size'), 1)

    def test_hash_retry_failure_removes_new_site(self):
        with fixture() as (layout, command):
            command.side_effect = [http.HostnameHashError('hash failed'), ValueError('retry failed')]
            with self.assertRaisesRegex(ValueError, 'retry failed'):
                http.install(layout)
            self.assertFalse(layout.site.exists())

    def test_hash_retry_failure_restores_preexisting_managed_site(self):
        with fixture() as (layout, command):
            layout.site.write_text(http.configuration())
            command.side_effect = [http.HostnameHashError('hash failed'), ValueError('retry failed')]
            with self.assertRaisesRegex(ValueError, 'retry failed'):
                http.install(layout)
            self.assertEqual(layout.site.read_text(), http.configuration())

    def test_native_hash_failure_classified_without_leaking_raw_diagnostics(self):
        result = subprocess.CompletedProcess(['nginx', '-t'], 1, '',
            'could not build server_names_hash, you should increase server_names_hash_bucket_size: 64; PRIVATE_SENTINEL')
        with patch.object(http.subprocess, 'run', return_value=result):
            with self.assertRaises(http.HostnameHashError) as raised:
                http.command(['/usr/sbin/nginx', '-t'], 'Staged Nginx configuration test')
        self.assertIn('hostname hash bucket', str(raised.exception))
        self.assertNotIn('PRIVATE_SENTINEL', str(raised.exception))

    def test_unrelated_native_failure_does_not_claim_hostname_hash_cause(self):
        result = subprocess.CompletedProcess(['nginx', '-t'], 1, '',
            'unknown directive "PRIVATE_SENTINEL" in /etc/nginx/conf.d/sahha-demo.conf:9')
        with patch.object(http.subprocess, 'run', return_value=result):
            with self.assertRaises(ValueError) as raised:
                http.command(['/usr/sbin/nginx', '-t'], 'Staged Nginx configuration test')
        self.assertNotIsInstance(raised.exception, http.HostnameHashError)
        self.assertIn('unsupported configuration directive', str(raised.exception))
        self.assertIn('managed site line 9', str(raised.exception))
        self.assertNotIn('PRIVATE_SENTINEL', str(raised.exception))


if __name__ == '__main__':
    unittest.main(verbosity=2)
