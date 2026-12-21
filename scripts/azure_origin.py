#!/usr/bin/env python3
"""Install only the reviewed public-origin properties on the named demo VM."""
import argparse
import hashlib
import importlib.util
import os
from pathlib import Path
import socket
import sys

DEPENDENCY_SHA256 = 'a3c7565d77e952c7aaa3d3c943fe65b734b429d30fd7956862843a9613254fad'
ORIGIN_SHA256 = '33d9732c9081af27c4c42cdea12ff93bd10646e753b5294bc9095d5ce385355b'
TARGET = Path('/etc/sahha/services/public-origin.properties')


def reviewed_runtime():
    path = Path(__file__).with_name('azure_runtime_secrets.py')
    if hashlib.sha256(path.read_bytes()).hexdigest() != DEPENDENCY_SHA256:
        raise ValueError('Reviewed runtime companion differs; no file changed.')
    name = '_sahha_origin_reviewed_runtime'
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    return module


def prepare(command, source=None, target=TARGET):
    if sys.platform != 'linux' or os.geteuid() != 0 or socket.gethostname().split('.')[0] != 'sahha-demo-vm':
        raise ValueError('Run with sudo on sahha-demo-vm only.')
    runtime = reviewed_runtime()
    for parent in (target.parent.parent, target.parent):
        runtime.require_path(parent, mode=0o700, directory=True)
    source = source or Path(__file__).with_name('public-origin.properties')
    content = source.read_bytes()
    if hashlib.sha256(content).hexdigest() != ORIGIN_SHA256:
        raise ValueError('Uploaded public-origin properties differ from the reviewed file.')
    content = content.decode('ascii')
    if os.path.lexists(target):
        if runtime.read_protected(target) != content:
            raise ValueError('Existing public-origin settings differ; file preserved.')
        action = 'retained'
    elif command == 'verify':
        raise ValueError('Public-origin settings are not installed.')
    elif command == 'check':
        print('PASS: public-origin settings ready to create; check only.')
        return
    else:
        runtime.write_new(target, content)
        action = 'created'
    if runtime.read_protected(target) != content:
        raise ValueError('Public-origin settings readback failed.')
    print(f'PASS: public-origin settings {action}; root:root 600.')
    print('HTTPS origin, issuer/audience, private JWKS and secure-cookie aliases match the reviewed file.')
    print('No application was started or restarted.')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('check', 'install', 'verify'))
    args = parser.parse_args(argv)
    try:
        prepare(args.command)
    except (OSError, ValueError, RuntimeError):
        print('STOP: origin installation refused; check named host, reviewed files and existing target metadata/content. Raw contents suppressed.', file=sys.stderr)
        return 1
    except Exception as error:
        # The companion's fixed SetupError never contains credential contents.
        if type(error).__name__ != 'SetupError':
            raise
        print('STOP: origin file metadata or installation check failed; no existing file replaced.', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
