#!/usr/bin/env python3
"""Create/verify persistent Auth signing keys on the named demo VM.

No service start, package install, credential rotation or secret-value output.
The output file is a root-only systemd EnvironmentFile, not a release artifact.
"""
import argparse
import base64
import binascii
import hashlib
import hmac
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys
import tempfile

VM = 'sahha-demo-vm'
DIRECTORY = Path('/etc/sahha/services')
TARGET = DIRECTORY/'auth-signing.env'
OPENSSL = Path('/usr/bin/openssl')
NAMES = ('AUTH_JWT_EPHEMERAL_KEY_ENABLED','AUTH_JWT_PRIVATE_KEY_BASE64','AUTH_JWT_PUBLIC_KEY_BASE64')


class SetupError(Exception):
    """Only fixed diagnostics may be displayed."""


def require(condition, message):
    if not condition:
        raise SetupError(message)


def clean_environment():
    allowed = ('PATH','SystemRoot','WINDIR','TEMP','TMP')
    return {**{name:os.environ[name] for name in allowed if name in os.environ},'LC_ALL':'C'}


def openssl(arguments, data=b''):
    try:
        result = subprocess.run([str(OPENSSL),*arguments],input=data,
                                stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                                env=clean_environment(),timeout=45)
    except (OSError,subprocess.SubprocessError):
        raise SetupError('OpenSSL operation unavailable; raw diagnostics suppressed.') from None
    require(result.returncode==0,'OpenSSL operation failed; raw diagnostics suppressed.')
    return result.stdout


def inspect_pair(private_der, public_der):
    # Force the exact PKCS#8 container consumed by Java PKCS8EncodedKeySpec.
    canonical = openssl(['pkcs8','-topk8','-nocrypt','-inform','DER','-outform','DER'],private_der)
    require(hmac.compare_digest(canonical,private_der),'Private key is not canonical unencrypted PKCS#8.')
    openssl(['rsa','-inform','DER','-check','-noout'],private_der)
    expected = openssl(['pkey','-inform','DER','-pubout','-outform','DER'],private_der)
    require(hmac.compare_digest(expected,public_der),'Public/private signing keys do not match.')
    details = openssl(['rsa','-pubin','-inform','DER','-text','-noout'],public_der)
    bits = re.search(rb'Public-Key:\s*\((\d+) bit\)',details)
    require(bits is not None and int(bits.group(1))>=2048,'Expected an RSA signing key of at least 2048 bits.')
    return int(bits.group(1)),hashlib.sha256(public_der).hexdigest()


def generate_pair():
    pem = openssl(['genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:3072'])
    private = openssl(['pkcs8','-topk8','-nocrypt','-inform','PEM','-outform','DER'],pem)
    public = openssl(['pkey','-inform','DER','-pubout','-outform','DER'],private)
    inspect_pair(private,public)
    return private,public


def environment_file(private,public):
    return (NAMES[0]+'=false\n'+NAMES[1]+'='+base64.b64encode(private).decode('ascii')+'\n'
            +NAMES[2]+'='+base64.b64encode(public).decode('ascii')+'\n')


def parse_environment(content):
    lines=content.splitlines()
    require(len(lines)==3,'Unexpected signing-key environment structure; existing file preserved.')
    values=[]
    for line,name in zip(lines,NAMES):
        key,separator,value=line.partition('=')
        require(separator=='=' and key==name,'Unexpected signing-key environment names/order.')
        values.append(value)
    require(values[0]=='false','Ephemeral signing keys must be disabled.')
    try:
        private=base64.b64decode(values[1],validate=True)
        public=base64.b64decode(values[2],validate=True)
    except (binascii.Error,ValueError):
        raise SetupError('Invalid base64 signing-key encoding; existing file preserved.') from None
    require(content==environment_file(private,public),'Signing-key environment must use canonical encoding.')
    require(1000<=len(private)<=20000 and 200<=len(public)<=10000,'Unexpected signing-key data size.')
    inspect_pair(private,public)
    return private,public


