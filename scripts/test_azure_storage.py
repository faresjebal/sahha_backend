"""Portable contracts; no VM, real storage, credentials or processes are used."""

import contextlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import azure_storage as probe


PAIR = ("a" * 32, "b" * 64)


class StorageProbeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sahha-storage-contract-")
        self.addCleanup(self.temp.cleanup)
        self.config = Path(self.temp.name) / "s3.json"
        self.state = Path(self.temp.name) / "probe.json"
        self.config.write_text(json.dumps({"identities": [{"name": "sahha-file-service",
            "credentials": [{"accessKey": PAIR[0], "secretKey": PAIR[1]}],
            "actions": ["Admin:" + probe.BUCKET]}]}), encoding="utf-8")
        self.patches = [patch.object(probe, "CONFIG", self.config), patch.object(probe, "STATE", self.state)]
        for item in self.patches:
            item.start()
            self.addCleanup(item.stop)
        self.objects = {}
        self.calls = []

    def fake_request(self, pair, method, path, body=None, **options):
        self.assertEqual(pair, PAIR)
        self.calls.append((method, path, body, options))
        if options or path.startswith("/sahha-storage-denied-"):
            return 403, "denied"
        if path == "/" + probe.BUCKET:
            return (404 if method == "HEAD" else 200), ""
        if method == "PUT":
            self.objects[path] = body.encode("utf-8")
            return 200, ""
        if method == "DELETE":
            self.objects.pop(path, None)
            return 204, ""
        return (200, self.objects[path]) if path in self.objects else (404, "missing")

    def prepare(self, request=None):
        with patch.object(probe, "request", side_effect=request or self.fake_request), contextlib.redirect_stdout(io.StringIO()):
            probe.prepare(PAIR)

    def test_success_roundtrip_denials_retention_and_owned_cleanup(self):
        self.prepare()
        self.assertEqual(len(self.objects), 1)
        state = probe.load_state()
        self.assertTrue(state["key"].startswith("bootstrap/sahha-storage-probe-"))
        other = "/" + probe.BUCKET + "/existing-user-object.txt"
        self.objects[other] = "preserve"
        with patch.object(probe, "request", side_effect=self.fake_request), contextlib.redirect_stdout(io.StringIO()):
            probe.verify(PAIR)
            probe.cleanup(PAIR)
        self.assertEqual(self.objects, {other: "preserve"})
        self.assertFalse(self.state.exists())
        self.assertTrue(any(c[3].get("anonymous") for c in self.calls))
        self.assertTrue(any(c[3].get("wrong_key") for c in self.calls))
        self.assertFalse(any(c[0] == "DELETE" and c[1] == "/" + probe.BUCKET for c in self.calls))

    def test_repeat_prepare_preserves_state_and_objects(self):
        self.prepare()
        before = self.state.read_bytes()
        with patch.object(probe, "request") as request, self.assertRaises(probe.Stop):
            probe.prepare(PAIR)
        request.assert_not_called()
        self.assertEqual(self.state.read_bytes(), before)

    def test_byte_mismatch_is_not_a_pass(self):
        self.prepare()
        self.objects[next(iter(self.objects))] = b"wrong bytes"
        with patch.object(probe, "request", side_effect=self.fake_request), self.assertRaises(probe.Stop):
            probe.verify(PAIR)

    def test_crlf_translation_cannot_mask_changed_object_bytes(self):
        self.prepare()
        path = next(iter(self.objects))
        self.objects[path] = self.objects[path].replace(b"\n", b"\r\n")
        with patch.object(probe, "request", side_effect=self.fake_request), self.assertRaises(probe.Stop):
            probe.verify(PAIR)

    def test_each_missing_denial_stops_and_keeps_retained_probe(self):
        for target in ("anonymous", "wrong_key", "foreign"):
            with self.subTest(target=target):
                if self.state.exists():
                    self.state.unlink()
                self.objects.clear()
                def weakened(pair, method, path, body=None, **options):
                    if options.get(target) or (target == "foreign" and path.startswith("/sahha-storage-denied-")):
                        return 200, "unexpected access"
                    return self.fake_request(pair, method, path, body, **options)
                with self.assertRaises(probe.Stop):
                    self.prepare(weakened)
                self.assertTrue(self.state.exists())

    def test_invalid_state_cannot_delete_an_unrelated_object(self):
        self.state.write_text(json.dumps({"version": 1, "key": "clinical/real-file.pdf", "payload": "x"}), encoding="utf-8")
        with patch.object(probe, "request") as request, self.assertRaises(probe.Stop):
            probe.cleanup(PAIR)
        request.assert_not_called()
        self.assertTrue(self.state.exists())

    def test_cleanup_keeps_manifest_when_absence_is_not_verified(self):
        self.prepare()
        with patch.object(probe, "request", side_effect=[(204, ""), (200, "still here")]), self.assertRaises(probe.Stop):
            probe.cleanup(PAIR)
        self.assertTrue(self.state.exists())

    def test_global_admin_configuration_is_refused(self):
        data = json.loads(self.config.read_text(encoding="utf-8"))
        data["identities"][0]["actions"] = ["Admin"]
        self.config.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(probe.Stop):
            probe.credentials()

    def test_signing_secrets_use_stdin_not_process_arguments_or_environment(self):
        complete = subprocess.CompletedProcess([], 0, b"original\r\nbytes\n\n200", b"")
        with patch.object(probe.subprocess, "run", return_value=complete) as run:
            self.assertEqual(probe.request(PAIR, "GET", "/bucket/key"), (200, b"original\r\nbytes\n"))
        args, = run.call_args.args
        options = run.call_args.kwargs
        self.assertIn("--aws-sigv4", args)
        self.assertEqual(args[1], "--disable")
        self.assertIn("--noproxy", args)
        self.assertNotIn("--location", args)
        self.assertNotIn("env", options)
        for value in PAIR:
            self.assertNotIn(value, " ".join(args))
            self.assertIn(value.encode("ascii"), options["input"])

    def test_wrong_key_is_distinct_and_anonymous_does_not_receive_secrets(self):
        complete = subprocess.CompletedProcess([], 0, b"denied\n403", b"")
        with patch.object(probe.subprocess, "run", return_value=complete) as run:
            probe.request(PAIR, "GET", "/bucket/key", wrong_key=True)
            self.assertNotIn(PAIR[1].encode("ascii"), run.call_args.kwargs["input"])
            probe.request(PAIR, "GET", "/bucket/key", anonymous=True)
            self.assertEqual(run.call_args.kwargs["input"], b"")
            self.assertNotIn("--aws-sigv4", run.call_args.args[0])

    def test_network_failure_and_http_zero_are_not_denial_passes(self):
        for result in (subprocess.CompletedProcess([], 7, b"\n000", b"private diagnostics"),
                       subprocess.CompletedProcess([], 0, b"\n000", b"")):
            with patch.object(probe.subprocess, "run", return_value=result), self.assertRaises(probe.Stop):
                probe.request(PAIR, "GET", "/bucket/key")

    def test_main_suppresses_raw_exceptions_that_might_contain_secrets(self):
        errors = io.StringIO()
        with patch.object(probe.os, "geteuid", return_value=0, create=True), patch.object(probe.sys, "argv", ["probe", "prepare"]), patch.object(probe, "credentials", side_effect=ValueError(PAIR[1])), contextlib.redirect_stderr(errors):
            self.assertEqual(probe.main(), 1)
        self.assertNotIn(PAIR[1], errors.getvalue())
        self.assertIn("STOP:", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
