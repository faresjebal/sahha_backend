#!/usr/bin/env python3
"""Provision existing Sahha demo Kafka: no install, restart, format or rotation.

Ubuntu operator commands: sudo python3 azure_kafka.py plan|apply|verify
Apply includes verification. Service files remain root-only until runtime setup.
"""

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import secrets
import socket
import stat
import subprocess
import sys
import time

CLUSTER = "8GgFebaBSvCO9YkQUXSiNg"
BIN = Path("/opt/kafka_2.13-4.3.1/bin")
STATE = Path("/etc/sahha/kafka-services")
ADMIN = Path("/etc/sahha/kafka-admin")
CA = "/etc/kafka/tls/ca.crt"
BROKER = "127.0.0.1:9092"
TOPICS = {
    "auth": "sahha.auth.security-events.v1",
    "organisation": "sahha.organisation.events.v1",
    "patient": "sahha.patient.events.v1",
    "scheduling": "sahha.scheduling.appointments.v1",
    "clinical": "sahha.clinical.consultations.v1",
    "messages": "sahha.communication.messages.v1",
    "referrals": "sahha.communication.referrals.v1",
    "file": "sahha.file.medical-files.v1",
}
PRODUCERS = {name: (topic,) for name, topic in TOPICS.items()
             if name not in ("messages", "referrals")}
PRODUCERS["communication"] = (TOPICS["messages"], TOPICS["referrals"])
CONSUMERS = {
    "scheduling": ((TOPICS["clinical"], "sahha-scheduling-clinical-v1"),),
    "notification": (
        (TOPICS["scheduling"], "sahha-notification-appointments-v1"),
        (TOPICS["messages"], "sahha-notification-communication-v1"),
        (TOPICS["referrals"], "sahha-notification-referrals-v1"),
    ),
}
SERVICES = tuple(sorted(set(PRODUCERS) | set(CONSUMERS)))


class SetupError(Exception):
    """Only fixed diagnostics and public resource names may reach the terminal."""


def require(condition, message):
    if not condition:
        raise SetupError(message)


def principal(service):
    require(service in SERVICES, "Unknown service.")
    return "User:sahha-" + service + "-service"


@dataclass(frozen=True, order=True)
class Acl:
    kind: str
    name: str
    principal: str
    operation: str
    pattern: str = "LITERAL"
    host: str = "127.0.0.1"
    permission: str = "ALLOW"


def expected_acls():
    result = set()
    for service in SERVICES:
        who = principal(service)
        for topic in PRODUCERS.get(service, ()):
            result.update(Acl("TOPIC", topic, who, op) for op in ("WRITE", "DESCRIBE"))
        if service in PRODUCERS:
            result.add(Acl("CLUSTER", "kafka-cluster", who, "IDEMPOTENT_WRITE"))
        for topic, group in CONSUMERS.get(service, ()):
            result.update(Acl("TOPIC", topic, who, op) for op in ("READ", "DESCRIBE"))
            result.add(Acl("GROUP", group, who, "READ"))
    return result


def parse_acls(text):
    resource = None
    result = set()
    for line in text.splitlines():
        if not line.strip():
            continue
        if line.startswith("Current ACLs for resource "):
            match = re.search(r"ResourcePattern\(resourceType=(\w+), name=([^,]+), patternType=(\w+)\)", line)
            require(match is not None, "Unrecognised ACL resource output; stop before changes.")
            resource = match.groups()
        else:
            match = re.fullmatch(r"\s*\(principal=([^,]+), host=([^,]+), operation=(\w+), permissionType=(\w+)\)\s*", line)
            require(resource is not None and match is not None, "Unrecognised ACL entry output.")
            who, host, operation, permission = match.groups()
            kind, name, pattern = resource
            result.add(Acl(kind, name, who, operation, pattern, host, permission))
    return result


def check_acls(actual, complete=False):
    expected = expected_acls()
    managed = {principal(service) for service in SERVICES}
    require(not any(a.principal == "User:*" for a in actual),
            "Wildcard-principal ACL found; review it before provisioning.")
    owned = {a for a in actual if a.principal in managed}
    require(owned <= expected, "Unexpected application ACLs found; nothing will be removed automatically.")
    if complete:
        require(owned == expected, "Application ACLs are incomplete.")