def validate_metadata(info,directory=False):
    kind=stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode)
    require(kind and info.st_uid==0 and info.st_gid==0 and
            stat.S_IMODE(info.st_mode)==(0o700 if directory else 0o600) and
            (directory or info.st_nlink==1),'Unsafe key path ownership, mode, type or link; nothing replaced.')


def require_private(path,directory=False):
    try:
        validate_metadata(path.lstat(),directory)
    except OSError:
        raise SetupError('Required protected key path unavailable; no directories changed.') from None


def private_read(path):
    flags=os.O_RDONLY|getattr(os,'O_NOFOLLOW',0)
    try:
        fd=os.open(path,flags)
        with os.fdopen(fd,'r',encoding='ascii',newline='') as stream:
            validate_metadata(os.fstat(stream.fileno()))
            content=stream.read(40000)
            require(not stream.read(1),'Signing-key file is too large; existing file preserved.')
    except (OSError,UnicodeError):
        raise SetupError('Cannot read protected signing-key file; raw diagnostics suppressed.') from None
    return content


def write_new(path,content):
    # Complete a private file first; hard-link commit is atomic and never replaces
    # an existing file, including a symlink. Only this call's temp file is removed.
    fd,temporary=tempfile.mkstemp(prefix='.auth-signing-',dir=path.parent)
    temporary=Path(temporary)
    try:
        with os.fdopen(fd,'wb') as stream:
            if hasattr(os,'fchmod'):
                os.fchmod(stream.fileno(),0o600)
            else:
                os.chmod(temporary,0o600)  # Portable fixture support; CLI rejects Windows.
            stream.write(content.encode('ascii'))
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(temporary,path,follow_symlinks=False)
        except FileExistsError:
            raise SetupError('Signing-key file already exists; preserved. Use verify.') from None
    finally:
        temporary.unlink(missing_ok=True)
    if hasattr(os,'O_DIRECTORY'):
        fd=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def ensure_keys(target=TARGET):
    if os.path.lexists(target):
        require_private(target)
        private,public=parse_environment(private_read(target))
        return 'retained',inspect_pair(private,public)
    private,public=generate_pair()
    write_new(target,environment_file(private,public))
    require_private(target)
    stored_private,stored_public=parse_environment(private_read(target))
    require(hmac.compare_digest(private,stored_private) and hmac.compare_digest(public,stored_public),
            'Persisted signing-key readback differs; stop without replacing the file.')
    return 'created',inspect_pair(stored_private,stored_public)


def preflight():
    require(sys.platform=='linux','Run with sudo on the Ubuntu VM only.')
    require(os.geteuid()==0,'Run with sudo on the Ubuntu VM only.')
    require(socket.gethostname().split('.')[0]==VM,'This helper targets sahha-demo-vm only.')
    require(OPENSSL.is_file(),'The existing OpenSSL binary is unavailable; nothing installed.')
    require_private(DIRECTORY.parent,directory=True)
    require_private(DIRECTORY,directory=True)


def run(command):
    preflight()
    if command=='init':
        action,(bits,fingerprint)=ensure_keys()
    elif os.path.lexists(TARGET):
        require_private(TARGET)
        private,public=parse_environment(private_read(TARGET))
        bits,fingerprint=inspect_pair(private,public)
        action='verified'
    else:
        require(command=='check','No saved signing keys. Use init after reviewing check.')
        print('PASS: named VM, root-only config directories and existing OpenSSL; signing-key file absent.')
        return
    print(f'PASS: persistent RSA signing keys {action}; {bits} bits; ephemeral keys disabled.')
    print('Private settings: /etc/sahha/services/auth-signing.env (root:root 600).')
    print('Public-key SHA-256:',fingerprint)
    print('No application service was started. Do not print or upload the private settings file.')


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=('check','init','verify'))
    args=parser.parse_args(argv)
    try:
        run(args.command)
        return 0
    except (SetupError,OSError,ValueError) as error:
        message=str(error) if isinstance(error,SetupError) else 'Key operation failed; raw diagnostics suppressed.'
        print('STOP: '+message,file=sys.stderr)
        return 1


if __name__=='__main__':
    raise SystemExit(main())
