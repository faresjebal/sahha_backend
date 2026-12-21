#!/usr/bin/env python3
"""Read-only named-VM capture prerequisites; emit counts/state, never credentials."""
import json
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys

SERVICES = 'discovery config auth organisation patient scheduling clinical communication notification file audit gateway'.split()
UNITS = ['sahha-'+service+'.service' for service in SERVICES]
ENV = {'PATH': '/usr/sbin:/usr/bin:/sbin:/bin', 'LC_ALL': 'C',
       'PGOPTIONS': '-c default_transaction_read_only=on -c statement_timeout=10000'}
SQL = """BEGIN READ ONLY;
SELECT json_build_object(
 'accounts', (SELECT count(*) FROM public.user_account),
 'active_accounts', (SELECT count(*) FROM public.user_account WHERE status='ACTIVE'),
 'pending_accounts', (SELECT count(*) FROM public.user_account WHERE status='PENDING_VERIFICATION'),
 'active_platform_admins', (
   SELECT count(*) FROM public.user_platform_role ur
   JOIN public.platform_role r ON r.id=ur.role_id
   JOIN public.user_account u ON u.id=ur.user_id
   WHERE ur.active AND r.code='PLATFORM_ADMIN' AND u.status='ACTIVE'),
 'synthetic_accounts', (SELECT count(*) FROM public.user_account
                       WHERE normalized_email LIKE '%@sahha.example.test'),
 'platform_role_present', (SELECT count(*)=1 FROM public.platform_role
                         WHERE id='a0000000-0000-4000-8000-000000000001'
                           AND code='PLATFORM_ADMIN'));
COMMIT;
"""


def require(condition, message):
    if not condition:
        raise ValueError(message)


def command(arguments, label, payload=None):
    result = subprocess.run(arguments, input=payload, capture_output=True, text=True,
                            timeout=25, cwd='/var/lib/postgresql', env=ENV)
    require(result.returncode == 0, label+' failed; raw output suppressed.')
    return result.stdout.strip()


def inspect():
    require(sys.platform == 'linux' and os.geteuid() == 0
            and socket.gethostname().split('.')[0] == 'sahha-demo-vm',
            'Read-only inspection requires sudo on sahha-demo-vm.')
    current = Path('/opt/sahha/current')
    info = current.lstat()
    require(stat.S_ISLNK(info.st_mode) and info.st_uid == 0, 'Active release pointer is not a root-owned link.')
    target = os.readlink(current)
    require(re.fullmatch(r'releases/b[1-9][0-9]{0,19}-[0-9a-f]{12}', target), 'Unexpected active release pointer.')
    accounts = json.loads(command(['/usr/sbin/runuser', '-u', 'postgres', '--',
        '/usr/lib/postgresql/18/bin/psql', '-X', '-q', '-A', '-t', '-w',
        '-v', 'ON_ERROR_STOP=1', '-h', '/var/run/postgresql', '-p', '5432',
        '-U', 'postgres', '-d', 'sahha_auth'], 'Read-only Auth account counts', SQL))
    expected = {'accounts', 'active_accounts', 'pending_accounts', 'active_platform_admins',
                'synthetic_accounts', 'platform_role_present'}
    require(isinstance(accounts, dict) and set(accounts) == expected, 'Unexpected account-count response.')
    require(all(type(accounts[key]) is int and accounts[key] >= 0
                for key in expected-{'platform_role_present'})
            and type(accounts['platform_role_present']) is bool, 'Invalid account counts.')
    output = command(['/usr/bin/systemctl', 'show', *UNITS, '--no-pager',
                      '-p', 'Id', '-p', 'ActiveState', '-p', 'SubState', '-p', 'UnitFileState'],
                     'Read-only application state inspection')
    states = {}
    for block in output.split('\n\n'):
        fields = dict(line.split('=', 1) for line in block.splitlines() if '=' in line)
        name = fields.pop('Id', '')
        require(name in UNITS and name not in states
                and set(fields) == {'ActiveState', 'SubState', 'UnitFileState'}, 'Unexpected application-state response.')
        require(fields['ActiveState'] in ('active', 'inactive', 'failed', 'activating', 'deactivating')
                and re.fullmatch('[a-z-]+', fields['SubState'])
                and re.fullmatch('[a-z-]+', fields['UnitFileState']), 'Unexpected application-state field.')
        states[name] = fields
    require(set(states) == set(UNITS), 'Application-state collection is incomplete.')
    return {'schema': 'sahha-cloud-capture-state-v1', 'status': 'READ_ONLY_INSPECTION_COMPLETE',
            'vm': 'sahha-demo-vm', 'release_id': target.removeprefix('releases/'),
            'accounts': accounts, 'services': states,
            'active_service_count': sum(value['ActiveState'] == 'active' for value in states.values()),
            'data_changed': False}


if __name__ == '__main__':
    try:
        require(not sys.argv[1:], 'This read-only inspector accepts no arguments.')
        print(json.dumps(inspect(), sort_keys=True))
    except ValueError as error:
        print('STOP: '+str(error), file=sys.stderr)
        raise SystemExit(1)
    except (OSError, KeyError, TypeError, subprocess.SubprocessError):
        print('STOP: read-only capture inspection unavailable; raw diagnostics suppressed.', file=sys.stderr)
        raise SystemExit(1)