def parse_users(text):
    result = {}
    for line in text.splitlines():
        if not line.strip() or line.startswith("Quota configs for "):
            continue
        match = re.fullmatch(r"SCRAM credential configs for user-principal '([^']+)' are (.+)", line)
        require(match is not None, "Unrecognised SCRAM inventory output.")
        result[match[1]] = match[2]
    return result


def client_properties(service, state=STATE):
    directory = (state / service).as_posix()
    username = principal(service).removeprefix("User:")
    return ("security.protocol=SASL_SSL\nsasl.mechanism=SCRAM-SHA-512\n"
            "config.providers=directory\n"
            "config.providers.directory.class=org.apache.kafka.common.config.provider.DirectoryConfigProvider\n"
            "config.providers.directory.param.allowed.paths=" + directory + "\n"
            "sasl.jaas.config=org.apache.kafka.common.security.scram.ScramLoginModule required "
            'username="' + username + '" password="${directory:' + directory + ':password}";\n'
            "ssl.truststore.type=PEM\nssl.truststore.location=" + CA + "\n"
            "ssl.endpoint.identification.algorithm=https\n"
            "request.timeout.ms=10000\ndefault.api.timeout.ms=20000\n")


def private(path, directory=False):
    info = path.lstat()
    require((stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode))
            and info.st_uid == 0 and stat.S_IMODE(info.st_mode) == (0o700 if directory else 0o600)
            and (directory or info.st_nlink == 1), "Unsafe private-file ownership, mode or links.")


def private_write(path, content):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(content)
        stream.flush()
        os.fsync(stream.fileno())


def saved_password(service, state=STATE):
    directory = state / service
    if not directory.exists():
        require(not directory.is_symlink(), "Linked credential directory refused.")
        return None
    private(directory, True)
    password = directory / "password"
    if not password.exists():
        require(not password.is_symlink(), "Linked credential file refused.")
        return None
    private(password)
    value = password.read_text(encoding="utf-8")
    require(re.fullmatch(r"[0-9a-f]{64}", value) is not None, "Invalid saved credential format.")
    client = directory / "client.properties"
    if client.exists() or client.is_symlink():
        private(client)
        require(client.read_text(encoding="utf-8") == client_properties(service, state),
                "Saved client settings differ; stop without replacing them.")
    return value


def prepare_credentials(state=STATE):
    if not state.exists():
        state.mkdir(mode=0o700)
    private(state, True)
    marker = state / "manifest.json"
    manifest = {"kind": "sahha-kafka-services-v1", "cluster_id": CLUSTER}
    if marker.exists() or marker.is_symlink():
        private(marker)
        require(json.loads(marker.read_text()) == manifest, "Credential manifest targets another setup.")
    else:
        private_write(marker, json.dumps(manifest) + "\n")
    passwords = {}
    for service in SERVICES:
        directory = state / service
        if not directory.exists():
            directory.mkdir(mode=0o700)
        private(directory, True)
        value = saved_password(service, state)
        if value is None:
            value = secrets.token_hex(32)
            private_write(directory / "password", value)
        client = directory / "client.properties"
        if not client.exists():
            private_write(client, client_properties(service, state))
        passwords[service] = value
    require(len(set(passwords.values())) == len(SERVICES), "Service passwords must be independent.")
    return passwords


