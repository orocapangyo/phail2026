"""Exercise the production client against an actual, CPU-only policy-protocol WebSocket."""

import json
import subprocess
import sys
import time
import unittest
from contextlib import contextmanager
from pathlib import Path
from threading import Barrier, Thread
from uuid import uuid4

from positronic import keys
from positronic_model_server import protocol as p, serialization
from websockets.exceptions import ConnectionClosed
from websockets.sync.server import serve

SCRIPTS = Path(__file__).resolve().parent


@contextmanager
def policy_fixture(sessions, delay=0, error=False, timing=False):
    arrived = Barrier(sessions, timeout=15)
    observations = []

    def handle(socket):
        session_id = uuid4().hex
        socket.send(serialization.serialise({
            p.STATUS: "ready", p.META: {}, p.PROTOCOL_VERSION: 3, p.SESSION_ID: session_id,
        }))
        try:
            for packet in socket:
                message = serialization.deserialise(packet)
                if message[p.SESSION_ID] != session_id:
                    raise ValueError("Session ID changed")
                if message.get(p.END_SESSION):
                    socket.send(serialization.serialise(message))
                    return
                obs = message[p.OBSERVATION]
                shapes = tuple(obs[key].shape for key in (keys.EXTERIOR_IMAGE, keys.EXTERIOR_IMAGE_2, keys.WRIST_IMAGE))
                observations.append((session_id, obs[keys.TASK], shapes))
                arrived.wait()
                if delay:
                    time.sleep(delay)
                reply = {p.ERROR: "injected error"} if error else {p.RESULT: [{keys.GRIP: 0.01}]}
                if timing:
                    reply[p.TIMING] = {p.TIMING_QUEUED: 2.5, p.TIMING_INFER: 8.25}
                socket.send(serialization.serialise(reply))
        except ConnectionClosed:
            pass

    with serve(handle, "127.0.0.1", 0, max_size=8 << 20) as server:
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            yield f"127.0.0.1:{server.socket.getsockname()[1]}", observations
        finally:
            server.shutdown()
            thread.join()


def invoke(script, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *args], capture_output=True, text=True, timeout=80)


class SinglePolicyLoadTest(unittest.TestCase):
    def test_two_replica_legacy_cli(self):
        with policy_fixture(12) as (left, left_calls), policy_fixture(12) as (right, right_calls):
            result = invoke("check_policy_replicas.py", left, right)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((len(left_calls), len(right_calls)), (24, 24))

    def test_listed_and_unlisted_single_replica(self):
        for n in (1, 4, 12):
            with self.subTest(sessions=n), policy_fixture(n, timing=(n == 4)) as (endpoint, calls):
                prompts = ["Close the drawer"] * n if n == 1 else [f"Fixture prompt {i}" for i in range(n)]
                flag = "--listed-prompt" if n == 1 else "--unlisted-prompt"
                options = [item for prompt in prompts for item in (flag, prompt)]
                result = invoke("check_single_policy_load.py", "ws://" + endpoint, "--sessions", str(n), *options)
                self.assertEqual(result.returncode, 0, result.stderr)
                rows = [json.loads(line) for line in result.stdout.splitlines()]
                self.assertEqual(len(rows), 2 * n)
                self.assertEqual(len({s for s, _, _ in calls}), n)
                self.assertEqual(sorted(p for _, p, _ in calls), sorted(prompts * 2))
                self.assertTrue(all(shapes == ((352, 624, 3),) * 3 for _, _, shapes in calls))
                self.assertTrue(all(r["actions"] == 1 and not r["over_15s"] for r in rows))
                self.assertTrue(all(r["server_queue_ms"] == (2.5 if n == 4 else None) for r in rows))
                self.assertTrue(all(r["server_infer_ms"] == (8.25 if n == 4 else None) for r in rows))
                self.assertNotIn(endpoint, result.stdout)

    def test_wrong_manifest_flag_and_server_error(self):
        with policy_fixture(1, error=True) as (endpoint, calls):
            base = ("check_single_policy_load.py", "ws://" + endpoint, "--sessions", "1")
            self.assertEqual(invoke(*base, "--unlisted-prompt", "Close the drawer").returncode, 2)
            result = invoke(*base, "--listed-prompt", "Close the drawer")
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)["error"], "RuntimeError")
            self.assertEqual(len(calls), 1)

    def test_client_timeout(self):
        with policy_fixture(1, delay=16.5) as (endpoint, _):
            result = invoke("check_single_policy_load.py", "ws://" + endpoint, "--sessions", "1",
                            "--timeout", "15.5", "--unlisted-prompt", "Fixture timeout")
        self.assertEqual(result.returncode, 1)
        row = json.loads(result.stdout)
        self.assertEqual(row["error"], "TimeoutError")
        self.assertTrue(row["over_15s"])

    def test_late_valid_reply(self):
        with policy_fixture(1, delay=15.2) as (endpoint, _):
            result = invoke("check_single_policy_load.py", "ws://" + endpoint, "--sessions", "1", "--steps", "1",
                            "--listed-prompt", "Close the drawer")
        self.assertEqual(result.returncode, 1)
        row = json.loads(result.stdout)
        self.assertTrue(row["over_15s"])
        self.assertEqual(row["actions"], 1)


if __name__ == "__main__":
    unittest.main()
