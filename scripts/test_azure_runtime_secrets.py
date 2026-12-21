"""Synthetic-only provisioning contracts plus real Spring/Kafka format checks."""
from contextlib import contextmanager, redirect_stdout, redirect_stderr
import base64
import hashlib
import io
import json
from pathlib import Path
import shutil
import stat
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import azure_runtime_secrets as runtime

ROOT = Path(__file__).resolve().parents[1] / 'infrastructure/.state/runtime-secret-tests'
MAVEN = Path.home() / '.m2/repository'
JARS = [MAVEN / path for path in (
    'org/springframework/boot/spring-boot/4.1.0/spring-boot-4.1.0.jar',
    'org/springframework/spring-core/7.0.8/spring-core-7.0.8.jar',
    'org/springframework/spring-beans/7.0.8/spring-beans-7.0.8.jar',
    'org/springframework/spring-context/7.0.8/spring-context-7.0.8.jar',
    'org/springframework/spring-expression/7.0.8/spring-expression-7.0.8.jar',
    'commons-logging/commons-logging/1.3.6/commons-logging-1.3.6.jar',
    'org/apache/kafka/kafka-clients/4.2.1/kafka-clients-4.2.1.jar',
    'org/slf4j/slf4j-api/2.0.17/slf4j-api-2.0.17.jar')]


@contextmanager
def workspace_temp():
    ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='fixture-', dir=ROOT) as directory:
        path = Path(directory)
        assert path.resolve().is_relative_to(ROOT.resolve())
        yield path


def fingerprint_files(directory):
    return {file.relative_to(directory).as_posix(): hashlib.sha256(file.read_bytes()).hexdigest()
            for file in directory.rglob('*') if file.is_file()}


def mail_fixture():
    return {'sahha.auth.mail.enabled':'true', 'sahha.auth.mail.from-name':'Sahha',
        'sahha.auth.mail.from-email':'sender@example.com',
        'sahha.auth.mail.frontend-base-url':runtime.MAIL_ORIGIN,
        'spring.mail.host':'smtp-relay.brevo.com', 'spring.mail.port':'587',
        'spring.mail.username':'synthetic-smtp-user', 'spring.mail.password':'Synthetic-SMTP-secret',
        'spring.mail.protocol':'smtp', 'spring.mail.properties.mail.smtp.auth':'true',
        'spring.mail.properties.mail.smtp.starttls.enable':'true',
        'spring.mail.properties.mail.smtp.starttls.required':'true'}


