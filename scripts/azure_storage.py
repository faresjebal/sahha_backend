#!/usr/bin/env python3
"""Fixed-target native Sahha demo storage probe; no install/reset/credential rotation.

Ubuntu: sudo python3 azure_storage.py prepare|verify|cleanup
Curl signs requests; credentials are supplied through stdin, never arguments.
Only the uniquely marked synthetic object is retained/deleted by this helper.
"""

import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys


ENDPOINT = "http://127.0.0.1:8333"
BUCKET = "sahha-medical-files"
CONFIG = Path("/etc/seaweedfs/s3.json")
STATE = Path("/etc/seaweedfs/storage-probe.json")


class Stop(Exception):
    """A safe operator-facing error containing no credential values."""


def credentials():
    identities = json.loads(CONFIG.read_text(encoding="utf-8"))["identities"]
    if len(identities) != 1:
        raise Stop("Expected exactly one storage identity; existing configuration preserved.")
    identity = identities[0]
    if (identity.get("name") != "sahha-file-service"
            or identity.get("actions") != ["Admin:" + BUCKET]
            or len(identity.get("credentials", [])) != 1):
        raise Stop("Unexpected storage identity/scope; existing configuration preserved.")
    pair = identity["credentials"][0]
    access, secret = pair.get("accessKey", ""), pair.get("secretKey", "")
    if not re.fullmatch(r"[a-f0-9]{32}", access) or not re.fullmatch(r"[a-f0-9]{64}", secret):
        raise Stop("Unexpected credential format; no credentials changed.")
    return access, secret


def request(pair, method, path, body=None, *, anonymous=False, wrong_key=False):
    if not path.startswith("/") or "?" in path or ".." in path:
        raise Stop("Unexpected probe path.")
    args = ["curl", "--disable", "--noproxy", "*", "--connect-timeout", "3", "--max-time", "15",
            "--max-filesize", "65536",
            "--silent", "--show-error", "--write-out", "\n%{http_code}"]
    args += ["--head"] if method == "HEAD" else ["--request", method]
    auth = ""
    if not anonymous:
        access, secret = pair
        if wrong_key:
            secret = ("0" if secret[0] != "0" else "1") + secret[1:]
        auth = 'user = "' + access + ":" + secret + '"\n'
        args += ["--aws-sigv4", "aws:amz:us-east-1:s3", "--config", "-"]
    if body is not None:
        args += ["--header", "Content-Type: text/plain", "--data-binary", body]
    args += ["--url", ENDPOINT + path]
    result = subprocess.run(args, input=auth.encode("ascii"), capture_output=True, timeout=20)
    if result.returncode:
        raise Stop("curl failed; inspect availability, version and storage connectivity.")
    content, marker, status = result.stdout.rpartition(b"\n")
    if not marker or not re.fullmatch(rb"[1-5][0-9]{2}", status):
        raise Stop("curl returned no valid HTTP status.")
    return int(status), content


def expect(status, allowed, label):
    if status not in allowed:
        raise Stop(label + " returned HTTP " + str(status) + ".")


def load_state():
    fd = os.open(STATE, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    with os.fdopen(fd, "r", encoding="utf-8") as stream:
        state = json.load(stream)
    key = state.get("key", "")
    match = re.fullmatch(r"bootstrap/sahha-storage-probe-([a-f0-9]{32})[.]txt", key)
    if (set(state) != {"version", "key", "payload"} or state.get("version") != 1
            or not match or state.get("payload") != "Sahha synthetic storage probe " + match[1] + ".\n"):
        raise Stop("Unexpected retained probe state; no object was deleted.")
    return state


def prepare(pair):
    if os.path.lexists(STATE):
        raise Stop("A retained probe already exists; use verify or cleanup, not prepare.")
    status, _ = request(pair, "HEAD", "/" + BUCKET)
    if status == 404:
        expect(request(pair, "PUT", "/" + BUCKET)[0], {200}, "Bucket creation")
    else:
        expect(status, {200}, "Bucket access")
    token = secrets.token_hex(16)
    state = {"version": 1, "key": "bootstrap/sahha-storage-probe-" + token + ".txt",
             "payload": "Sahha synthetic storage probe " + token + ".\n"}
    fd = os.open(STATE, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        json.dump(state, stream)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    path = "/" + BUCKET + "/" + state["key"]
    expect(request(pair, "PUT", path, state["payload"])[0], {200}, "Signed upload")
    verify(pair)
    print("PASS signed upload/download")
    expect(request(pair, "GET", path, anonymous=True)[0], {403}, "Anonymous object read")
    print("PASS anonymous object denial")
    expect(request(pair, "GET", path, wrong_key=True)[0], {403}, "Wrong-key object read")
    print("PASS wrong-key denial")
    expect(request(pair, "HEAD", "/sahha-storage-denied-" + token)[0], {403}, "Foreign-bucket access")
    print("PASS foreign-bucket denial")
    print("PASS synthetic object retained for restart verification")


def verify(pair):
    state = load_state()
    status, content = request(pair, "GET", "/" + BUCKET + "/" + state["key"])
    expect(status, {200}, "Retained object read")
    if content != state["payload"].encode("utf-8"):
        raise Stop("Retained object bytes do not match.")


def cleanup(pair):
    state = load_state()
    path = "/" + BUCKET + "/" + state["key"]
    expect(request(pair, "DELETE", path)[0], {204}, "Synthetic object deletion")
    expect(request(pair, "GET", path)[0], {404}, "Deleted object check")
    STATE.unlink()
    print("PASS only the marked synthetic object and its probe state removed")


def main():
    try:
        if getattr(os, "geteuid", lambda: -1)() != 0:
            raise Stop("Run this fixed-target probe with sudo on the Ubuntu VM.")
        if len(sys.argv) != 2 or sys.argv[1] not in {"prepare", "verify", "cleanup"}:
            raise Stop("Use prepare, verify or cleanup.")
        pair = credentials()
        if sys.argv[1] == "prepare":
            prepare(pair)
        elif sys.argv[1] == "verify":
            verify(pair)
            print("PASS retained object matches the original synthetic bytes")
        else:
            cleanup(pair)
    except Stop as failure:
        print("STOP: " + str(failure), file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired):
        print("STOP: Storage probe failed; raw diagnostics suppressed to protect credentials.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