class Kafka:
    def __init__(self, runner=subprocess.run):
        self.runner = runner

    def call(self, tool, args, *, client=None, input_text=None, check=True, timeout=45):
        client = ADMIN / "client.properties" if client is None else client
        config_flag = "--command-config"
        arguments = [str(BIN / ("kafka-" + tool + ".sh")), "--bootstrap-server", BROKER,
                     config_flag, str(client), *args]
        environment = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LANG": "C.UTF-8",
                       "LOG_DIR": str(ADMIN), "KAFKA_HEAP_OPTS": "-Xms64m -Xmx256m"}
        try:
            result = self.runner(arguments, input=input_text, text=True, encoding="utf-8",
                                 capture_output=True, cwd=ADMIN, env=environment,
                                 timeout=timeout, check=False)
        except (OSError, subprocess.TimeoutExpired):
            raise SetupError("Kafka CLI unavailable or timed out; this is not a successful denial check.") from None
        # Never print arbitrary Java output (which can include JAAS/passwords).
        if check:
            require(result.returncode == 0, "Kafka " + tool + " failed; saved credentials are retained.")
        return result

    def acls(self):
        return parse_acls(self.call("acls", ["--list"]).stdout)

    def topics(self):
        return set(self.call("topics", ["--list"]).stdout.splitlines())

    def users(self):
        return parse_users(self.call("configs", ["--describe", "--entity-type", "users"]).stdout)

    def acl(self, acl, remove=False):
        option = {"TOPIC": "--topic", "GROUP": "--group", "CLUSTER": "--cluster"}[acl.kind]
        args = ["--remove" if remove else "--add", "--allow-principal", acl.principal,
                "--allow-host", acl.host, "--operation", acl.operation.title().replace("_", ""),
                "--resource-pattern-type", "literal", option]
        if acl.kind != "CLUSTER":
            args.append(acl.name)
        if remove:
            args.append("--force")
        self.call("acls", args)

    def create_topic(self, topic):
        self.call("topics", ["--create", "--topic", topic, "--partitions", "1", "--replication-factor", "1"])

    def register(self, service, password):
        require(re.fullmatch(r"[0-9a-f]{64}", password) is not None, "Invalid SCRAM secret format.")
        self.call("configs", ["--alter", "--entity-type", "users", "--entity-name",
                              principal(service)[5:], "--add-config-file", "/dev/stdin"],
                  input_text="SCRAM-SHA-512=iterations=8192,password=" + password + "\n")


def check_topics(kafka, topics):
    for topic in sorted(topics):
        text = kafka.call("topics", ["--describe", "--topic", "^" + re.escape(topic) + "$"]).stdout
        header = next((line for line in text.splitlines() if "PartitionCount:" in line), "")
        require(re.search(r"PartitionCount:\s*1\b", header) is not None
                and re.search(r"ReplicationFactor:\s*1\b", header) is not None,
                "Existing business topic topology differs; no resizing/deletion attempted: " + topic)


def preflight(kafka):
    require(sys.platform == "linux" and os.geteuid() == 0 and socket.gethostname() == "sahha-demo-vm",
            "Run as root on sahha-demo-vm only.")
    private(Path("/etc/sahha"), True)
    private(ADMIN, True)
    private(ADMIN / "client.properties")
    for tool in ("topics", "configs", "acls", "get-offsets", "metadata-quorum", "console-producer", "console-consumer", "consumer-groups"):
        info = (BIN / ("kafka-" + tool + ".sh")).lstat()
        require(stat.S_ISREG(info.st_mode) and info.st_uid == 0 and not info.st_mode & 0o022,
                "Kafka tools must be root-owned and not writable by other users.")
    settings = {}
    for line in Path("/etc/kafka/server.properties").read_text().splitlines():
        if line.strip() and not line.lstrip().startswith(("#", "!")):
            require("=" in line, "Malformed active broker property.")
            key, value = line.strip().split("=", 1)
            require(key not in settings, "Duplicate active broker property.")
            settings[key] = value
    required = {"listeners": "BROKER://127.0.0.1:9092,CONTROLLER://127.0.0.1:9093",
                "listener.security.protocol.map": "BROKER:SASL_SSL,CONTROLLER:SSL",
                "authorizer.class.name": "org.apache.kafka.metadata.authorizer.StandardAuthorizer",
                "allow.everyone.if.no.acl.found": "false", "auto.create.topics.enable": "false"}
    require(all(settings.get(key) == value for key, value in required.items()),
            "Expected loopback SASL_SSL/default-deny broker configuration is not active.")
    require(set(settings.get("super.users", "").split(";")) == {
        "User:CN=sahha-kafka-node", "User:sahha-kafka-broker", "User:sahha-kafka-admin"},
        "Unexpected technical superusers; no application superuser is permitted.")
    quorum = kafka.call("metadata-quorum", ["describe", "--status"]).stdout
    require(re.search(r"^ClusterId:\s+" + re.escape(CLUSTER) + r"\s*$", quorum, re.M) is not None,
            "Kafka cluster identity differs; stop.")
    if STATE.exists() or STATE.is_symlink():
        private(STATE, True)
        marker = STATE / "manifest.json"
        if marker.exists() or marker.is_symlink():
            private(marker)
            require(json.loads(marker.read_text()) == {"kind": "sahha-kafka-services-v1", "cluster_id": CLUSTER},
                    "Credential manifest differs.")
    users, topics, acls = kafka.users(), kafka.topics(), kafka.acls()
    check_acls(acls)
    for service in SERVICES:
        password = saved_password(service)
        existing = users.get(principal(service)[5:])
        require(existing is None or password is not None,
                "Existing application identity has no managed local secret: " + service)
        require(existing is None or existing == "SCRAM-SHA-512=iterations=8192",
                "Existing service SCRAM settings differ: " + service)
    check_topics(kafka, set(TOPICS.values()) & topics)
    return users, topics, acls