@unittest.skipUnless(shutil.which('openssl'), 'Existing OpenSSL required')
class Contracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.binary = patch.object(runtime, 'OPENSSL', Path(shutil.which('openssl')))
        cls.binary.start()
        cls.addClassCleanup(cls.binary.stop)
        with workspace_temp() as directory:
            private, certificate = directory / 'synthetic.pem', directory / 'ca.pem'
            config = directory / 'openssl.cnf'
            config.write_text('[req]\ndistinguished_name=dn\nx509_extensions=v3_ca\n[dn]\n'
                              '[v3_ca]\nbasicConstraints=critical,CA:TRUE\nkeyUsage=critical,keyCertSign,cRLSign\n', encoding='ascii')
            result = subprocess.run([shutil.which('openssl'), 'req', '-x509', '-newkey', 'rsa:2048',
                                     '-nodes', '-subj', '/CN=sahha-runtime-fixture', '-days', '2',
                                     '-config', str(config), '-keyout', str(private), '-out', str(certificate)], capture_output=True, timeout=30)
            if result.returncode:
                raise AssertionError('Synthetic certificate setup failed; raw output suppressed')
            cls.ca = certificate.read_text(encoding='ascii')
            cls.private = runtime.openssl(['pkcs8', '-topk8', '-nocrypt', '-inform', 'PEM', '-outform', 'DER'], private.read_bytes())
            cls.public = runtime.openssl(['pkey', '-inform', 'DER', '-pubout', '-outform', 'DER'], cls.private)
        cls.signing = ('AUTH_JWT_EPHEMERAL_KEY_ENABLED=false\nAUTH_JWT_PRIVATE_KEY_BASE64='
                       + base64.b64encode(cls.private).decode() + '\nAUTH_JWT_PUBLIC_KEY_BASE64='
                       + base64.b64encode(cls.public).decode() + '\n')

    @contextmanager
    def fixture(self):
        with workspace_temp() as root:
            paths = runtime.Paths(runtime=root/'services', database=root/'database', kafka=root/'kafka',
                                  redis=root/'redis/redis.conf', storage=root/'seaweedfs/s3.json', ca=root/'tls/ca.crt')
            for directory in (paths.runtime, paths.database, paths.kafka, paths.redis.parent,
                              paths.storage.parent, paths.ca.parent):
                directory.mkdir(parents=True, exist_ok=True)
            for index, service in enumerate(runtime.SERVICES, 1):
                prefix = service.upper() + '_DB_'
                (paths.database/(service+'.env')).write_text(
                    prefix+'URL=jdbc:postgresql://127.0.0.1:5432/sahha_'+service+'\n'
                    +prefix+'USERNAME=sahha_'+service+'_app\n'+prefix+f'PASSWORD={index:064x}\n', encoding='ascii', newline='\n')
            for index, service in enumerate(runtime.KAFKA_SERVICES, 101):
                (paths.kafka/service).mkdir()
                (paths.kafka/service/'password').write_text(f'{index:064x}', encoding='ascii')
            paths.redis.write_text('# Existing server settings\nbind 127.0.0.1 -::1\nrequirepass "'+'a'*64+'"\n', encoding='ascii')
            paths.storage.write_text(json.dumps({'identities': [{'name': 'sahha-file-service',
                'actions': ['Admin:'+runtime.BUCKET], 'credentials': [{'accessKey': 'b'*32, 'secretKey': 'c'*64}]}]}), encoding='ascii')
            paths.ca.write_text(self.ca, encoding='ascii', newline='\n')
            (paths.runtime/'auth-signing.env').write_text(self.signing, encoding='ascii', newline='\n')
            # Windows fixtures cannot prove POSIX modes. Exercise predicates in Guards;
            # actual VM preflight/readback must enforce all real ownership and modes.
            with patch.object(runtime, 'preflight'), patch.object(runtime, 'require_path'), \
                 patch.object(runtime, 'validate_info'), patch.object(runtime, 'group_id', return_value=0):
                yield root, paths

    def call(self, command, paths):
        output = io.StringIO()
        with redirect_stdout(output):
            runtime.prepare(command, paths)
        return output.getvalue()

    def test_each_service_has_only_its_own_credentials(self):
        with self.fixture() as (_, paths):
            settings = runtime.compose(paths)
            self.assertEqual(set(settings), set(runtime.SERVICES))
            for index, service in enumerate(runtime.SERVICES, 1):
                values = settings[service]
                self.assertTrue(values['spring.datasource.password'] == f'{index:064x}')
                text = runtime.render(values)
                for other in range(1, len(runtime.SERVICES)+1):
                    if other != index:
                        self.assertFalse(f'{other:064x}' in text, 'Another service database credential leaked')
                self.assertEqual('spring.data.redis.password' in values, service in ('auth', 'communication'))
                self.assertEqual('sahha.file.storage.secret-key' in values, service == 'file')
                self.assertEqual('sahha.auth.jwt.private-key-base64' in values, service == 'auth')
                self.assertEqual('spring.kafka.properties.sasl.jaas.config' in values, service != 'audit')
                if service != 'audit':
                    self.assertIn('username="sahha-'+service+'-service"', values['spring.kafka.properties.sasl.jaas.config'])
                    self.assertEqual(values['spring.kafka.properties.security.protocol'], 'SASL_SSL')
                    self.assertEqual(values['spring.kafka.properties.ssl.endpoint.identification.algorithm'], 'https')
                    self.assertNotIn('spring.kafka.properties.ssl.truststore.location', values)

    def test_check_does_not_write_and_verify_requires_complete_files(self):
        with self.fixture() as (root, paths):
            before = fingerprint_files(root)
            self.assertIn('absent (check only)', self.call('check', paths))
            with self.assertRaises(runtime.SetupError): self.call('verify', paths)
            self.assertTrue(before == fingerprint_files(root), 'Read-only mode modified files')

    def test_mail_is_retained_only_in_auth_and_later_runtime_verification_passes(self):
        with self.fixture() as (root, paths):
            self.call('init', paths)
            before = fingerprint_files(root)
            settings = runtime.compose(paths)
            settings['auth'].update(mail_fixture())
            (paths.runtime/'auth-dependencies.properties').write_text(runtime.render(settings['auth']), encoding='ascii', newline='\n')
            after = fingerprint_files(root)
            for name in before:
                if name != 'services/auth-dependencies.properties':
                    self.assertEqual(before[name], after[name])
            output = self.call('verify', paths) + self.call('init', paths)
            self.assertEqual(after, fingerprint_files(root))
            self.assertNotIn('Synthetic-SMTP-secret', output)
            composed = runtime.compose(paths)
            for name, values in composed.items():
                self.assertEqual('spring.mail.password' in values, name == 'auth')

    def test_init_is_repeatable_sources_unchanged_and_output_has_no_secrets(self):
        with self.fixture() as (root, paths):
            before = fingerprint_files(root)
            first = self.call('init', paths)
            self.assertEqual(first.count('settings created.'), 9)
            after = fingerprint_files(root)
            for name, digest in before.items():
                self.assertTrue(after[name] == digest, 'A source credential file changed')
            again = self.call('init', paths)
            self.assertEqual(again.count('settings retained.'), 9)
            self.call('verify', paths)
            self.assertTrue(after == fingerprint_files(root), 'Repeated init rotated settings')
            for secret in ('a'*64, 'b'*32, 'c'*64, base64.b64encode(self.private).decode(),
                           f'{1:064x}', f'{101:064x}'):
                self.assertFalse(secret in first+again, 'Secret material reached operator output')

    def test_differing_existing_target_blocks_all_writes(self):
        with self.fixture() as (root, paths):
            (paths.runtime/'file-dependencies.properties').write_text('keep existing content\n', encoding='ascii')
            before = fingerprint_files(root)
            with self.assertRaises(runtime.SetupError): self.call('init', paths)
            self.assertTrue(before == fingerprint_files(root), 'Existing conflict allowed partial writes')

    def test_incomplete_previous_init_resumes_without_replacing_valid_files(self):
        with self.fixture() as (root, paths):
            content = runtime.render(runtime.compose(paths)['auth'])
            target = paths.runtime/'auth-dependencies.properties'
            runtime.write_new(target, content)
            before = hashlib.sha256(target.read_bytes()).digest()
            output = self.call('init', paths)
            self.assertEqual(output.count('settings created.'), 8)
            self.assertTrue(before == hashlib.sha256(target.read_bytes()).digest())

    def test_changed_source_does_not_rotate_existing_runtime(self):
        with self.fixture() as (root, paths):
            self.call('init', paths)
            paths.redis.write_text('requirepass '+'d'*64+'\n', encoding='ascii')
            before = fingerprint_files(root)
            with self.assertRaises(runtime.SetupError): self.call('init', paths)
            self.assertTrue(before == fingerprint_files(root))

    def test_invalid_or_misrouted_database_source_blocks_writes(self):
        with self.fixture() as (root, paths):
            path = paths.database/'auth.env'
            path.write_text(path.read_text().replace('sahha_auth_app', 'sahha_patient_app'), encoding='ascii')
            before = fingerprint_files(root)
            with self.assertRaises(runtime.SetupError): self.call('init', paths)
            self.assertTrue(before == fingerprint_files(root))

    def test_atomic_creation_never_overwrites_and_cleans_its_temp_file(self):
        with workspace_temp() as directory:
            target = directory/'existing.properties'
            target.write_bytes(b'preserve')
            with self.assertRaises(runtime.SetupError): runtime.write_new(target, 'replacement')
            self.assertTrue(target.read_bytes() == b'preserve')
            self.assertEqual(len(list(directory.iterdir())), 1)

    def test_redis_ambiguous_configuration_is_refused(self):
        for content in ('requirepass '+'a'*64+'\nrequirepass '+'b'*64+'\n',
                        'include /private/redis.conf\nrequirepass '+'a'*64+'\n',
                        'user default on nopass\n', 'requirepass malformed\n'):
            with self.subTest(case='unsupported Redis configuration'):
                with self.assertRaises(runtime.SetupError): runtime.redis_password(content)

    def test_global_or_multiple_storage_identities_are_refused(self):
        for identities in ([{'name': 'sahha-file-service', 'actions': ['Admin'], 'credentials': []}], []):
            with self.assertRaises(runtime.SetupError): runtime.storage_settings(json.dumps({'identities': identities}))

    def test_signing_source_must_disable_ephemeral_generation(self):
        with self.assertRaises(runtime.SetupError): runtime.signing_settings(self.signing.replace('=false\n', '=true\n', 1))

    def test_changed_public_signing_key_is_refused(self):
        changed = self.public[:-1] + bytes([self.public[-1] ^ 1])
        content = self.signing.replace(base64.b64encode(self.public).decode(), base64.b64encode(changed).decode())
        with self.assertRaises(runtime.SetupError): runtime.signing_settings(content)

    def test_small_rsa_key_is_refused(self):
        original = runtime.openssl
        def inspect(arguments, data):
            if arguments[:2] == ['rsa', '-pubin']:
                return b'Public-Key: (1024 bit)'
            return original(arguments, data)
        with patch.object(runtime, 'openssl', side_effect=inspect):
            with self.assertRaises(runtime.SetupError): runtime.signing_settings(self.signing)

    def test_utf8_redis_comments_do_not_change_password_parsing(self):
        with self.fixture() as (_, paths):
            paths.redis.write_text('# Paramètres Redis\nrequirepass '+'a'*64+'\n', encoding='utf-8')
            self.assertIn('absent (check only)', self.call('check', paths))

    def test_invalid_ca_or_private_key_material_is_refused(self):
        for content in ('not a certificate', '-----BEGIN PRIVATE KEY-----\nvalue\n-----END PRIVATE KEY-----\n'):
            with self.assertRaises(runtime.SetupError): runtime.public_ca(content)

    @unittest.skipUnless(shutil.which('java') and all(jar.is_file() for jar in JARS), 'Cached Spring/Kafka/JDK required')
    def test_real_spring41_binding_java_keys_and_kafka_tls_jaas_parsing(self):
        source='''import java.nio.charset.StandardCharsets;
import java.util.*;
import java.security.*;
import java.security.spec.*;
import org.springframework.boot.env.PropertiesPropertySourceLoader;
import org.springframework.boot.context.properties.bind.*;
import org.springframework.core.env.StandardEnvironment;
import org.springframework.core.io.ByteArrayResource;
import org.apache.kafka.clients.producer.ProducerConfig;
import org.apache.kafka.common.network.ConnectionMode;
import org.apache.kafka.common.security.JaasContext;
import org.apache.kafka.common.security.ssl.SslFactory;
public class RuntimeFormatCheck {
 public static void main(String[] args) throws Exception {
  var resource=new ByteArrayResource(System.in.readAllBytes());
  var env=new StandardEnvironment();
  env.getPropertySources().addFirst(new PropertiesPropertySourceLoader().load("fixture", resource).getFirst());
  var kafka=Binder.get(env).bind("spring.kafka.properties", Bindable.mapOf(String.class,String.class)).get();
  if(!"SASL_SSL".equals(kafka.get("security.protocol")) || !"https".equals(kafka.get("ssl.endpoint.identification.algorithm"))) throw new IllegalStateException("TLS policy");
  if(!kafka.get("ssl.truststore.certificates").contains("\\n") || kafka.get("ssl.truststore.certificates").contains("\\\\n")) throw new IllegalStateException("PEM escaping");
  var producer=new HashMap<String,Object>(kafka);
  producer.put("bootstrap.servers", "127.0.0.1:9092");
  producer.put("key.serializer", "org.apache.kafka.common.serialization.StringSerializer");
  producer.put("value.serializer", "org.apache.kafka.common.serialization.StringSerializer");
  var parsed=new ProducerConfig(producer).values();
  JaasContext.loadClientContext(parsed);
  var tls=new SslFactory(ConnectionMode.CLIENT); tls.configure(parsed); tls.close();
  if(!"false".equals(env.getProperty("sahha.auth.jwt.ephemeral-key-enabled"))) throw new IllegalStateException("Ephemeral key policy");
  if(!"UTC".equals(env.getProperty("spring.jpa.properties.hibernate.jdbc.time_zone"))) throw new IllegalStateException("Hibernate property spelling");
  var factory=KeyFactory.getInstance("RSA");
  var privateKey=factory.generatePrivate(new PKCS8EncodedKeySpec(Base64.getDecoder().decode(env.getRequiredProperty("sahha.auth.jwt.private-key-base64"))));
  var publicKey=factory.generatePublic(new X509EncodedKeySpec(Base64.getDecoder().decode(env.getRequiredProperty("sahha.auth.jwt.public-key-base64"))));
  var signature=Signature.getInstance("SHA256withRSA"); var data="fixture".getBytes(StandardCharsets.UTF_8);
  signature.initSign(privateKey); signature.update(data); var signed=signature.sign();
  signature.initVerify(publicKey); signature.update(data);
  if(!signature.verify(signed)) throw new IllegalStateException("Signing key pair");
  System.out.println("PASS: Spring 4.1 properties/binding, Java keys, Kafka TLS/JAAS parsing");
 }
}'''
        with self.fixture() as (root, paths):
            content = runtime.render(runtime.compose(paths)['auth'])
            program = root/'RuntimeFormatCheck.java'
            program.write_text(source, encoding='utf-8')
            import os
            result = subprocess.run([shutil.which('java'), '--class-path', os.pathsep.join(map(str, JARS)),
                                     '--source', '21', str(program)], input=content.encode('ascii'), capture_output=True, timeout=45)
        self.assertEqual(result.returncode, 0, 'Real Spring/Kafka format check failed; raw diagnostics suppressed')
        self.assertIn(b'PASS: Spring 4.1', result.stdout)


