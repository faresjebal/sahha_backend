"""Crypto, persistence and path-guard checks; no access to VM credentials."""
from contextlib import contextmanager
import base64
import hashlib
import hmac
from pathlib import Path
import shutil
import stat
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock,patch

import azure_auth_keys as keys

ROOT=Path(__file__).resolve().parents[1]/'infrastructure/.state/auth-key-tests'


@contextmanager
def workspace_temp():
    ROOT.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='fixture-',dir=ROOT) as directory:
        path=Path(directory)
        assert path.resolve().is_relative_to(ROOT.resolve())
        yield path


@unittest.skipUnless(shutil.which('openssl'),'Existing OpenSSL required for crypto checks')
class Contracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.binary=patch.object(keys,'OPENSSL',Path(shutil.which('openssl')))
        cls.binary.start()
        cls.private,cls.public=keys.generate_pair()
        cls.other_private,cls.other_public=keys.generate_pair()
        cls.content=keys.environment_file(cls.private,cls.public)

    @classmethod
    def tearDownClass(cls):
        cls.binary.stop()

    def test_pkcs8_and_public_key_pair_roundtrip(self):
        private,public=keys.parse_environment(self.content)
        self.assertTrue(hmac.compare_digest(private,self.private),'Private readback differs')
        self.assertTrue(hmac.compare_digest(public,self.public),'Public readback differs')
        bits,fingerprint=keys.inspect_pair(private,public)
        self.assertEqual(bits,3072)
        self.assertEqual(fingerprint,hashlib.sha256(public).hexdigest())

    def test_reject_mismatched_public_key(self):
        with self.assertRaisesRegex(keys.SetupError,'do not match'):
            keys.inspect_pair(self.private,self.other_public)

    def test_reject_legacy_pkcs1_private_container(self):
        legacy=keys.openssl(['rsa','-inform','DER','-traditional','-outform','DER'],self.private)
        # OpenSSL versions can reject this container before canonical comparison.
        # The contract is refusal, without replacement or a diagnostic key dump.
        with self.assertRaises(keys.SetupError):
            keys.inspect_pair(legacy,self.public)

    def test_reject_extra_env_fields_ephemeral_mode_and_bad_encoding(self):
        for content in (self.content+'UNEXPECTED=value\n',self.content.replace('=false\n','=true\n',1),
                        self.content.replace('AUTH_JWT_PRIVATE_KEY_BASE64=','OTHER_KEY=',1),
                        self.content.replace('AUTH_JWT_PUBLIC_KEY_BASE64=','AUTH_JWT_PUBLIC_KEY_BASE64=!',1),
                        self.content.replace('\n','\r\n')):
            with self.subTest(case='malformed signing environment'):
                with self.assertRaises(keys.SetupError):keys.parse_environment(content)

    def test_existing_key_initialisation_is_not_rotation(self):
        # Windows fixture lacks POSIX owner/mode semantics. Those checks are
        # exercised separately below and enforced by the real VM preflight.
        with workspace_temp() as directory:
            target=directory/'auth-signing.env'
            with patch.object(keys,'require_private'),patch.object(keys,'validate_metadata'):
                action,_=keys.ensure_keys(target)
                self.assertEqual(action,'created')
                before=hashlib.sha256(target.read_bytes()).digest()
                with patch.object(keys,'generate_pair',side_effect=AssertionError('Unexpected rotation')):
                    action,_=keys.ensure_keys(target)
                self.assertEqual(action,'retained')
                self.assertTrue(hmac.compare_digest(before,hashlib.sha256(target.read_bytes()).digest()))

    def test_existing_invalid_file_is_preserved(self):
        with workspace_temp() as directory:
            target=directory/'auth-signing.env'
            target.write_text('unexpected existing content\n',encoding='ascii')
            before=hashlib.sha256(target.read_bytes()).digest()
            with patch.object(keys,'require_private'),patch.object(keys,'validate_metadata'),\
                 patch.object(keys,'generate_pair',side_effect=AssertionError('Unexpected replacement')):
                with self.assertRaises(keys.SetupError):keys.ensure_keys(target)
            self.assertTrue(hmac.compare_digest(before,hashlib.sha256(target.read_bytes()).digest()))

    def test_atomic_commit_does_not_overwrite_existing_file(self):
        with workspace_temp() as directory:
            target=directory/'existing.env'
            target.write_bytes(b'preserve this file')
            with self.assertRaises(keys.SetupError):keys.write_new(target,'replacement')
            self.assertTrue(target.read_bytes()==b'preserve this file')
            self.assertEqual([p.name for p in directory.iterdir()],['existing.env'])

    @unittest.skipUnless(shutil.which('java'),'Existing JDK required for Java compatibility check')
    def test_java21_key_loading_and_rsa_signature(self):
        source='''import java.io.*;
import java.security.*;
import java.security.spec.*;
import java.util.Base64;
public class AuthKeyRoundTrip {
  public static void main(String[] args) throws Exception {
    var input=new BufferedReader(new InputStreamReader(System.in));
    var factory=KeyFactory.getInstance("RSA");
    var privateKey=factory.generatePrivate(new PKCS8EncodedKeySpec(Base64.getDecoder().decode(input.readLine())));
    var publicKey=factory.generatePublic(new X509EncodedKeySpec(Base64.getDecoder().decode(input.readLine())));
    var data="sahha-signing-key-fixture".getBytes(java.nio.charset.StandardCharsets.UTF_8);
    var signature=Signature.getInstance("SHA256withRSA");
    signature.initSign(privateKey); signature.update(data); var signed=signature.sign();
    signature.initVerify(publicKey); signature.update(data);
    if(!signature.verify(signed)) throw new IllegalStateException("Signature verification failed");
    System.out.println("PASS: Java RSA key decoding and signing");
  }
}'''
        with workspace_temp() as directory:
            program=directory/'AuthKeyRoundTrip.java'
            program.write_text(source,encoding='utf-8')
            data=base64.b64encode(self.private)+b'\n'+base64.b64encode(self.public)+b'\n'
            result=subprocess.run([shutil.which('java'),'--source','21',str(program)],input=data,
                                  stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=30)
        self.assertEqual(result.returncode,0,'Java key compatibility check failed; raw output suppressed')
        self.assertIn(b'PASS: Java RSA key decoding and signing',result.stdout)