def require_denial(result, exception, label):
    # ConsoleConsumer can log a denial and exit 0; its status alone is insufficient.
    text = result.stdout + result.stderr
    require(exception in text and "SaslAuthenticationException" not in text,
            "Expected authorization rejection was not established: " + label)


def producer(kafka, client, topic, message, idempotent=True):
    return kafka.call("console-producer", ["--topic", topic,
                      "--command-property", "acks=all", "--command-property", "enable.idempotence=" + str(idempotent).lower(),
                      "--command-property", "max.block.ms=10000",
                      "--command-property", "delivery.timeout.ms=15000",
                      "--command-property", "request.timeout.ms=10000"],
                      client=client, input_text=message + "\n", check=False)


def consumer(kafka, client, topic, group):
    return kafka.call("console-consumer", ["--topic", topic, "--group", group,
                      "--from-beginning", "--max-messages", "1", "--timeout-ms", "15000",
                      "--command-property", "enable.auto.commit=false"], client=client, check=False)


def verify(kafka):
    check_acls(kafka.acls(), complete=True)
    require(set(TOPICS.values()) <= kafka.topics(), "Business topics are missing.")
    check_topics(kafka, set(TOPICS.values()))
    users = kafka.users()
    for service in SERVICES:
        require(saved_password(service) is not None, "Managed service credential missing.")
        require(users.get(principal(service)[5:]) == "SCRAM-SHA-512=iterations=8192", "Service SCRAM registration differs.")
        client = STATE / service / "client.properties"
        private(client)
        topic = (PRODUCERS.get(service) or tuple(t for t, _ in CONSUMERS[service]))[0]
        result = kafka.call("get-offsets", ["--topic", "^" + re.escape(topic) + "$"], client=client)
        require(re.search(r"^" + re.escape(topic) + r":0:\d+$", result.stdout, re.M) is not None,
                "Service login/topic metadata check failed: " + service)
        denied = kafka.call("metadata-quorum", ["describe", "--status"], client=client, check=False)
        require_denial(denied, "ClusterAuthorizationException", service + " cluster administration")
        print("PASS: " + service + " login and cluster-administration denial.", flush=True)

    # Only synthetic, random, freshly created resources receive test messages.
    suffix = secrets.token_hex(12)
    topic, group = "sahha.synthetic.verify." + suffix, "sahha-synthetic-verify-" + suffix
    require(topic not in kafka.topics(), "Synthetic verification topic collision.")
    grants = {
        Acl("TOPIC", topic, principal("auth"), "WRITE"),
        Acl("TOPIC", topic, principal("auth"), "DESCRIBE"),
        Acl("TOPIC", topic, principal("notification"), "READ"),
        Acl("TOPIC", topic, principal("notification"), "DESCRIBE"),
        Acl("GROUP", group, principal("notification"), "READ"),
    }
    created = False
    cleanup_errors = []
    try:
        kafka.create_topic(topic)
        created = True
        for service in SERVICES:
            denied = producer(kafka, STATE / service / "client.properties", topic, "synthetic-denied-write", idempotent=False)
            require_denial(denied, "TopicAuthorizationException", service + " foreign-topic write")
        for acl in sorted(grants):
            kafka.acl(acl)
        payload = "sahha-synthetic-roundtrip-" + suffix
        sent = producer(kafka, STATE / "auth" / "client.properties", topic, payload)
        require(sent.returncode == 0 and not re.search(r"Exception|ERROR", sent.stderr), "Synthetic service publish failed.")
        received = consumer(kafka, STATE / "notification" / "client.properties", topic, group)
        require(received.returncode == 0 and received.stdout.splitlines() == [payload], "Synthetic service consume failed.")
        denied = consumer(kafka, STATE / "notification" / "client.properties", topic, group + "-unauthorized")
        require_denial(denied, "GroupAuthorizationException", "notification foreign group")
        print("PASS: 8 foreign-topic write denials, service publish/consume, foreign-group denial.", flush=True)
    finally:
        if created:
            # All of these ACLs were absent before this run and target only its random resources.
            for acl in sorted(grants):
                try:
                    kafka.acl(acl, remove=True)
                except SetupError:
                    cleanup_errors.append("ACL")
            try:
                kafka.call("topics", ["--delete", "--topic", "^" + re.escape(topic) + "$"])
            except SetupError:
                cleanup_errors.append("topic")
            try:
                groups = kafka.call("consumer-groups", ["--list"]).stdout.splitlines()
                if group in groups:
                    kafka.call("consumer-groups", ["--delete", "--group", group])
                deadline = time.monotonic() + 30
                while topic in kafka.topics():
                    require(time.monotonic() < deadline, "Synthetic topic deletion did not finish.")
                    time.sleep(1)
            except SetupError:
                cleanup_errors.append("resource absence check")
            if cleanup_errors:
                print("Synthetic cleanup needs review: " + topic + " / " + group, file=sys.stderr)
                raise SetupError("Synthetic cleanup failed; business resources were not deleted.")
    check_acls(kafka.acls(), complete=True)
    print("PASS: Kafka application provisioning and checks complete. Runtime app integration remains pending.", flush=True)


