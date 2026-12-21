"""Exercise the real bootstrap SQL in an owned, disposable local PostgreSQL 18 cluster.

Only fake hashes and synthetic fixture rows enter this cluster. No VM/network calls.
"""
import importlib.util
import json
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
from datetime import datetime
import re
import time
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('capture_accounts', ROOT/'scripts/azure_capture_accounts.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
BIN = Path('C:/Program Files/PostgreSQL/18/bin')


def native_command(arguments, log):
    # A Windows database launcher can exit while its server still holds inherited
    # pipe handles. Wait for the launcher process, never for a daemon-owned pipe.
    with log.open('a', encoding='utf-8') as output:
        return subprocess.run(arguments, stdin=subprocess.DEVNULL, stdout=output,
                              stderr=output, timeout=35,
                              creationflags=subprocess.CREATE_NO_WINDOW if sys.platform=='win32' else 0)


def owns_fixture_process(info, pid_data, directory):
    try:
        lines = pid_data.splitlines()
        data = (directory/'data').resolve(strict=True)
        tokens = [value.strip('"') for value in re.findall(r'"[^"]*"|\S+', info['CommandLine'])]
        position = tokens.index('-D')
        started = datetime.fromisoformat(info['startedUtc'].replace('Z','+00:00')).timestamp()
        return (int(lines[0]) == info['ProcessId']
                and Path(lines[1]).resolve(strict=True) == data
                and Path(info['ExecutablePath']).resolve(strict=True) == (BIN/'postgres.exe').resolve(strict=True)
                and Path(tokens[position+1]).resolve(strict=True) == data
                and abs(started-float(lines[2])) < 10)
    except (KeyError,TypeError,ValueError,IndexError,OSError):
        return False


def recover_interrupted_fixture():
    # This exact directory belongs to the user-reported timed-out capture check.
    # Never discover or stop an arbitrary PostgreSQL installation or listening PID.
    base = ROOT/'infrastructure/.state/cloud-media/bootstrap-tests'
    directory = base/'OWNED-TEST-x96bk1i8'
    if not directory.exists(): return
    resolved = directory.resolve(strict=True)
    if resolved.parent != base.resolve(strict=True) or directory.is_symlink():
        raise RuntimeError('Interrupted fixture path differs; automatic cleanup refused.')
    pid_file = directory/'data/postmaster.pid'
    if not pid_file.is_file(): return
    pid_data = pid_file.read_text(encoding='utf-8')
    lines = pid_data.splitlines()
    if not lines or not re.fullmatch(r'[1-9][0-9]{0,9}',lines[0]):
        raise RuntimeError('Interrupted fixture PID is invalid; cleanup refused.')
    pid = int(lines[0])
    query = ("$ErrorActionPreference='Stop'; Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(pid)+
             "' | Select-Object ProcessId,ExecutablePath,CommandLine,@{Name='startedUtc';Expression={"+
             "$_.CreationDate.ToUniversalTime().ToString('o')}} | ConvertTo-Json -Compress")
    result = subprocess.run(['powershell.exe','-NoLogo','-NoProfile','-NonInteractive','-Command',query],
                            capture_output=True,text=True,timeout=12,
                            creationflags=subprocess.CREATE_NO_WINDOW if sys.platform=='win32' else 0)
    if result.returncode: raise RuntimeError('Interrupted fixture ownership query failed; no process stopped.')
    if not result.stdout.strip(): return
    info = json.loads(result.stdout)
    if not owns_fixture_process(info,pid_data,directory):
        raise RuntimeError('Interrupted fixture process ownership differs; no process stopped.')
    print('CAPTURE_CHECK: stopping verified interrupted local test database',flush=True)
    stopped = native_command([str(BIN/'pg_ctl.exe'),'-D',str(directory/'data'),'-m','fast','-w','-t','20','stop'],
                             directory/'capture-cleanup.log')
    if stopped.returncode: raise RuntimeError('Interrupted fixture did not stop; inspect its local log.')


def payload():
    return {'schema': 'sahha-cloud-auth-bootstrap-v1', 'release_id': module.RELEASE,
            'accounts': [{'key': key, 'id': f'c1000000-0000-4000-8000-{index:012d}',
                          'email': 'cloud.'+key.lower()+'@sahha.example.test',
                          'firstName': names[0], 'lastName': names[1],
                          'bcrypt': '$2a$12$'+'.'*53}
                         for index, (key, names) in enumerate(zip(module.KEYS, module.NAMES), 1)]}


class PayloadBoundaryTests(unittest.TestCase):
    def test_daemon_child_output_does_not_hold_launcher_open(self):
        base = ROOT/'infrastructure/.state/cloud-media/bootstrap-launch-tests'
        base.mkdir(parents=True,exist_ok=True)
        directory = Path(tempfile.mkdtemp(prefix='PIPE-REGRESSION-',dir=base))
        script = 'import subprocess,sys; subprocess.Popen([sys.executable,"-c","import time; time.sleep(3)"],creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0)); print("launcher exited")'
        started = time.monotonic()
        result = native_command([sys.executable,'-c',script],directory/'launcher.log')
        self.assertEqual(result.returncode,0)
        self.assertLess(time.monotonic()-started,2.5,'Launcher waited for the background child instead of its own exit.')

    def test_recovery_rejects_unrelated_or_reused_process_identity(self):
        base = ROOT/'infrastructure/.state/cloud-media/bootstrap-launch-tests'
        base.mkdir(parents=True,exist_ok=True)
        directory = Path(tempfile.mkdtemp(prefix='OWNERSHIP-',dir=base))
        data = directory/'data'; data.mkdir()
        pid_data = f'12345\n{data}\n1700000000\n'
        info = {'ProcessId':12345,'ExecutablePath':str(BIN/'postgres.exe'),
                'CommandLine':f'"{BIN / "postgres.exe"}" -D "{data}"',
                'startedUtc':'2023-11-14T22:13:20Z'}
        self.assertTrue(owns_fixture_process(info,pid_data,directory))
        for changed in ({'ProcessId':54321},{'CommandLine':'postgres.exe -D unrelated'},
                        {'startedUtc':'2023-11-14T22:15:20Z'}, {'ExecutablePath':sys.executable}):
            self.assertFalse(owns_fixture_process({**info,**changed},pid_data,directory))

    def test_reject_personal_addresses_plaintext_and_arbitrary_authority(self):
        self.assertEqual(len(module.validate_payload(payload())), 8)
        for change in ('email', 'bcrypt', 'release', 'password', 'role', 'id'):
            invalid = payload()
            if change == 'email': invalid['accounts'][0]['email'] = 'real@example.com'
            if change == 'bcrypt': invalid['accounts'][0]['bcrypt'] = "bad';SELECT 1;--"
            if change == 'release': invalid['release_id'] = 'b3-111111111111'
            if change == 'password': invalid['accounts'][0]['password'] = 'must-not-be-accepted'
            if change == 'role': invalid['accounts'][1]['platformRoles'] = ['PLATFORM_ADMIN']
            if change == 'id': invalid['accounts'][0]['id'] = 'c1000000-0000-4000-8000-000000000002'
            with self.subTest(change=change), self.assertRaises(ValueError):
                module.render_sql(invalid)

    @unittest.skipIf(sys.platform == 'linux', 'Run wrong-OS guard on the local Windows operator host.')
    def test_refuse_wrong_host_before_invoking_any_command(self):
        from unittest.mock import patch
        with patch.object(module.subprocess, 'run') as called:
            with self.assertRaisesRegex(ValueError, 'requires sudo on sahha-demo-vm'):
                module.bootstrap(payload())
            called.assert_not_called()


class BootstrapTransactionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (BIN/'initdb.exe').is_file():
            raise RuntimeError('Required local PostgreSQL 18 test binary is absent.')
        base = ROOT/'infrastructure/.state/cloud-media/bootstrap-tests'
        base.mkdir(parents=True, exist_ok=True)
        recover_interrupted_fixture()
        cls.directory = Path(tempfile.mkdtemp(prefix='OWNED-TEST-', dir=base))
        cls.data = cls.directory/'data'
        with socket.socket() as probe:
            probe.bind(('127.0.0.1', 0))
            cls.port = probe.getsockname()[1]
        cls.started = False
        cls.addClassCleanup(cls.stop)
        print('CAPTURE_CHECK: initialising isolated local test database',flush=True)
        cls.command('initdb', ['-D', str(cls.data), '-U', 'capture_test_super', '-A', 'trust', '--no-locale', '-E', 'UTF8'])
        # Cleanup must run even if pg_ctl reports an error after starting a server.
        cls.started = True
        print('CAPTURE_CHECK: starting isolated local test database',flush=True)
        cls.command('pg_ctl', ['-D', str(cls.data), '-l', str(cls.directory/'postgres.log'), '-o',
                              f'-h 127.0.0.1 -p {cls.port}', '-w', '-t', '20', 'start'])
        print('CAPTURE_CHECK: verifying Auth transaction rollback and retention',flush=True)
        cls.sql('CREATE ROLE sahha_auth_app NOLOGIN;\nCREATE DATABASE sahha_auth OWNER sahha_auth_app;', database='postgres')
        migrations = ROOT/'auth-service/src/main/resources/db/migration'
        sql = 'SET ROLE sahha_auth_app;\n'+ '\n'.join(path.read_text() for path in sorted(migrations.glob('V[1-5]__*.sql')))
        cls.sql(sql)

    @classmethod
    def command(cls, name, arguments, input=None, allow_failure=False):
        if name in ('initdb','pg_ctl'):
            log = cls.directory/(name+'-output.log')
            result = native_command([str(BIN/(name+'.exe')),*arguments],log)
        else:
            result = subprocess.run([str(BIN/(name+'.exe')), *arguments], input=input,
                                    capture_output=True, text=True, timeout=35)
        if not allow_failure and result.returncode:
            diagnostic = log.read_text(encoding='utf-8',errors='replace') if name in ('initdb','pg_ctl') else result.stderr
            (cls.directory/'fixture-failure.txt').write_text(diagnostic, encoding='utf-8')
            raise RuntimeError('Owned local fixture command failed: '+name+'; details saved only in the private test directory.')
        return result

    @classmethod
    def sql(cls, value, database='sahha_auth', allow_failure=False):
        return cls.command('psql', ['-X', '-qAt', '-w', '-v', 'ON_ERROR_STOP=1', '-h', '127.0.0.1',
                          '-p', str(cls.port), '-U', 'capture_test_super', '-d', database], value, allow_failure)

    @classmethod
    def stop(cls):
        if cls.started and (cls.data/'postmaster.pid').is_file():
            cls.command('pg_ctl', ['-D', str(cls.data), '-m', 'fast', '-w', '-t', '20', 'stop'])
            print('CAPTURE_CHECK: isolated local test database stopped',flush=True)
            cls.started = False

    def test_atomic_create_retention_conflict_and_failure(self):
        data = payload()
        # Validate rejection before SQL generation, including plaintext/password injection.
        for change in ('email', 'bcrypt', 'release', 'password'):
            invalid = payload()
            if change == 'email': invalid['accounts'][0]['email'] = 'real@example.com'
            if change == 'bcrypt': invalid['accounts'][0]['bcrypt'] = "bad';SELECT 1;--"
            if change == 'release': invalid['release_id'] = 'b3-111111111111'
            if change == 'password': invalid['accounts'][0]['password'] = 'must-not-be-accepted'
            with self.assertRaises(ValueError): module.render_sql(invalid)
        self.sql("INSERT INTO user_account(id,email,normalized_email,password_hash,first_name,last_name,status) VALUES('f1000000-0000-4000-8000-000000000001','existing@example.test','existing@example.test','fixture','Existing','Fixture','ACTIVE');")
        self.assertNotEqual(self.sql(module.render_sql(data), allow_failure=True).returncode, 0)
        self.assertEqual(self.sql('SELECT count(*) FROM user_account;').stdout.strip(), '1')
        self.sql("DELETE FROM user_account WHERE id='f1000000-0000-4000-8000-000000000001';")
        # A database failure after several inserts must roll back accounts AND audit/outbox rows.
        self.sql("""CREATE FUNCTION fail_capture_fixture() RETURNS trigger LANGUAGE plpgsql AS $$
          BEGIN IF NEW.normalized_email='cloud.doctora@sahha.example.test' THEN RAISE EXCEPTION 'fixture interruption'; END IF; RETURN NEW; END $$;
          CREATE TRIGGER fail_capture_fixture BEFORE INSERT ON user_account FOR EACH ROW EXECUTE FUNCTION fail_capture_fixture();""")
        self.assertNotEqual(self.sql(module.render_sql(data), allow_failure=True).returncode, 0)
        self.assertEqual(self.sql('SELECT (SELECT count(*) FROM user_account),(SELECT count(*) FROM security_event),(SELECT count(*) FROM auth_outbox_event);').stdout.strip(), '0|0|0')
        self.sql('DROP TRIGGER fail_capture_fixture ON user_account; DROP FUNCTION fail_capture_fixture();')
        preflight = json.loads(self.sql(module.render_sql(data, dry_run=True)).stdout.strip())
        self.assertEqual(preflight['status'], 'BOOTSTRAP_DRY_RUN_PASSED')
        self.assertEqual(self.sql('SELECT count(*) FROM user_account;').stdout.strip(), '0')
        created = json.loads(self.sql(module.render_sql(data)).stdout.strip())
        self.assertEqual(created['created'], 8)
        self.assertEqual(self.sql("SELECT (SELECT count(*) FROM user_account),(SELECT count(*) FROM user_platform_role WHERE active),(SELECT count(*) FROM security_event),(SELECT count(*) FROM auth_outbox_event);").stdout.strip(), '8|1|9|9')
        retained = json.loads(self.sql(module.render_sql(data)).stdout.strip())
        self.assertEqual(retained['created'], 0)
        self.assertEqual(self.sql('SELECT count(*) FROM security_event;').stdout.strip(), '9')
        changed = payload()
        changed['accounts'][3]['bcrypt'] = '$2a$12$'+'a'*53
        self.assertNotEqual(self.sql(module.render_sql(changed), allow_failure=True).returncode, 0)
        self.assertEqual(self.sql("SELECT count(*) FROM user_account WHERE password_hash='$2a$12$"+'.'*53+"';").stdout.strip(), '8')
        # V4 requires LOCKED accounts to carry a lock expiry; keep the fixture
        # valid so this tests bootstrap retention rather than a schema violation.
        self.sql("UPDATE user_account SET status='LOCKED',locked_until=CURRENT_TIMESTAMP+INTERVAL '1 hour' WHERE normalized_email='cloud.doctora@sahha.example.test';")
        self.assertNotEqual(self.sql(module.render_sql(data), allow_failure=True).returncode, 0)
        self.assertEqual(self.sql("SELECT status FROM user_account WHERE normalized_email='cloud.doctora@sahha.example.test';").stdout.strip(), 'LOCKED')
        self.assertEqual(self.sql('SELECT count(*) FROM security_event;').stdout.strip(), '9')


if __name__ == '__main__':
    unittest.main(verbosity=2)
