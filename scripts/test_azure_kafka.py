"""Portable safety/workflow tests; live Kafka 4.3.1 verification runs on the VM."""

import contextlib
import io
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

import azure_kafka as setup


def result(stdout="", stderr="", code=0):
    return subprocess.CompletedProcess([], code, stdout, stderr)


class FakeKafka:
    """Model the API effects, including console consumer's zero-exit denial."""
    def __init__(self):
        self.topic_set = set(setup.TOPICS.values())
        self.acl_set = setup.expected_acls()
        self.user_map = {setup.principal(s)[5:]: "SCRAM-SHA-512=iterations=8192" for s in setup.SERVICES}
        self.calls = []
        self.payload = ""
        self.fail_consume = False

    def acls(self):
        return set(self.acl_set)

    def topics(self):
        return set(self.topic_set)

    def users(self):
        return dict(self.user_map)

    def create_topic(self, topic):
        if topic in self.topic_set:
            raise AssertionError("Unexpected recreation")
        self.topic_set.add(topic)
        self.calls.append(("created", topic))

    def register(self, service, password):
        assert password == "a" * 64
        self.user_map[setup.principal(service)[5:]] = "SCRAM-SHA-512=iterations=8192"
        self.calls.append(("registered", service))

    def acl(self, acl, remove=False):
        self.calls.append(("remove-acl" if remove else "add-acl", acl))
        if remove:
            self.acl_set.discard(acl)
        else:
            self.acl_set.add(acl)

    def call(self, tool, args, **kwargs):
        self.calls.append((tool, args, kwargs))
        if tool == "topics" and "--describe" in args:
            return result("Topic: x PartitionCount: 1 ReplicationFactor: 1")
        if tool == "topics" and "--delete" in args:
            regex = args[args.index("--topic") + 1]
            matches = {topic for topic in self.topic_set if re.fullmatch(regex, topic)}
            assert len(matches) == 1
            assert next(iter(matches)).startswith("sahha.synthetic.verify.")
            self.topic_set -= matches
            return result()
        if tool == "consumer-groups":
            return result()
        if tool == "get-offsets":
            service = kwargs["client"].parent.name
            topic = (setup.PRODUCERS.get(service) or tuple(t for t, _ in setup.CONSUMERS[service]))[0]
            return result(topic + ":0:0\n")
        if tool == "metadata-quorum":
            return result(stderr="org.apache.kafka.common.errors.ClusterAuthorizationException", code=1)
        if tool == "console-producer":
            if "enable.idempotence=false" in args:
                return result(stderr="TopicAuthorizationException", code=0)
            self.payload = kwargs["input_text"]
            return result()
        if tool == "console-consumer":
            if args[args.index("--group") + 1].endswith("-unauthorized"):
                return result(stderr="GroupAuthorizationException", code=0)
            warning = "deprecated CLI option notice\n" if "--consumer-property" in args else ""
            return result(warning + ("wrong-payload\n" if self.fail_consume else self.payload))
        raise AssertionError("Unexpected tool " + tool)


