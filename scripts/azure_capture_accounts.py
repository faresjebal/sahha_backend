#!/usr/bin/env python3
"""One-time synthetic Auth bootstrap for the already-inspected Sahha demo VM.

No plaintext passwords are accepted. No existing identity/credential is updated.
Executed over the operator's existing SSH connection, never installed as a service.
"""
import json
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys

KEYS = ('platform', 'organisationAdmin', 'otherAdmin', 'doctorA', 'doctorB',
        'unrelatedDoctor', 'receptionist', 'patient')
NAMES = (('Nour', 'Mansour'), ('Sana', 'Ben Ali'), ('Youssef', 'Karim'),
         ('Amine', 'Haddad'), ('Leila', 'Ben Salem'), ('Omar', 'Nasser'),
         ('Maya', 'Trabelsi'), ('Adam', 'Gharbi'))
RELEASE = 'b2-2455b5189399'
ROLE = 'a0000000-0000-4000-8000-000000000001'
ENV = {'PATH': '/usr/sbin:/usr/bin:/sbin:/bin', 'LC_ALL': 'C',
       'PGOPTIONS': '-c statement_timeout=20000 -c lock_timeout=5000 '
                    '-c log_statement=none -c log_min_error_statement=panic '
                    '-c log_min_duration_statement=-1'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_payload(value):
    require(isinstance(value, dict) and set(value) == {'schema', 'release_id', 'accounts'}
            and value['schema'] == 'sahha-cloud-auth-bootstrap-v1'
            and value['release_id'] == RELEASE, 'Unexpected synthetic bootstrap target.')
    accounts = value['accounts']
    require(isinstance(accounts, list) and len(accounts) == len(KEYS), 'Eight synthetic identities are required.')
    for index, (key, names) in enumerate(zip(KEYS, NAMES), 1):
        item = accounts[index-1]
        require(isinstance(item, dict)
                and set(item) == {'key', 'id', 'email', 'firstName', 'lastName', 'bcrypt'}
                and item['key'] == key
                and item['id'] == f'c1000000-0000-4000-8000-{index:012d}'
                and item['email'] == 'cloud.'+key.lower()+'@sahha.example.test'
                and (item['firstName'], item['lastName']) == names
                and isinstance(item['bcrypt'], str)
                and re.fullmatch(r'\$2[ab]\$12\$[./A-Za-z0-9]{53}', item['bcrypt']),
                'Unexpected synthetic identity or password hash; nothing changed.')
    return accounts


def render_sql(value, *, dry_run=False):
    accounts = validate_payload(value)
    # Values are fully allowlisted above. Quote JSON independently as SQL text.
    seed = json.dumps(accounts, separators=(',', ':')).replace("'", "''")
    status = 'BOOTSTRAP_DRY_RUN_PASSED' if dry_run else 'SYNTHETIC_AUTH_READY'
    ending = 'ROLLBACK;' if dry_run else 'COMMIT;'
    return f"""BEGIN;
SET LOCAL ROLE sahha_auth_app;
SET LOCAL search_path = public, pg_catalog;
LOCK TABLE user_account, user_platform_role IN SHARE ROW EXCLUSIVE MODE;
CREATE TEMP TABLE capture_bootstrap_result(created integer NOT NULL) ON COMMIT DROP;
DO $capture_bootstrap$
DECLARE
  seed jsonb := '{seed}'::jsonb;
  item jsonb;
  existing user_account%ROWTYPE;
  uid uuid;
  event_id uuid;
  created_count integer := 0;
  empty_database boolean;
BEGIN
  IF current_database() <> 'sahha_auth' OR current_user <> 'sahha_auth_app'
     OR (SELECT count(*) FROM platform_role WHERE id='{ROLE}' AND code='PLATFORM_ADMIN') <> 1
  THEN RAISE EXCEPTION 'Synthetic bootstrap database/role mismatch'; END IF;
  SELECT NOT EXISTS(SELECT 1 FROM user_account) INTO empty_database;
  IF NOT empty_database AND (
      SELECT count(*) FROM user_account u JOIN jsonb_array_elements(seed) s
      ON u.id=(s->>'id')::uuid AND u.normalized_email=s->>'email') <> 8
  THEN RAISE EXCEPTION 'Existing accounts require review; bootstrap refused'; END IF;
  FOR item IN SELECT * FROM jsonb_array_elements(seed) LOOP
    uid := (item->>'id')::uuid;
    IF empty_database THEN
      INSERT INTO user_account(id,email,normalized_email,password_hash,first_name,last_name,status,email_verified_at)
      VALUES(uid,item->>'email',item->>'email',item->>'bcrypt',item->>'firstName',item->>'lastName','ACTIVE',CURRENT_TIMESTAMP);
      event_id := gen_random_uuid();
      INSERT INTO security_event(id,user_id,subject_user_id,event_type,result,reason_code,request_id,occurred_at)
      VALUES(event_id,uid,uid,'SYNTHETIC_ACCOUNT_BOOTSTRAPPED','SUCCESS','CLOUD_DEMO_SYNTHETIC_ONLY','cloud-demo-{RELEASE}',CURRENT_TIMESTAMP);
      created_count := created_count+1;
    ELSE
      SELECT * INTO STRICT existing FROM user_account WHERE id=uid;
      IF existing.email <> item->>'email' OR existing.normalized_email <> item->>'email'
         OR existing.password_hash <> item->>'bcrypt' OR existing.status <> 'ACTIVE'
         OR existing.email_verified_at IS NULL
         OR existing.first_name <> item->>'firstName' OR existing.last_name <> item->>'lastName'
      THEN RAISE EXCEPTION 'Existing synthetic identity differs; no reset permitted'; END IF;
    END IF;
    IF item->>'key' = 'platform' THEN
      IF empty_database THEN
        INSERT INTO user_platform_role(id,user_id,role_id,assigned_by_user_id)
        VALUES(gen_random_uuid(),uid,'{ROLE}',uid);
        INSERT INTO security_event(id,user_id,subject_user_id,event_type,result,reason_code,request_id,occurred_at)
        VALUES(gen_random_uuid(),uid,uid,'SYNTHETIC_PLATFORM_ROLE_BOOTSTRAPPED','SUCCESS','CLOUD_DEMO_SYNTHETIC_ONLY','cloud-demo-{RELEASE}',CURRENT_TIMESTAMP);
      END IF;
      IF (SELECT count(*) FROM user_platform_role WHERE user_id=uid AND active) <> 1
         OR NOT EXISTS(SELECT 1 FROM user_platform_role WHERE user_id=uid AND role_id='{ROLE}' AND active)
      THEN RAISE EXCEPTION 'Synthetic platform authority differs'; END IF;
    ELSIF EXISTS(SELECT 1 FROM user_platform_role WHERE user_id=uid AND active) THEN
      RAISE EXCEPTION 'Non-platform synthetic account has global authority';
    END IF;
  END LOOP;
  IF empty_database THEN
    INSERT INTO auth_outbox_event(id,security_event_id,event_type,payload,occurred_at,next_attempt_at)
    SELECT gen_random_uuid(),e.id,e.event_type,
      jsonb_build_object('eventId',e.id,'userId',e.user_id,'subjectUserId',e.subject_user_id,
        'eventType',e.event_type,'result',e.result,'reasonCode',e.reason_code,'requestId',e.request_id,'occurredAt',e.occurred_at),
      e.occurred_at,e.occurred_at FROM security_event e
      WHERE e.request_id='cloud-demo-{RELEASE}' AND e.reason_code='CLOUD_DEMO_SYNTHETIC_ONLY'
        AND e.event_type IN ('SYNTHETIC_ACCOUNT_BOOTSTRAPPED','SYNTHETIC_PLATFORM_ROLE_BOOTSTRAPPED')
        AND e.user_id IN (SELECT (s->>'id')::uuid FROM jsonb_array_elements(seed) s);
  END IF;
  INSERT INTO capture_bootstrap_result VALUES(created_count);
END;
$capture_bootstrap$;
SELECT json_build_object('schema','sahha-cloud-auth-bootstrap-result-v1',
 'status','{status}','release_id','{RELEASE}',
 'created',(SELECT created FROM capture_bootstrap_result),'synthetic_accounts',8,
 'platform_administrators',1,'existing_credentials_changed',false);
{ending}
"""


def bootstrap(value):
    validate_payload(value)
    require(sys.platform == 'linux' and os.geteuid() == 0
            and socket.gethostname().split('.')[0] == 'sahha-demo-vm',
            'Synthetic bootstrap requires sudo on sahha-demo-vm.')
    current = Path('/opt/sahha/current')
    info = current.lstat()
    require(stat.S_ISLNK(info.st_mode) and info.st_uid == 0
            and os.readlink(current) == 'releases/'+RELEASE, 'Reviewed release is not active; nothing changed.')
    units = ['sahha-'+name+'.service' for name in
             'discovery config auth organisation patient scheduling clinical communication notification file audit gateway'.split()]
    active = subprocess.run(['/usr/bin/systemctl', 'is-active', *units],
                            capture_output=True, text=True, timeout=10, env=ENV, cwd='/')
    require(active.returncode == 0 and active.stdout.splitlines() == ['active']*12,
            'All twelve applications must be active before bootstrap.')
    arguments = ['/usr/sbin/runuser', '-u', 'postgres', '--',
        '/usr/lib/postgresql/18/bin/psql', '-X', '-q', '-A', '-t', '-w', '-v', 'ON_ERROR_STOP=1',
        '-h', '/var/run/postgresql', '-p', '5432', '-U', 'postgres', '-d', 'sahha_auth']
    response = None
    for dry_run in (True, False):
        result = subprocess.run(arguments, input=render_sql(value, dry_run=dry_run),
            capture_output=True, text=True, timeout=25, env=ENV, cwd='/var/lib/postgresql')
        require(result.returncode == 0,
                ('Auth rollback preflight' if dry_run else 'Auth bootstrap transaction')
                +' failed; raw diagnostics suppressed. Existing credentials were not reset.')
        response = json.loads(result.stdout.strip())
        require(response.get('status') == ('BOOTSTRAP_DRY_RUN_PASSED' if dry_run else 'SYNTHETIC_AUTH_READY')
                and response.get('created') in (0, 8), 'Unexpected bootstrap receipt; inspect before continuing.')
    response['rollback_preflight_passed'] = True
    return response


if __name__ == '__main__':
    try:
        require(not sys.argv[1:], 'This operator accepts no arguments.')
        # The fixed Windows driver injects BOOTSTRAP_PAYLOAD in this interpreter.
        require('BOOTSTRAP_PAYLOAD' in globals(), 'Run using the reviewed cloud demo driver.')
        print(json.dumps(bootstrap(BOOTSTRAP_PAYLOAD), sort_keys=True))
    except ValueError as error:
        print('STOP: '+str(error), file=sys.stderr)
        raise SystemExit(1)
    except (OSError, TypeError, KeyError, subprocess.SubprocessError):
        print('STOP: synthetic bootstrap unavailable; raw diagnostics suppressed.', file=sys.stderr)
        raise SystemExit(1)
