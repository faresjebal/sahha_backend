"""Fixed-VM Auth mail setup, invoked with a private stdin payload by the operator.

SMTP preflight sends no mail. Install changes only Auth's private runtime and
three reviewed operator sources; only Auth is restarted. No verification bypass.
"""
from contextlib import redirect_stdout
from dataclasses import dataclass
import base64
import hashlib
import hmac
import http.client
import io
import json
import os
from pathlib import Path
import re
import smtplib
import socket
import ssl
import stat
import subprocess
import sys
import tempfile
import time
import types

LEGACY = {'azure_runtime_secrets.py':'5e665b4f74d13b777a1a1b35ce8bae1bb83d17162fc62ef50f08454acc548e35',
          'azure_origin.py':'f1a822c3434ed7c15b17e0cdc4ada7cc5efd727189f940ab49efa1a7e67d8a00',
          'azure_systemd.py':'f071d7b09146c898cd8aaa049637cc106afd6d27904102d11f3b86c33ac24aa1'}


class MailSetupError(Exception):
    pass


def require(value,message):
    if not value:raise MailSetupError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sources(payload):
    require(isinstance(payload,dict) and set(payload)=={'command','settings','sources'},'Unexpected operator payload.')
    require(payload['command'] in ('check','install'),'Only check or install is supported.')
    code=payload['sources']
    require(isinstance(code,dict) and set(code)==set(LEGACY),'Reviewed companion sources are incomplete.')
    decoded={}
    for name,item in code.items():
        require(isinstance(item,dict) and set(item)=={'base64','sha256'},'Unexpected companion metadata.')
        data=base64.b64decode(item['base64'],validate=True)
        require(len(data)<100000 and sha(data)==item['sha256'],'Companion source checksum failed.')
        compile(data,name,'exec')
        decoded[name]=data
    digest=sha(decoded['azure_runtime_secrets.py'])
    require(all(("DEPENDENCY_SHA256 = '"+digest+"'").encode() in decoded[name]
                for name in ('azure_origin.py','azure_systemd.py')),'Companion dependency pins do not match.')
    return decoded


def load_runtime(data):
    name='_sahha_mail_reviewed_runtime'
    module=types.ModuleType(name)
    module.__file__='/home/azureuser/azure_runtime_secrets.py'
    sys.modules[name]=module
    exec(compile(data,module.__file__,'exec'),module.__dict__)
    return module


def smtp_preflight(settings):
    try:
        with smtplib.SMTP(settings['spring.mail.host'],int(settings['spring.mail.port']),timeout=12) as client:
            client.ehlo()
            client.starttls(context=ssl.create_default_context())
            client.ehlo()
            client.login(settings['spring.mail.username'],settings['spring.mail.password'])
    except Exception:
        raise MailSetupError('SMTP TLS or authentication failed; no configuration changed. Check the existing Brevo SMTP key and account.') from None


@dataclass
class Snapshot:
    path: Path
    data: bytes
    uid: int
    gid: int
    mode: int


def snapshot(path,owners,mode):
    info=path.lstat()
    if mode is None:
        mode=stat.S_IMODE(info.st_mode)
        require(mode in (0o644,0o664),'Unexpected operator source permissions; nothing replaced.')
    require(stat.S_ISREG(info.st_mode) and info.st_nlink==1 and info.st_uid in owners
            and stat.S_IMODE(info.st_mode)==mode and info.st_size<150000,'Unexpected protected file metadata; nothing replaced.')
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
    with os.fdopen(fd,'rb') as stream:
        opened=os.fstat(stream.fileno())
        require(opened.st_ino==info.st_ino and opened.st_dev==info.st_dev,'Protected file changed during inspection.')
        data=stream.read(150001)
    require(len(data)<=150000,'Protected file too large.')
    return Snapshot(path,data,info.st_uid,info.st_gid,mode)


def replace(old,data):
    current=snapshot(old.path,{old.uid},old.mode)
    require(hmac.compare_digest(current.data,old.data),'Protected file changed concurrently; preserved.')
    fd,temporary=tempfile.mkstemp(prefix='.auth-mail-',dir=old.path.parent)
    temporary=Path(temporary)
    try:
        with os.fdopen(fd,'wb') as stream:
            os.fchmod(stream.fileno(),old.mode)
            os.fchown(stream.fileno(),old.uid,old.gid)
            stream.write(data);stream.flush();os.fsync(stream.fileno())
        os.replace(temporary,old.path)
    finally:
        temporary.unlink(missing_ok=True)
    require(snapshot(old.path,{old.uid},old.mode).data==data,'Protected file readback failed.')


def restart_auth():
    result=subprocess.run(['/usr/bin/systemctl','restart','sahha-auth.service'],capture_output=True,timeout=90)
    require(result.returncode==0,'Auth restart failed; configuration recovery is required.')


