"""CPU dispatch verification. Run inside the candidate image with no GPU attached."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path
import sys
from threading import RLock
import unittest
from unittest.mock import Mock, patch

if not Path("/opt/molmobot/resident_server.py").is_file():
    raise unittest.SkipTest("Run the packaged dispatch tests inside the resident policy image")

import numpy as np

sys.path.insert(0, "/opt/molmobot")
from hybrid import Hybrid
from resident_server import ResidentHybrid
from yellow_server import ACTION, DESCRIPTOR


def encoded(actions):
    buffer = BytesIO()
    np.save(buffer, actions)
    buffer.seek(0)
    return buffer


class DispatchTest(unittest.TestCase):
    def setUp(self):
        # Keep the shipping call chain. Substitute the heavyweight workers' outputs.
        self.model = object.__new__(ResidentHybrid)
        self.model.lock = RLock()
        self.model.session_routes = {}
        self.model.sessions = {}
        self.model._logged = set()
        self.model.pi_enabled = True
        self.model.residency = Mock()
        self.model.fallback = Mock(return_value="act2")
        self.model.bound = self.model.pad = Mock()
        self.model.bound.transform_frame.side_effect = lambda frame: frame
        self.frames = [np.full((2, 2, 3), i, dtype=np.uint8) for i in (4, 5, 6)]

    def call(self, text, session="session"):
        obs = {"task": text, DESCRIPTOR: "", "images": self.frames, "state": np.arange(8, dtype=np.float32)}
        return self.model(obs, session_id=session)

    def test_team_best_hybrid_identity_and_near_misses(self):
        self.assertEqual(sha256(Path("/opt/molmobot/hybrid.py").read_bytes()).hexdigest(),
                         "49c2d97ca022be0db6c38501ac628d1cac88e32ca5523fce9c7023e6e0dea926")
        self.assertTrue(issubclass(ResidentHybrid, Hybrid))
        for task in ("put the banana then the cube in the bowl", "Stack the yellow block on the red block",
                     "Put the bowl in the grey bin", "Put the mustard in the left bin"):
            with self.subTest(task=task):
                self.assertEqual(self.call(task), "act2")
                self.model.residency.select.assert_called_with("molmoact2")
                obs = self.model.fallback.call_args.args[0]
                self.assertEqual(obs["task"], task)
                self.assertNotIn(DESCRIPTOR, obs)
                self.assertIs(obs["images"], self.frames)

    def test_best_molmobot_dispatch_and_state(self):
        task = "Pick up the kettle."
        expected = np.ones((8, 8), dtype=np.float32)
        with patch("hybrid.urllib.request.urlopen", side_effect=lambda *a, **kw: encoded(expected)) as request:
            for step in (0, 1):
                output = self.call(task)
                self.model.residency.select.assert_called_with("molmobot")
                self.assertEqual(request.call_args.args, ("http://127.0.0.1:8210",))
                with np.load(BytesIO(request.call_args.kwargs["data"])) as payload:
                    self.assertEqual(str(payload["task"]), task)
                    self.assertEqual(int(payload["step"]), step)
                    self.assertEqual(int(payload["count"]), 2 if step == 0 else 4)
                np.testing.assert_array_equal([r[ACTION] for r in output], expected)

    def test_three_pi_routes_forward_full_action_chunk(self):
        expected = np.arange(80, dtype=np.float32).reshape(10, 8) / 100
        with patch("yellow_server.urlopen", side_effect=lambda *a, **kw: encoded(expected)) as request:
            for text in ("Put the recyclable cartons in the grey bin", "Put all the cubes and blocks in the bin",
                         "Put the cube or the banana in the bowl"):
                with self.subTest(text=text):
                    actions = np.array([r[ACTION] for r in self.call(text)])
                    self.model.residency.select.assert_called_with("pi05")
                    self.assertEqual(request.call_args.args, ("http://127.0.0.1:8211",))
                    with np.load(BytesIO(request.call_args.kwargs["data"])) as payload:
                        self.assertEqual(str(payload["task"]), text)
                        np.testing.assert_array_equal(payload["exterior"], self.frames[0])
                        np.testing.assert_array_equal(payload["wrist"], self.frames[-1])
                    np.testing.assert_array_equal(actions[:, :7], expected[:, :7])
                    np.testing.assert_array_equal(actions[:, 7], expected[:, 7] > 0.5)


if __name__ == "__main__":
    unittest.main()