class MailSettings(unittest.TestCase):
    def test_complete_mail_round_trip_and_unrelated_properties_stay_out(self):
        settings=mail_fixture()
        settings['spring.mail.password']=r'Synthetic-SMTP-secret\equals=and:punctuation!'
        content=runtime.render({**settings,'spring.datasource.password':'unrelated-db-secret'})
        self.assertEqual(runtime.retained_mail_settings(content),settings)

    def test_legacy_runtime_has_no_added_mail_properties(self):
        self.assertEqual(runtime.retained_mail_settings(runtime.render({'spring.datasource.password':'old'})),{})

    def test_partial_duplicate_unexpected_and_injected_mail_is_refused(self):
        settings=mail_fixture();content=runtime.render(settings)
        for changed in [content+'spring.mail.password=second\n',content+'spring.mail.unreviewed=true\n',
                        content.replace('spring.mail.host=smtp-relay.brevo.com\n',''),
                        content.replace('spring.mail.password=Synthetic-SMTP-secret','spring.mail.password=bad\\nvalue')]:
            with self.assertRaises(runtime.SetupError):runtime.retained_mail_settings(changed)

    def test_only_reviewed_tls_host_origin_and_non_placeholder_credentials_are_allowed(self):
        for key,value in [('spring.mail.port','25'),('spring.mail.host','attacker.example'),
                          ('spring.mail.properties.mail.smtp.starttls.required','false'),
                          ('sahha.auth.mail.frontend-base-url','http://localhost:5173'),
                          ('spring.mail.password','replace-with-key'),('spring.mail.password','${OTHER_SECRET}'),
                          ('sahha.auth.mail.from-email','sender@example.invalid')]:
            settings={**mail_fixture(),key:value}
            with self.assertRaises(runtime.SetupError) as caught:runtime.validate_mail_settings(settings)
            self.assertNotIn('Synthetic-SMTP-secret',str(caught.exception))


