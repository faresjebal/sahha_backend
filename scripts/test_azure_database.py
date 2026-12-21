"""Unit contracts plus opt-in, disposable native PostgreSQL integration."""

import contextlib
import io
import json
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

import azure_database as bootstrap


class Contracts(unittest.TestCase):
    def test_exact_nine_domains_match_existing_bootstrap(self):
        source = Path(__file__).with_name("synthetic-db.mjs").read_text(encoding="utf-8")
        declaration = re.search(r"export const DOMAINS = Object.freeze\(\[(.*?)\]\)", source).group(1)
        self.assertEqual(tuple(re.findall(r"'([^']+)'", declaration)), bootstrap.SERVICES)

    def test_credentials_are_unique_256_bit_hex_and_round_trip(self):
        credentials = bootstrap.new_credentials()
        bootstrap.validate_credentials(credentials)
        for service, secret in credentials.items():
            content = bootstrap.environment_file(service, secret)
            self.assertEqual(bootstrap.parse_environment(service, content), secret)
            self.assertIn("jdbc:postgresql://127.0.0.1:5432/sahha_" + service, content)
            self.assertNotIn("SPRING_PROFILES_ACTIVE", content)

    def test_rejects_missing_duplicate_and_injected_credentials(self):
        for invalid in ({}, {service: "a" * 64 for service in bootstrap.SERVICES},
                        {**bootstrap.new_credentials(), "auth": "'; DROP ROLE postgres;--"}):
            with self.assertRaises(bootstrap.SetupError):
                bootstrap.validate_credentials(invalid)
        with self.assertRaises(bootstrap.SetupError):
            bootstrap.names("postgres;--")

    def test_rejects_tampered_environment(self):
        content = bootstrap.environment_file("auth", "a" * 64)
        for altered in (content.replace("127.0.0.1", "example.com"),
                        content.replace("sahha_auth_app", "postgres"),
                        content + "PGOPTIONS=unsafe\n", content.replace("PASSWORD=", "PASSWORD=$(")):
            with self.assertRaises(bootstrap.SetupError):
                bootstrap.parse_environment("auth", altered)

    def test_scram_contains_no_clear_secret_and_varies_salt(self):
        password = "a" * 64
        first, second = bootstrap.scram_verifier(password), bootstrap.scram_verifier(password)
        self.assertRegex(first, r"^SCRAM-SHA-256\$4096:[A-Za-z0-9+/=]+\$[A-Za-z0-9+/=]+:[A-Za-z0-9+/=]+$")
        self.assertNotIn(password, first)
        self.assertNotEqual(first, second)

    def test_environment_drops_inherited_injection(self):
        with patch.dict(os.environ, {"PGHOST": "remote", "PGPASSWORD": "secret", "PGOPTIONS": "unsafe",
                                     "PGSERVICEFILE": "foreign", "PYTHONPATH": "foreign"}):
            environment = bootstrap.clean_environment()
        self.assertNotIn("PGHOST", environment)
        self.assertNotIn("PGPASSWORD", environment)
        self.assertNotIn("PGOPTIONS", environment)
        self.assertNotIn("PGSERVICEFILE", environment)
        self.assertNotIn("PYTHONPATH", environment)

    def test_private_write_never_overwrites(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "test.env"
            bootstrap.private_write(target, "retained")
            with self.assertRaises(FileExistsError):
                bootstrap.private_write(target, "replacement")
            self.assertEqual(target.read_text(), "retained")

    def test_private_files_refuse_foreign_owner_permissions_symlinks_and_hardlinks(self):
        path = Mock()
        valid = dict(st_mode=stat.S_IFREG | 0o600, st_uid=0, st_nlink=1)
        path.lstat.return_value = Mock(**valid)
        bootstrap.require_private(path)
        for changes in ({"st_uid": 1000}, {"st_mode": stat.S_IFREG | 0o644},
                        {"st_mode": stat.S_IFLNK | 0o600}, {"st_nlink": 2}):
            path.lstat.return_value = Mock(**{**valid, **changes})
            with self.assertRaises(bootstrap.SetupError):
                bootstrap.require_private(path)

    def test_non_linux_platform_cannot_provision(self):
        with patch.object(bootstrap.sys, "platform", "win32"), patch.object(bootstrap, "Postgres") as pg:
            with self.assertRaises(bootstrap.SetupError):
                bootstrap.run("init")
            pg.assert_not_called()

    def test_client_uses_temporary_password_file_not_argv_or_environment(self):
        with tempfile.TemporaryDirectory() as directory:
            pg = bootstrap.Postgres(private_directory=directory)
            password = "a" * 64
            def execute(arguments, sql, environment):
                self.assertNotIn(password, str(arguments) + sql + str(environment))
                self.assertIn(password, Path(environment["PGPASSFILE"]).read_text())
                self.assertIn("-X", arguments)
                self.assertIn("-w", arguments)
                return subprocess.CompletedProcess(arguments, 0, "ok", "")
            with patch.object(pg, "execute", side_effect=execute):
                pg.client("auth", password, "sahha_auth")
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_preflight_refuses_public_listening_wrong_version_cluster_or_missing_extension(self):
        pg = bootstrap.Postgres()
        valid = dict(version=180000, port=5432, listen="localhost", identity="123",
                     directory="/var/lib/postgresql/18/main", extension=True)
        for changes in ({"listen": "*"}, {"listen": "0.0.0.0"}, {"version": 170000},
                        {"port": 15432}, {"directory": "/foreign"}, {"extension": False}):
            with patch.object(pg, "admin", return_value=json.dumps({**valid, **changes})):
                with self.assertRaises(bootstrap.SetupError):
                    bootstrap.preflight(pg)
        with patch.object(pg, "admin", return_value=json.dumps(valid)):
            self.assertEqual(bootstrap.preflight(pg), "123")

    def test_existing_role_or_database_refuses_before_write(self):
        pg = bootstrap.Postgres()
        with patch.object(pg, "admin", return_value="t") as admin:
            with self.assertRaises(bootstrap.SetupError):
                bootstrap.require_fresh(pg)
        self.assertEqual(admin.call_count, 1)
        self.assertTrue(admin.call_args.args[0].startswith("SELECT"))

    def test_provision_has_no_tables_or_clear_password_sql_or_reset(self):
        pg, credentials = bootstrap.Postgres(), bootstrap.new_credentials()
        with patch.object(pg, "admin") as admin:
            bootstrap.provision(pg, credentials)
        commands = "\n".join(call.args[0] for call in admin.call_args_list)
        self.assertEqual(admin.call_count, 36)
        self.assertEqual(commands.count("CREATE DATABASE"), 9)
        for secret in credentials.values():
            self.assertNotIn(secret, commands)
        for forbidden in ("CREATE TABLE", "DROP ", "TRUNCATE ", "ALTER ROLE", "GRANT ALL"):
            self.assertNotIn(forbidden, commands)

    def test_raw_database_errors_are_not_exposed(self):
        pg = bootstrap.Postgres()
        failure = subprocess.CompletedProcess([], 1, "private output", "private SQL and credentials")
        with patch.object(pg, "execute", return_value=failure):
            with self.assertRaises(bootstrap.SetupError) as caught:
                pg.admin("SELECT 1;")
        self.assertNotIn("private", str(caught.exception))
        with patch.object(bootstrap, "run", side_effect=ValueError("private secret")):
            with contextlib.redirect_stderr(io.StringIO()) as stderr:
                self.assertEqual(bootstrap.main(["verify"]), 1)
        self.assertNotIn("private secret", stderr.getvalue())

    def test_cli_does_not_accept_remote_targets_or_reset(self):
        for args in (["reset"], ["init", "--host", "remote"], ["init", "--force"]):
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as caught:
                    bootstrap.main(args)
            self.assertEqual(caught.exception.code, 2)


@unittest.skipUnless(os.environ.get("SAHHA_AZURE_DB_INTEGRATION") == "1",
                     "Set SAHHA_AZURE_DB_INTEGRATION=1 for a disposable native cluster")
class NativeIntegration(unittest.TestCase):
    def test_real_password_isolation_repeat_refusal_and_no_application_tables(self):
        binary_directory = Path(os.environ["SAHHA_TEST_PG_BIN"])
        suffix = ".exe" if os.name == "nt" else ""
        def binary(name):
            return str(binary_directory / (name + suffix))
        def command(arguments):
            # Windows postgres can inherit pg_ctl's pipe handles after pg_ctl
            # exits. Never wait for EOF from a long-lived server's inherited pipe.
            launching = arguments[-1] == "start"
            result = subprocess.run(arguments, text=True, stdin=subprocess.DEVNULL,
                                    stdout=subprocess.DEVNULL if launching else subprocess.PIPE,
                                    stderr=subprocess.DEVNULL if launching else subprocess.PIPE,
                                    env=bootstrap.clean_environment(), timeout=60)
            self.assertEqual(result.returncode, 0, "Disposable PostgreSQL command failed (output redacted).")
            return result.stdout
        self.assertRegex(command([binary("pg_ctl"), "--version"]), r"PostgreSQL\) 18\.")
        # OS picks an unused loopback port. Never stop or connect to existing clusters.
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            port = listener.getsockname()[1]
        with tempfile.TemporaryDirectory(prefix="sahha-azure-db-test-") as directory:
            root = Path(directory)
            data = root / "data"
            command([binary("initdb"), "-D", str(data), "-U", "postgres", "--encoding=UTF8",
                     "--locale=C", "--auth-local=trust", "--auth-host=scram-sha-256", "--no-instructions"])
            # Only disposable test administration uses loopback trust; all nine
            # application identities require SCRAM. The VM helper never edits HBA.
            (data / "pg_hba.conf").write_text(
                "local all all trust\nhost all postgres 127.0.0.1/32 trust\n"
                "host all all 127.0.0.1/32 scram-sha-256\n", encoding="utf-8")
            try:
                command([binary("pg_ctl"), "-D", str(data), "-l", str(root / "postgres.log"),
                         "-o", "-h 127.0.0.1 -p " + str(port), "-w", "start"])
                pg = bootstrap.Postgres(binary("psql"), (), "127.0.0.1", port, root)
                identity = bootstrap.preflight(pg, data.as_posix())
                self.assertTrue(identity.isdecimal())
                bootstrap.require_fresh(pg)
                credentials = bootstrap.new_credentials()
                bootstrap.provision(pg, credentials)
                first = bootstrap.verify(pg, credentials)
                self.assertIn("72 cross-database denials", first)
                self.assertEqual(bootstrap.verify(pg, credentials), first)
                for service in bootstrap.SERVICES:
                    database, _ = bootstrap.names(service)
                    count = pg.admin("SELECT count(*) FROM pg_tables WHERE schemaname='public';", database)
                    self.assertEqual(count, "0")
                with self.assertRaises(bootstrap.SetupError):
                    bootstrap.require_fresh(pg)
                # Independent extension prerequisite without installing it.
                self.assertEqual(pg.admin("SELECT trusted FROM pg_available_extension_versions "
                                         "WHERE name='btree_gist' LIMIT 1;"), "t")
            finally:
                # Exact newly-created data directory; never stop by process name/port.
                if (data / "postmaster.pid").exists():
                    command([binary("pg_ctl"), "-D", str(data), "-m", "fast", "-w", "stop"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