def healthy(timeout=100):
    deadline=time.monotonic()+timeout
    while time.monotonic()<deadline:
        try:
            conn=http.client.HTTPConnection('127.0.0.1',8081,timeout=3)
            try:
                conn.request('GET','/actuator/health/readiness')
                result=conn.getresponse();ready=result.status==200;result.read(8192)
            finally:conn.close()
            if ready:return
        except (OSError,http.client.HTTPException):pass
        time.sleep(2)
    raise MailSetupError('Auth did not become ready; previous configuration recovery is required.')


def install_transaction(updates,restart=restart_auth,readiness=healthy):
    changed=[]
    try:
        for old,data in updates:
            if old.data==data:continue
            changed.append((old,data));replace(old,data)
        if changed:
            restart();readiness()
    except Exception:
        recovered=True
        for old,new in reversed(changed):
            try:
                current=snapshot(old.path,{old.uid},old.mode)
                if current.data==old.data:continue
                require(current.data==new,'Changed file is not owned by this transaction.')
                replace(Snapshot(old.path,new,old.uid,old.gid,old.mode),old.data)
            except Exception:recovered=False
        if changed:
            try:restart();readiness()
            except Exception:recovered=False
        message='Mail install failed; previous files and Auth readiness restored.' if recovered else 'Mail install failed; recovery needs inspection. Do not repeat installation.'
        raise MailSetupError(message) from None
    return bool(changed)


def apply(payload):
    require(sys.platform=='linux' and os.geteuid()==0 and socket.gethostname().split('.')[0]=='sahha-demo-vm',
            'Run through the fixed-VM Windows operator only.')
    import pwd
    code=sources(payload)
    runtime=load_runtime(code['azure_runtime_secrets.py'])
    settings=runtime.validate_mail_settings(payload['settings'])
    paths=runtime.Paths()
    runtime.preflight(paths)
    composed=runtime.compose(paths)
    previous={service:runtime.read_protected(paths.runtime/(service+'-dependencies.properties')) for service in runtime.SERVICES}
    require(all(hmac.compare_digest(previous[name],runtime.render(values)) for name,values in composed.items()),
            'Existing service credentials differ from their reviewed sources; no file changed.')
    mail_before=runtime.retained_mail_settings(previous['auth'])
    require(not mail_before or mail_before==settings,'Existing cloud mail settings differ; credentials are preserved for review.')
    user=pwd.getpwnam('azureuser')
    public=[]
    for name,data in code.items():
        old=snapshot(Path('/home/azureuser')/name,{0,user.pw_uid},None)
        require(sha(old.data) in (LEGACY[name],sha(data)),'An existing operator helper differs; no file changed.')
        public.append((old,data))
    smtp_preflight(settings)
    result={'schema':'sahha-auth-mail-v1','status':'SMTP_PREFLIGHT_PASSED','smtpTlsAndLogin':'PASS',
            'mailWasConfigured':bool(mail_before),'emailDeliveryVerified':False,
            'dataChanged':False,'servicesRestarted':[]}
    if payload['command']=='check':return result
    composed['auth'].update(settings)
    auth=snapshot(paths.runtime/'auth-dependencies.properties',{0},0o600)
    new=runtime.render(composed['auth']).encode('ascii')
    # All existing non-mail fields, including signing/database credentials, stay exact.
    require({k:v for k,v in composed['auth'].items() if k not in runtime.MAIL_KEYS}
            == {k:v for k,v in runtime.compose(paths)['auth'].items() if k not in runtime.MAIL_KEYS},
            'Existing Auth dependencies changed; no update allowed.')
    changed=install_transaction(public+[(auth,new)])
    require(all(runtime.read_protected(paths.runtime/(name+'-dependencies.properties'))==content
                for name,content in previous.items() if name!='auth'),'Another service runtime changed.')
    require(runtime.retained_mail_settings(runtime.read_protected(auth.path))==settings,'Mail runtime readback failed.')
    result.update(status='MAIL_INSTALLED_AUTH_READY',dataChanged=changed,
                  servicesRestarted=['sahha-auth.service'] if changed else [],
                  publicVerificationUrl='https://sahha-demo-fares.spaincentral.cloudapp.azure.com/verify-email')
    return result


def main(payload):
    try:
        # No imported helper or external diagnostic output may expose credentials.
        with redirect_stdout(io.StringIO()):result=apply(payload)
        print(json.dumps(result,sort_keys=True));return 0
    except MailSetupError as error:
        print('STOP: '+str(error),file=sys.stderr)
    except Exception:
        print('STOP: Auth mail setup failed; raw diagnostics suppressed. No credential values displayed.',file=sys.stderr)
    return 1


if __name__=='__main__':
    raise SystemExit(main(globals().get('PAYLOAD')))