class Guards(unittest.TestCase):
    def test_file_and_directory_metadata_policy(self):
        fields = dict(st_mode=stat.S_IFREG|0o600, st_uid=0, st_gid=0, st_nlink=1)
        runtime.validate_info(SimpleNamespace(**fields))
        runtime.validate_info(SimpleNamespace(**{**fields, 'st_mode': stat.S_IFREG|0o640, 'st_gid': 200}), group=200, mode=0o640)
        for changed in ({'st_uid': 1000}, {'st_gid': 1000}, {'st_mode': stat.S_IFREG|0o644},
                        {'st_nlink': 2}, {'st_mode': stat.S_IFLNK|0o600}):
            with self.assertRaises(runtime.SetupError): runtime.validate_info(SimpleNamespace(**{**fields, **changed}))
        runtime.validate_info(SimpleNamespace(st_mode=stat.S_IFDIR|0o700, st_uid=0, st_gid=0, st_nlink=2), mode=0o700, directory=True)

    def test_non_linux_cli_stops_before_source_reads(self):
        with patch.object(runtime.sys, 'platform', 'win32'), patch.object(runtime, 'compose') as compose, redirect_stderr(io.StringIO()):
            self.assertEqual(runtime.main(['init']), 1)
            compose.assert_not_called()

    def test_raw_parser_error_is_not_displayed(self):
        output = io.StringIO()
        with patch.object(runtime, 'prepare', side_effect=ValueError('sentinel-secret')), redirect_stderr(output):
            self.assertEqual(runtime.main(['check']), 1)
        self.assertNotIn('sentinel-secret', output.getvalue())


if __name__ == '__main__':
    unittest.main()
