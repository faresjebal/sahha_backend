#!/usr/bin/env python3
"""One-time PostgreSQL provisioning for the named Ubuntu demo VM; no migrations."""

import argparse
import base64
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import secrets
import socket
import stat
import subprocess
import sys
import tempfile

SERVICES = (
    "auth", "organisation", "patient", "scheduling", "clinical",
    "communication", "notification", "file", "audit",
)
STATE = Path("/etc/sahha/database")
PSQL = "/usr/lib/postgresql/18/bin/psql"
VM = "sahha-demo-vm"
KIND = "sahha-azure-database-v1"


class SetupError(Exception):
    """Only fixed, non-secret diagnostic messages may reach the terminal."""


def require(condition, message):
    if not condition:
        raise SetupError(message)


def names(service):
    require(service in SERVICES, "Unknown service.")
    database = "sahha_" + service
    return database, database + "_app"


def new_credentials():
    return {service: secrets.token_hex(32) for service in SERVICES}


def validate_credentials(credentials):
    require(isinstance(credentials, dict) and set(credentials) == set(SERVICES),
            "Credential service set does not match the nine services.")
    require(all(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value)
                for value in credentials.values()), "Invalid generated credential format.")
    require(len(set(credentials.values())) == len(SERVICES), "Credentials must be unique.")


def environment_file(service, password):
    database, role = names(service)
    require(bool(re.fullmatch(r"[0-9a-f]{64}", password)), "Invalid credential format.")
    prefix = service.upper() + "_DB_"
    return (prefix + "URL=jdbc:postgresql://127.0.0.1:5432/" + database + "\n"
            + prefix + "USERNAME=" + role + "\n"
            + prefix + "PASSWORD=" + password + "\n")


def parse_environment(service, content):
    lines = content.splitlines()
    require(len(lines) == 3, "Invalid service environment file.")
    prefix = service.upper() + "_DB_PASSWORD="
    require(lines[2].startswith(prefix), "Invalid password setting.")
    password = lines[2][len(prefix):]
    require(content == environment_file(service, password), "Unexpected service settings.")
    return password


def scram_verifier(password, salt=None):
    # Generated ASCII-only secrets need no SASLprep transformations. Send a
    # verifier, never the clear password, in CREATE ROLE (including server logs).
    require(bool(re.fullmatch(r"[0-9a-f]{64}", password)), "Invalid credential format.")
    salt = secrets.token_bytes(16) if salt is None else salt
    salted = hashlib.pbkdf2_hmac("sha256", password.encode("ascii"), salt, 4096)
    client = hmac.digest(salted, b"Client Key", "sha256")
    stored = hashlib.sha256(client).digest()
    server = hmac.digest(salted, b"Server Key", "sha256")
    encode = lambda value: base64.b64encode(value).decode("ascii")
    return "SCRAM-SHA-256$4096:" + encode(salt) + "$" + encode(stored) + ":" + encode(server)


def clean_environment():
    # No inherited PGHOST/PGSERVICE/PGOPTIONS/PGPASSWORD or user psql startup.
    allowed = ("PATH", "SystemRoot", "WINDIR", "TEMP", "TMP")
    return {**{key: os.environ[key] for key in allowed if key in os.environ},
            "LC_ALL": "C", "PGCONNECT_TIMEOUT": "5", "PGSSLMODE": "disable",
            "PGGSSENCMODE": "disable", "PGPASSFILE": os.devnull}


def private_write(path, content):
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(content)
        stream.flush()
        os.fsync(stream.fileno())


def require_private(path, directory=False):
    info = path.lstat()
    expected = stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode)
    require(expected and info.st_uid == 0 and stat.S_IMODE(info.st_mode) ==
            (0o700 if directory else 0o600) and (directory or info.st_nlink == 1),
            "Unsafe ownership, permissions, link or file type in /etc/sahha.")


def read_credentials(state):
    require_private(state, directory=True)
    credentials = {}
    for service in SERVICES:
        path = state / (service + ".env")
        require_private(path)
        credentials[service] = parse_environment(service, path.read_text(encoding="utf-8"))
    validate_credentials(credentials)
    return credentials


