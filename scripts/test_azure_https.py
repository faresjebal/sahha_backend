"""Validate fixed TLS site transitions and hooks without native Nginx or keys."""
from contextlib import contextmanager, redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import azure_https as https

ROOT = Path(__file__).resolve().parents[1]/'infrastructure/.state/https-tests'


@contextmanager
def fixture(*, large_hash=False):
    ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='fixture-', dir=ROOT) as temporary:
        root = Path(temporary).resolve()
        assert root.is_relative_to(ROOT.resolve())
        base = https.http.Layout(nginx=root/'nginx', www=root/'www')
        layout = https.Layout(base=base, certificates=root/'certificates')
        base.site.parent.mkdir(parents=True)
        layout.hook.parent.mkdir(parents=True)
        base.site.write_bytes(https.http.configuration(large_hash).encode('ascii'))
        with patch.object(https.http, 'preflight'), patch.object(https, 'check_certificates'), \
             patch.object(https.http, 'check_path'), patch.object(https, 'require_directory'), \
             patch.object(https.http, 'command') as command, redirect_stdout(io.StringIO()):
            yield layout, command


class HttpsTests(unittest.TestCase):
    def test_configuration_serves_spa_gateway_and_websockets_under_one_tls_origin(self):
        config = https.configuration()
        for line in ('listen 443 ssl;', 'ssl_protocols TLSv1.2 TLSv1.3;',
                     'root /opt/sahha/current/frontend;', 'proxy_pass http://127.0.0.1:8079;',
                     'proxy_http_version 1.1;', 'proxy_set_header Upgrade $http_upgrade;',
                     'proxy_set_header Connection $sahha_connection_upgrade;',
                     'location / { try_files $uri /index.html =503; }'):
            self.assertIn(line, config)
        self.assertEqual(config.count('location ^~ /.well-known/acme-challenge/'), 2)
        self.assertIn('return 308 https://'+https.HOST+'$request_uri;', config)
        self.assertIn('proxy_set_header Forwarded \'\';', config)
        self.assertIn('proxy_set_header X-Forwarded-For $remote_addr;', config)
        self.assertNotIn('$proxy_add_x_forwarded_for', config)
        self.assertIn('location ^~ /actuator/ { return 404; }', config)

    def test_http_site_transitions_and_repeat_retains_exact_tls_site(self):
        with fixture(large_hash=True) as (layout, command):
            https.install(layout)
            expected = layout.base.site.read_bytes()
            self.assertEqual(expected.decode(), https.configuration(True))
            self.assertEqual(layout.hook.read_text(), https.renewal_hook())
            https.install(layout)
            self.assertEqual(layout.base.site.read_bytes(), expected)

    def test_site_conflict_preserves_original_and_creates_no_hook(self):
        with fixture() as (layout, command):
            layout.base.site.write_text('unrelated-site')
            with self.assertRaisesRegex(ValueError, 'differs'):
                https.install(layout)
            self.assertEqual(layout.base.site.read_text(), 'unrelated-site')
            self.assertFalse(layout.hook.exists())

    def test_existing_hook_conflict_prevents_site_change(self):
        with fixture() as (layout, command):
            layout.hook.write_text('unrelated-hook')
            previous = layout.base.site.read_bytes()
            with self.assertRaisesRegex(ValueError, 'hook differs'):
                https.install(layout)
            self.assertEqual(layout.base.site.read_bytes(), previous)
            self.assertEqual(layout.hook.read_text(), 'unrelated-hook')

    def test_failed_tls_test_restores_http_site_and_removes_only_new_hook(self):
        with fixture() as (layout, command):
            previous = layout.base.site.read_bytes()
            command.side_effect = ['', ValueError('simulated invalid TLS'), '', '']
            with self.assertRaisesRegex(ValueError, 'simulated invalid TLS'):
                https.install(layout)
            self.assertEqual(layout.base.site.read_bytes(), previous)
            self.assertFalse(layout.hook.exists())

    def test_timer_failure_restores_previous_site_and_preserves_existing_hook(self):
        with fixture() as (layout, command):
            layout.hook.write_bytes(https.renewal_hook().encode('ascii'))
            previous = layout.base.site.read_bytes()
            command.side_effect = ['', '', '', ValueError('simulated timer failure'), '', '']
            with self.assertRaisesRegex(ValueError, 'simulated timer'):
                https.install(layout)
            self.assertEqual(layout.base.site.read_bytes(), previous)
            self.assertEqual(layout.hook.read_text(), https.renewal_hook())

    def test_rollback_reload_failure_reports_it_and_cleans_only_new_hook(self):
        with fixture() as (layout, command):
            previous = layout.base.site.read_bytes()
            command.side_effect = ['', ValueError('simulated invalid TLS'), ValueError('rollback test failed')]
            with self.assertRaisesRegex(ValueError, 'rollback reload needs inspection'):
                https.install(layout)
            self.assertEqual(layout.base.site.read_bytes(), previous)
            self.assertFalse(layout.hook.exists())

    def test_missing_or_wrong_certificate_stops_before_site_or_hook_writes(self):
        with fixture() as (layout, command), patch.object(https, 'check_certificates', side_effect=ValueError('wrong certificate')):
            previous = layout.base.site.read_bytes()
            with self.assertRaisesRegex(ValueError, 'wrong certificate'):
                https.install(layout)
            self.assertEqual(layout.base.site.read_bytes(), previous)
            self.assertFalse(layout.hook.exists())

    def test_certificate_link_cannot_leave_its_managed_archive(self):
        layout = https.Layout()
        fake_link = type('Metadata', (), {'st_uid': 0, 'st_gid': 0, 'st_mode': 0o120777})()
        with patch.object(https, 'require_directory'), patch.object(Path, 'lstat', return_value=fake_link), \
             patch.object(Path, 'resolve', side_effect=lambda strict=True: Path('/etc/letsencrypt/archive')/https.HOST), \
             patch.object(https.http, 'check_path'):
            with self.assertRaisesRegex(ValueError, 'archive'):
                https.check_certificates(layout)

    def test_certificate_hostname_mismatch_is_not_accepted(self):
        layout = https.Layout()
        archive = layout.certificates/'archive'/https.HOST
        fake_link = type('Metadata', (), {'st_uid': 0, 'st_gid': 0, 'st_mode': 0o120777})()

        def resolve(path, strict=False):
            if path.name in ('fullchain.pem', 'privkey.pem'):
                return archive/path.name.replace('.pem', '1.pem')
            return path

        with patch.object(https, 'require_directory'), patch.object(Path, 'lstat', return_value=fake_link), \
             patch.object(Path, 'resolve', autospec=True, side_effect=resolve), \
             patch.object(https.http, 'check_path'), \
             patch.object(https.http, 'command', side_effect=['', 'Hostname example.invalid does NOT match certificate']):
            with self.assertRaisesRegex(ValueError, 'does not match'):
                https.check_certificates(layout)

    def test_unrecognised_line_endings_are_preserved_as_a_conflict(self):
        with fixture() as (layout, command):
            previous = https.http.configuration().replace('\n', '\r\n').encode('ascii')
            layout.base.site.write_bytes(previous)
            with self.assertRaisesRegex(ValueError, 'differs'):
                https.install(layout)
            self.assertEqual(layout.base.site.read_bytes(), previous)
            self.assertFalse(layout.hook.exists())

    def test_renewal_hook_is_targeted_and_tests_before_reloading(self):
        hook = https.renewal_hook()
        self.assertIn('${RENEWED_LINEAGE:-}', hook)
        self.assertIn('/etc/letsencrypt/live/'+https.HOST, hook)
        self.assertLess(hook.index('/usr/sbin/nginx -t'), hook.index('/usr/bin/systemctl reload'))
        self.assertNotIn('privkey', hook)


if __name__ == '__main__':
    unittest.main(verbosity=2)