class Contracts(unittest.TestCase):
    def test_topics_and_groups_match_application_properties(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(len(setup.TOPICS), 8)
        self.assertEqual(len(setup.SERVICES), 8)
        self.assertNotIn("audit", setup.SERVICES)
        for service in setup.SERVICES:
            properties = (root / (service + "-service") / "src/main/resources/application.properties").read_text()
            for topic in setup.PRODUCERS.get(service, ()):
                self.assertIn(topic, properties)
            for topic, group in setup.CONSUMERS.get(service, ()):
                self.assertIn(topic, properties)
                self.assertIn(group, properties)

    def test_exact_scoped_permissions_no_create_or_admin_or_wildcards(self):
        acls = setup.expected_acls()
        self.assertEqual(len(acls), 35)
        self.assertTrue(all(a.host == "127.0.0.1" and a.pattern == "LITERAL" for a in acls))
        self.assertFalse(any("*" in a.name or a.operation in ("ALL", "CREATE", "ALTER", "DELETE") for a in acls))
        self.assertTrue(all(a.operation == "IDEMPOTENT_WRITE" for a in acls if a.kind == "CLUSTER"))
        self.assertFalse(any(a.kind == "CLUSTER" and a.principal == setup.principal("notification") for a in acls))
        for service in setup.SERVICES:
            owned = {a.name for a in acls if a.principal == setup.principal(service) and a.operation == "WRITE"}
            self.assertEqual(owned, set(setup.PRODUCERS.get(service, ())))

    def test_acl_inventory_parses_real_cli_format_and_fails_closed(self):
        text = ("Current ACLs for resource `ResourcePattern(resourceType=TOPIC, name="
                + setup.TOPICS["auth"] + ", patternType=LITERAL)`:\n"
                "\t(principal=User:sahha-auth-service, host=127.0.0.1, operation=WRITE, permissionType=ALLOW)\n")
        self.assertEqual(setup.parse_acls(text), {setup.Acl("TOPIC", setup.TOPICS["auth"], setup.principal("auth"), "WRITE")})
        for bad in (text.replace("resourceType=", "type="), text.replace("host=", "address=")):
            with self.assertRaises(setup.SetupError):
                setup.parse_acls(bad)

    def test_broad_extra_denied_and_incomplete_acls_rejected_without_deletion(self):
        expected = setup.expected_acls()
        setup.check_acls(expected, True)
        for unexpected in (setup.Acl("TOPIC", "*", setup.principal("auth"), "READ"),
                           setup.Acl("TOPIC", "other", "User:*", "READ"),
                           setup.Acl("TOPIC", setup.TOPICS["auth"], setup.principal("auth"), "WRITE", host="*")):
            with self.assertRaises(setup.SetupError):
                setup.check_acls(expected | {unexpected})
        with self.assertRaises(setup.SetupError):
            setup.check_acls(set(), True)
        setup.check_acls(expected | {setup.Acl("TOPIC", "unrelated", "User:other", "READ")}, True)

    def test_scram_inventory_uses_kafka_43_format_and_rejects_lookup_failure(self):
        text = "SCRAM credential configs for user-principal 'sahha-auth-service' are SCRAM-SHA-512=iterations=8192\n"
        self.assertEqual(setup.parse_users(text), {"sahha-auth-service": "SCRAM-SHA-512=iterations=8192"})
        with self.assertRaises(setup.SetupError):
            setup.parse_users("Error retrieving SCRAM credential configs for user-principal 'x': failure")
        with self.assertRaises(setup.SetupError):
            setup.parse_users("Unexpected new inventory format")
        with self.assertRaises(setup.SetupError):
            setup.parse_acls("Unexpected new ACL format")

    def test_client_has_individual_provider_ca_hostname_check_no_node_or_admin_secret(self):
        for service in setup.SERVICES:
            text = setup.client_properties(service)
            self.assertIn("security.protocol=SASL_SSL", text)
            self.assertIn("ssl.endpoint.identification.algorithm=https", text)
            self.assertIn("${directory:/etc/sahha/kafka-services/" + service + ":password}", text)
            self.assertNotIn("keystore", text)
            self.assertNotIn("kafka-admin", text)
            self.assertNotIn("super.users", text)

    def test_preparation_preserves_passwords_on_rerun_and_refuses_client_tamper(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(setup, "private"):
            state = Path(directory) / "services"
            first = setup.prepare_credentials(state)
            second = setup.prepare_credentials(state)
            self.assertEqual(first, second)
            self.assertEqual(len(set(first.values())), 8)
            self.assertTrue(all(re.fullmatch("[0-9a-f]{64}", p) for p in first.values()))
            (state / "auth" / "client.properties").write_text("security.protocol=PLAINTEXT\n")
            with self.assertRaises(setup.SetupError):
                setup.prepare_credentials(state)
            self.assertEqual((state / "auth" / "password").read_text(), first["auth"])

    def test_private_files_reject_permissions_owners_and_links(self):
        target = Mock()
        valid = dict(st_mode=stat.S_IFREG | 0o600, st_uid=0, st_nlink=1)
        target.lstat.return_value = Mock(**valid)
        setup.private(target)
        for bad in ({"st_uid": 1000}, {"st_mode": stat.S_IFREG | 0o640},
                    {"st_nlink": 2}, {"st_mode": stat.S_IFLNK | 0o600}):
            target.lstat.return_value = Mock(**{**valid, **bad})
            with self.assertRaises(setup.SetupError):
                setup.private(target)

    def test_exclusive_write_never_overwrites(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "secret"
            setup.private_write(path, "saved")
            with self.assertRaises(FileExistsError):
                setup.private_write(path, "replacement")
            self.assertEqual(path.read_text(), "saved")

    def test_registration_secret_only_stdin_environment_clean_and_failures_do_not_leak(self):
        password = "a" * 64
        runner = Mock(return_value=result())
        with patch.dict(os.environ, {"KAFKA_OPTS": "unsafe", "JAVA_TOOL_OPTIONS": "unsafe", "PASSWORD": password}):
            setup.Kafka(runner).register("auth", password)
        args, options = runner.call_args
        self.assertNotIn(password, repr(args))
        self.assertNotIn(password, repr(options["env"]))
        self.assertEqual(options["input"], "SCRAM-SHA-512=iterations=8192,password=" + password + "\n")
        self.assertNotIn("JAVA_TOOL_OPTIONS", options["env"])
        self.assertEqual(args[0][-2:], ["--add-config-file", "/dev/stdin"])
        runner.return_value = result(stderr=password, code=1)
        with self.assertRaises(setup.SetupError) as failure:
            setup.Kafka(runner).register("auth", password)
        self.assertNotIn(password, str(failure.exception))

    def test_console_cli_does_not_mix_deprecation_notices_with_message_payload(self):
        payload = "sahha-synthetic-message"
        deprecated = {"--producer.config", "--consumer.config", "--producer-property", "--consumer-property"}
        def emulate_cli(args, **options):
            notice = "deprecated CLI option notice\n" if deprecated.intersection(args) else ""
            return result(notice + payload + "\n")
        runner = Mock(side_effect=emulate_cli)
        kafka = setup.Kafka(runner)
        received = setup.consumer(kafka, Path("/private/client.properties"), "synthetic-topic", "synthetic-group")
        self.assertEqual(received.stdout.splitlines(), [payload])
        self.assertIn("--command-config", runner.call_args.args[0])
        self.assertIn("--command-property", runner.call_args.args[0])
        setup.producer(kafka, Path("/private/client.properties"), "synthetic-topic", payload)
        self.assertFalse(deprecated.intersection(runner.call_args.args[0]))
        self.assertIn("--command-config", runner.call_args.args[0])
        self.assertIn("--command-property", runner.call_args.args[0])

    def test_network_timeout_and_wrong_password_are_not_authorization_passes(self):
        for reply in (result(), result(stderr="TimeoutException", code=1),
                      result(stderr="SaslAuthenticationException: invalid credentials", code=1)):
            with self.assertRaises(setup.SetupError):
                setup.require_denial(reply, "TopicAuthorizationException", "test")
        setup.require_denial(result(stderr="TopicAuthorizationException", code=0), "TopicAuthorizationException", "test")
        runner = Mock(side_effect=subprocess.TimeoutExpired("java", 45, stderr="secret"))
        with self.assertRaises(setup.SetupError) as failure:
            setup.Kafka(runner).call("topics", ["--list"])
        self.assertNotIn("secret", str(failure.exception))

    def test_plan_never_creates_secrets_or_mutates_resources(self):
        fake = FakeKafka()
        with patch.object(setup, "Kafka", return_value=fake), \
                patch.object(setup, "preflight", return_value=({}, set(), set())), \
                patch.object(setup, "prepare_credentials") as prepare, \
                contextlib.redirect_stdout(io.StringIO()):
            setup.run("plan")
        prepare.assert_not_called()
        self.assertEqual(fake.calls, [])

    def test_apply_only_adds_missing_resources_and_does_not_reregister_on_rerun(self):
        fake = FakeKafka()
        fake.topic_set = set()
        fake.user_map = {}
        fake.acl_set = set()
        def inventory(_):
            return fake.users(), fake.topics(), fake.acls()
        with patch.object(setup, "Kafka", return_value=fake), patch.object(setup, "preflight", side_effect=inventory), \
                patch.object(setup, "prepare_credentials", return_value={s: "a" * 64 for s in setup.SERVICES}), \
                patch.object(setup, "verify") as verify, contextlib.redirect_stdout(io.StringIO()):
            setup.run("apply")
            before = list(fake.calls)
            setup.run("apply")
        self.assertEqual(fake.calls, before)
        self.assertEqual(len([c for c in before if c[0] == "registered"]), 8)
        self.assertEqual(len([c for c in before if c[0] == "created"]), 8)
        self.assertEqual(verify.call_count, 2)

    def test_verification_roundtrip_denials_and_cleanup_do_not_touch_business_data(self):
        fake = FakeKafka()
        original = set(fake.acl_set)
        with patch.object(setup, "private"), patch.object(setup, "saved_password", return_value="a" * 64), \
                contextlib.redirect_stdout(io.StringIO()):
            setup.verify(fake)
        self.assertEqual(fake.topic_set, set(setup.TOPICS.values()))
        self.assertEqual(fake.acl_set, original)
        sends = [c for c in fake.calls if c[0] == "console-producer"]
        self.assertEqual(len(sends), 9)
        self.assertTrue(all("sahha.synthetic.verify." in c[1][c[1].index("--topic") + 1] for c in sends))

    def test_failed_roundtrip_still_removes_only_its_synthetic_resources(self):
        fake = FakeKafka()
        fake.fail_consume = True
        with patch.object(setup, "private"), patch.object(setup, "saved_password", return_value="a" * 64), \
                contextlib.redirect_stdout(io.StringIO()), self.assertRaises(setup.SetupError):
            setup.verify(fake)
        self.assertEqual(fake.topic_set, set(setup.TOPICS.values()))
        self.assertEqual(fake.acl_set, setup.expected_acls())

    def test_cleanup_failure_is_not_reported_as_complete(self):
        fake = FakeKafka()
        original = fake.acl
        def broken_cleanup(acl, remove=False):
            if remove:
                raise setup.SetupError("Test cleanup failure.")
            original(acl, remove)
        fake.acl = broken_cleanup
        output = io.StringIO()
        with patch.object(setup, "private"), patch.object(setup, "saved_password", return_value="a" * 64), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()), \
                self.assertRaises(setup.SetupError):
            setup.verify(fake)
        self.assertNotIn("application provisioning and checks complete", output.getvalue())

    def test_wrong_topic_topology_rejected_without_resizing(self):
        kafka = Mock()
        kafka.call.return_value = result("Topic: x PartitionCount: 3 ReplicationFactor: 1")
        with self.assertRaises(setup.SetupError):
            setup.check_topics(kafka, {setup.TOPICS["auth"]})
        self.assertEqual(kafka.call.call_count, 1)

    def test_non_linux_cannot_run_vm_preflight(self):
        with patch.object(setup.sys, "platform", "win32"), self.assertRaises(setup.SetupError):
            setup.preflight(Mock())


if __name__ == "__main__":
    unittest.main()