class Postgres:
    def __init__(self, psql=PSQL, admin_prefix=("/usr/sbin/runuser", "-u", "postgres", "--"),
                 host="/var/run/postgresql", port=5432, private_directory=STATE):
        self.psql, self.admin_prefix, self.host, self.port = psql, admin_prefix, host, port
        self.private_directory = private_directory

    def execute(self, arguments, sql, environment):
        try:
            return subprocess.run(arguments, input=sql, text=True, encoding="utf-8",
                                  capture_output=True, env=environment, timeout=20, check=False)
        except (OSError, subprocess.TimeoutExpired):
            raise SetupError("PostgreSQL command unavailable or timed out; no raw output shown.") from None

    def arguments(self, host, database, role):
        return [self.psql, "-X", "-q", "-A", "-t", "-w", "-v", "ON_ERROR_STOP=1",
                "-h", host, "-p", str(self.port), "-U", role, "-d", database]

    def admin(self, sql, database="postgres"):
        environment = clean_environment()
        environment["PGOPTIONS"] = ("-c log_statement=none -c log_min_error_statement=panic "
                                    "-c log_min_duration_statement=-1 -c log_min_duration_sample=-1 "
                                    "-c log_transaction_sample_rate=0")
        result = self.execute([*self.admin_prefix, *self.arguments(self.host, database, "postgres")],
                              sql, environment)
        require(result.returncode == 0, "PostgreSQL administration failed; saved credentials are retained.")
        return result.stdout.strip()

    def client(self, service, password, database):
        _, role = names(service)
        # Root-only, short-lived libpq password file; no password in argv or env.
        with tempfile.TemporaryDirectory(prefix="verify-", dir=self.private_directory) as directory:
            passfile = Path(directory) / "pgpass"
            private_write(passfile, "127.0.0.1:" + str(self.port) + ":*:" + role + ":" + password + "\n")
            environment = clean_environment()
            environment["PGPASSFILE"] = str(passfile)
            return self.execute(self.arguments("127.0.0.1", database, role),
                                "SELECT current_database() || ':' || current_user;", environment)


def preflight(pg, expected_data_directory="/var/lib/postgresql/18/main"):
    row = json.loads(pg.admin("SELECT json_build_object("
        "'version', current_setting('server_version_num')::int, "
        "'port', current_setting('port')::int, 'listen', current_setting('listen_addresses'), "
        "'directory', current_setting('data_directory'), "
        "'identity', (SELECT system_identifier::text FROM pg_control_system()), "
        "'extension', EXISTS (SELECT 1 FROM pg_available_extensions WHERE name='btree_gist'));"))
    require(row["version"] // 10000 == 18 and row["port"] == pg.port,
            "Expected PostgreSQL 18 on the configured local port.")
    require(row["directory"] == expected_data_directory, "Unexpected PostgreSQL cluster directory.")
    addresses = {value.strip() for value in row["listen"].split(",")}
    require(bool(addresses) and addresses <= {"localhost", "127.0.0.1", "::1"},
            "PostgreSQL must listen on loopback only; review its configuration first.")
    require(row["extension"], "PostgreSQL btree_gist is unavailable; Scheduling needs it.")
    require(bool(re.fullmatch(r"[0-9]+", row["identity"])), "Invalid cluster identity.")
    return row["identity"]


def require_fresh(pg):
    databases = ",".join("'" + names(service)[0] + "'" for service in SERVICES)
    roles = ",".join("'" + names(service)[1] + "'" for service in SERVICES)
    result = pg.admin("SELECT EXISTS (SELECT 1 FROM pg_database WHERE datname IN (" + databases
                      + ")) OR EXISTS (SELECT 1 FROM pg_roles WHERE rolname IN (" + roles + "));"
                      )
    require(result == "f", "Existing Sahha database or role found. Nothing is adopted or reset.")


def provision(pg, credentials):
    validate_credentials(credentials)
    for service in SERVICES:
        database, role = names(service)
        pg.admin("CREATE ROLE " + role + " LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE "
                 "NOREPLICATION NOBYPASSRLS PASSWORD '" + scram_verifier(credentials[service]) + "';")
        # Distinct psql invocations: CREATE DATABASE cannot run in a transaction.
        pg.admin("CREATE DATABASE " + database + " OWNER " + role + " TEMPLATE template0 ENCODING 'UTF8';")
        pg.admin("REVOKE ALL ON DATABASE " + database + " FROM PUBLIC;")
        pg.admin("REVOKE ALL ON SCHEMA public FROM PUBLIC;", database)


