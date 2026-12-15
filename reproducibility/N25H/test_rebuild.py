"""Offline checks of the released build inputs and failure handling."""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import rebuild as build


class Reproduction(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.temp = Path(t.name)
        self.hub = build.Hub(self.temp, offline=True)

    def test_policy_sources_and_dockerfile(self):
        files = []
        for stage in build.LOCK["stages"]:
            for row in stage["files"]:
                if row.get("file", "").endswith(".py"):
                    data = (
                        build.ROOT / "src" / stage["name"] / row["file"]
                    ).read_bytes()
                    build.check(data, row["sha256"])
                    files.append(data)
        self.assertEqual(len(files), 6)
        build.check((build.ROOT / "Dockerfile").read_bytes(), build.LOCK["dockerfile"])

    def test_tampered_source(self):
        stage = build.LOCK["stages"][-1]
        with patch.object(build, "ROOT", self.temp):
            sub = self.temp / "src" / stage["name"]
            sub.mkdir(parents=True)
            for row in stage["files"]:
                if row.get("file", "").endswith(".py"):
                    (sub / row["file"]).write_bytes(b"modified")
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                build.read_sources(stage, b"bad")

    def test_offline_cache(self):
        raw = b"offline proof"
        key = build.digest(raw)
        with patch.object(
            self.hub.opener, "open", side_effect=AssertionError("Unexpected network")
        ):
            with self.assertRaises(FileNotFoundError):
                self.hub.get("blobs", key)
            path = self.temp / key[7:]
            path.write_bytes(raw)
            self.assertEqual(self.hub.get("blobs", key, len(raw)), raw)
            with self.assertRaisesRegex(ValueError, "size mismatch"):
                self.hub.get("blobs", key, len(raw) - 1)
            path.write_bytes(raw[::-1])
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                self.hub.get("blobs", key)

    def test_reject_bad_digest(self):
        with self.assertRaisesRegex(ValueError, "invalid digest"):
            self.hub.get("blobs", "sha256:broken")

    def test_substituted_weights(self):
        for stage in build.LOCK["stages"]:
            (self.temp / build.WEIGHTS[stage["name"]]).write_bytes(b"unexpected")
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                build.parameters(stage, self.hub, self.temp)

    def test_no_overwrite(self):
        with patch.object(build.subprocess, "run") as run:
            run.return_value.returncode = 0
            with self.assertRaises(FileExistsError):
                build.docker_build(self.temp, "local/example:existing")
            self.assertEqual(run.call_count, 1)

    def test_dockerfile_changed(self):
        data = (build.ROOT / "Dockerfile").read_bytes()
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            build.check(data + b"\n", build.LOCK["dockerfile"])

    def test_evidence(self):
        data = json.loads((build.ROOT / "evidence/local-score.json").read_bytes())
        self.assertEqual(
            data["client_sha"],
            hashlib.sha256((build.ROOT / "score_local.py").read_bytes()).hexdigest(),
        )
        self.assertEqual([r["idx"] for r in data["results"]], [41, 3, 24])
        for r in data["results"]:
            self.assertEqual(r["score"], r["progress"])
            self.assertEqual(r["score"], 1.0)
            self.assertTrue(r["old_first_response_same"])
            self.assertLess(r["peak_seconds"], 15)


if __name__ == "__main__":
    unittest.main()