class Guards(unittest.TestCase):
    def test_owner_modes_types_and_hardlinks(self):
        valid=dict(st_mode=stat.S_IFREG|0o600,st_uid=0,st_gid=0,st_nlink=1)
        keys.validate_metadata(SimpleNamespace(**valid))
        for patch_values in ({'st_uid':1000},{'st_gid':1000},{'st_mode':stat.S_IFREG|0o644},
                             {'st_mode':stat.S_IFLNK|0o600},{'st_nlink':2}):
            with self.assertRaises(keys.SetupError):keys.validate_metadata(SimpleNamespace(**{**valid,**patch_values}))
        keys.validate_metadata(SimpleNamespace(st_mode=stat.S_IFDIR|0o700,st_uid=0,st_gid=0,st_nlink=2),directory=True)
        with self.assertRaises(keys.SetupError):
            keys.validate_metadata(SimpleNamespace(st_mode=stat.S_IFDIR|0o755,st_uid=0,st_gid=0,st_nlink=2),directory=True)

    def test_non_linux_cli_stops_before_file_access(self):
        with patch.object(keys.sys,'platform','win32'),patch.object(keys,'ensure_keys') as ensure:
            with self.assertRaises(keys.SetupError):keys.run('init')
            ensure.assert_not_called()

    def test_openssl_failure_does_not_echo_raw_diagnostics(self):
        result=Mock(returncode=1,stdout=b'sentinel-secret',stderr=b'sentinel-secret')
        with patch.object(keys.subprocess,'run',return_value=result):
            with self.assertRaises(keys.SetupError) as context:keys.openssl(['version'])
        self.assertNotIn('sentinel-secret',str(context.exception))


if __name__=='__main__':
    unittest.main()