def verify(pg, credentials):
    validate_credentials(credentials)
    for service in SERVICES:
        database, role = names(service)
        safe = pg.admin("SELECT rolcanlogin AND NOT (rolsuper OR rolcreatedb OR rolcreaterole "
            "OR rolreplication OR rolbypassrls) AND NOT EXISTS "
            "(SELECT 1 FROM pg_auth_members WHERE member=r.oid) "
            "AND (SELECT pg_get_userbyid(datdba)='" + role + "' FROM pg_database WHERE datname='"
            + database + "') FROM pg_roles r WHERE rolname='" + role + "';")
        require(safe == "t", "Unsafe role privileges, membership, or database ownership: " + service)
        own = pg.client(service, credentials[service], database)
        require(own.returncode == 0 and own.stdout.strip() == database + ":" + role,
                "Own-database password login failed: " + service)
        wrong = pg.client(service, secrets.token_hex(32), database)
        require(wrong.returncode != 0 and "password authentication failed" in wrong.stderr.lower(),
                "Wrong-password denial was not verified: " + service)
        schema = pg.admin("SELECT has_schema_privilege('" + role + "', 'public', 'USAGE') "
            "AND has_schema_privilege('" + role + "', 'public', 'CREATE') "
            "AND NOT EXISTS (SELECT 1 FROM pg_namespace n, "
            "LATERAL aclexplode(coalesce(n.nspacl, acldefault('n', n.nspowner))) a "
            "WHERE n.nspname='public' AND a.grantee=0);", database)
        require(schema == "t", "Public schema owner/privileges are not isolated: " + service)
        for other in SERVICES:
            target, _ = names(other)
            if other == service:
                continue
            allowed = pg.admin("SELECT has_database_privilege('" + role + "','" + target
                               + "','CONNECT,CREATE,TEMP');")
            require(allowed == "f", "Cross-service database privilege found.")
            denied = pg.client(service, credentials[service], target)
            require(denied.returncode != 0 and "permission denied for database" in denied.stderr.lower(),
                    "Cross-service connection denial was not verified.")
    return "PASS: 9 own-database logins, 9 wrong-password denials, 72 cross-database denials; restricted roles and schemas."


def run(command):
    require(sys.platform == "linux" and os.geteuid() == 0, "Run with sudo on the Ubuntu VM only.")
    require(socket.gethostname().split(".")[0] == VM, "This helper targets sahha-demo-vm only.")
    require(Path(PSQL).is_file(), "Install the PostgreSQL 18 client first.")
    pg = Postgres()
    identity = preflight(pg)
    if command == "check":
        require_fresh(pg)
        require(not os.path.lexists(STATE), "Credential directory already exists; use verify, not init.")
        print("PASS: PostgreSQL 18, loopback-only, btree_gist available; all nine target names unused.")
        return

    import fcntl  # Linux-only; imported after platform guard for portable tests.

    if command == "init":
        STATE.parent.mkdir(mode=0o700, exist_ok=True)
    require_private(STATE.parent, directory=True)
    lock_path = STATE.parent / ".database-bootstrap.lock"
    fd = os.open(lock_path, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        require_private(lock_path)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SetupError("Another database operation is running.") from None
        if command == "init":
            require_fresh(pg)
            require(not os.path.lexists(STATE), "Credential directory already exists; no overwrite permitted.")
            STATE.mkdir(mode=0o700)
            credentials = new_credentials()
            validate_credentials(credentials)
            for service in SERVICES:
                private_write(STATE / (service + ".env"), environment_file(service, credentials[service]))
            private_write(STATE / "manifest.json", json.dumps({"kind": KIND, "identity": identity}) + "\n")
            # Persist all credentials before making any database change.
            directory_fd = os.open(STATE, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(directory_fd)
            finally:
                os.close(directory_fd)
            provision(pg, credentials)
        else:
            credentials = read_credentials(STATE)
            manifest_path = STATE / "manifest.json"
            require_private(manifest_path)
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            require(manifest == {"kind": KIND, "identity": identity}, "Cluster identity does not match saved setup.")
        print(verify(pg, credentials))
        print("Private settings: /etc/sahha/database/<service>.env (root only). Do not print or upload them.")
        print("No application tables, migrations, accounts, or application services were created or started.")
    finally:
        os.close(fd)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "init", "verify"))
    args = parser.parse_args(argv)
    try:
        run(args.command)
        return 0
    except SetupError as error:
        print("STOP: " + str(error), file=sys.stderr)
    except (OSError, ValueError, KeyError, TypeError):
        print("STOP: Setup/state could not be validated. No raw exception or secrets shown.", file=sys.stderr)
    except KeyboardInterrupt:
        print("STOP: Interrupted. Any generated credentials and databases are retained.", file=sys.stderr)
    print("Do not delete saved settings, reset databases, or rerun init after a partial failure. Ask for review.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
