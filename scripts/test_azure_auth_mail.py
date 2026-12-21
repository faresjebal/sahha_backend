"""Offline fake-credential checks for mail migration, redaction and recovery."""
import base64
from contextlib import redirect_stderr, redirect_stdout
import hashlib
import io
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import azure_auth_mail as mail
from test_azure_runtime_secrets import mail_fixture

ROOT=Path(__file__).resolve().parent


def payload(command='check'):
    sources={}
    for name in mail.LEGACY:
        data=(ROOT/name).read_bytes()
        sources[name]={'base64':base64.b64encode(data).decode(),'sha256':hashlib.sha256(data).hexdigest()}
    return {'command':command,'settings':mail_fixture(),'sources':sources}


class Contracts(unittest.TestCase):
    def test_companions_compile_and_have_the_matching_runtime_pin(self):
        sources=mail.sources(payload())
        runtime=mail.load_runtime(sources['azure_runtime_secrets.py'])
        self.assertEqual(runtime.validate_mail_settings(mail_fixture()),mail_fixture())

    def test_tampered_or_extra_companion_is_refused(self):
        p=payload();p['sources']['azure_runtime_secrets.py']['base64']=base64.b64encode(b'raise Exception()').decode()
        with self.assertRaises(mail.MailSetupError):mail.sources(p)
        p=payload();p['sources']['unexpected.py']=p['sources']['azure_origin.py']
        with self.assertRaises(mail.MailSetupError):mail.sources(p)

    def test_encrypted_smtp_login_uses_tls_context_and_sends_no_email(self):
        with patch.object(mail.smtplib,'SMTP') as smtp:
            client=smtp.return_value.__enter__.return_value
            mail.smtp_preflight(mail_fixture())
            self.assertEqual(client.ehlo.call_count,2)
            self.assertIsInstance(client.starttls.call_args.kwargs['context'],mail.ssl.SSLContext)
            client.login.assert_called_once_with('synthetic-smtp-user','Synthetic-SMTP-secret')
            client.sendmail.assert_not_called();client.send_message.assert_not_called()

    def test_smtp_failure_has_no_raw_credential_or_server_diagnostic(self):
        with patch.object(mail.smtplib,'SMTP',side_effect=OSError('Synthetic-SMTP-secret')):
            with self.assertRaises(mail.MailSetupError) as caught:mail.smtp_preflight(mail_fixture())
            self.assertNotIn('Synthetic-SMTP-secret',str(caught.exception))

    def test_wrong_host_does_not_connect_to_smtp(self):
        with patch.object(mail.sys,'platform','win32'),patch.object(mail,'smtp_preflight') as smtp:
            with self.assertRaises(mail.MailSetupError):mail.apply(payload())
            smtp.assert_not_called()

    def transaction_fixture(self):
        originals=[mail.Snapshot(Path('/fake/source.py'),b'old-source',0,0,0o644),
                   mail.Snapshot(Path('/fake/auth-dependencies.properties'),b'old-db-and-key',0,0,0o600)]
        return originals,{o.path:o.data for o in originals}

    def test_restart_failure_restores_both_files_and_checks_recovery(self):
        originals,state=self.transaction_fixture()
        def replace(old,data):
            self.assertEqual(state[old.path],old.data);state[old.path]=data
        def snapshot(path,owners,mode):return mail.Snapshot(path,state[path],0,0,mode)
        with patch.object(mail,'replace',side_effect=replace),patch.object(mail,'snapshot',side_effect=snapshot):
            restart=unittest.mock.Mock(side_effect=[RuntimeError('Synthetic-SMTP-secret'),None])
            readiness=unittest.mock.Mock()
            with self.assertRaises(mail.MailSetupError) as caught:
                mail.install_transaction([(originals[0],b'new-source'),(originals[1],b'new-db-key-and-mail')],restart,readiness)
            self.assertIn('restored',str(caught.exception));self.assertNotIn('Synthetic-SMTP-secret',str(caught.exception))
            self.assertEqual(state,{o.path:o.data for o in originals})
            self.assertEqual(restart.call_count,2);readiness.assert_called_once()

    def test_partial_write_failure_after_replace_is_also_recovered(self):
        originals,state=self.transaction_fixture();calls=0
        def replace(old,data):
            nonlocal calls
            state[old.path]=data;calls+=1
            if calls==2:raise OSError('readback interrupted')
        def snapshot(path,owners,mode):return mail.Snapshot(path,state[path],0,0,mode)
        with patch.object(mail,'replace',side_effect=replace),patch.object(mail,'snapshot',side_effect=snapshot):
            with self.assertRaises(mail.MailSetupError):
                mail.install_transaction([(originals[0],b'new'),(originals[1],b'new')],lambda:None,lambda:None)
        self.assertEqual(state,{o.path:o.data for o in originals})

    def test_unchanged_install_does_not_restart_auth(self):
        originals,_=self.transaction_fixture();restart=unittest.mock.Mock()
        self.assertFalse(mail.install_transaction([(o,o.data) for o in originals],restart))
        restart.assert_not_called()

    def test_failed_recovery_is_not_reported_as_success(self):
        originals,state=self.transaction_fixture()
        def replace(old,data):state[old.path]=data
        def snapshot(path,owners,mode):return mail.Snapshot(path,state[path],0,0,mode)
        with patch.object(mail,'replace',side_effect=replace),patch.object(mail,'snapshot',side_effect=snapshot):
            with self.assertRaises(mail.MailSetupError) as caught:
                mail.install_transaction([(originals[0],b'new')],unittest.mock.Mock(side_effect=RuntimeError()),lambda:None)
        self.assertIn('Do not repeat',str(caught.exception))

    def test_main_suppresses_arbitrary_failures(self):
        out,err=io.StringIO(),io.StringIO()
        with patch.object(mail,'apply',side_effect=ValueError('Synthetic-SMTP-secret')),redirect_stdout(out),redirect_stderr(err):
            self.assertEqual(mail.main(payload()),1)
        self.assertNotIn('Synthetic-SMTP-secret',out.getvalue()+err.getvalue())


if __name__=='__main__':unittest.main()