def run(mode):
    kafka = Kafka()
    print("Checking the existing Kafka cluster and permissions...", flush=True)
    users, topics, acls = preflight(kafka)
    missing_topics = set(TOPICS.values()) - topics
    missing_users = {s for s in SERVICES if principal(s)[5:] not in users}
    missing_acls = expected_acls() - acls
    print("Plan: " + str(len(missing_topics)) + " new topics, " + str(len(missing_users))
          + " new service identities, " + str(len(missing_acls)) + " missing ACL entries.", flush=True)
    if mode == "plan":
        print("No topics, credentials, ACLs or broker settings changed.")
        return
    if mode == "apply":
        passwords = prepare_credentials()
        for topic in sorted(missing_topics):
            kafka.create_topic(topic)
            print("Created topic: " + topic, flush=True)
        for service in sorted(missing_users):
            kafka.register(service, passwords[service])
            print("Registered service: " + service, flush=True)
        for index, acl in enumerate(sorted(missing_acls), start=1):
            kafka.acl(acl)
            if index % 5 == 0 or index == len(missing_acls):
                print("Installed ACL entries: " + str(index) + "/" + str(len(missing_acls)), flush=True)
        print("Scoped application ACLs installed; checking live behavior.", flush=True)
    verify(kafka)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("plan", "apply", "verify"))
    args = parser.parse_args()
    try:
        require(sys.platform == "linux", "Run this helper on the Ubuntu VM, not on Windows.")
        import fcntl
        os.umask(0o077)
        # Lock an existing root-only directory: plan needs no new lock/state files.
        lock = os.open(ADMIN, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            run(args.mode)
        finally:
            os.close(lock)
    except (SetupError, OSError, ValueError, KeyError):
        # Never expose arbitrary exception text or Java output containing credentials.
        error = sys.exc_info()[1]
        print("STOP: " + (str(error) if isinstance(error, SetupError) else
                        "Private state, prerequisite or concurrent-run check failed."), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
