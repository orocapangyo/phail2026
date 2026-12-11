"""Exercise the installed hybrid with a CPU stub for the worker transport."""
import ast
import io
from pathlib import Path
import re
import unittest
from unittest.mock import Mock, patch
import urllib.request

import numpy as np


class PolicyTest(unittest.TestCase):
    def setUp(self):
        path = Path("/opt/molmobot/hybrid.py")
        module = ast.parse(path.read_text(), filename=str(path))
        module.body = [node for node in module.body if isinstance(node, (ast.ClassDef, ast.FunctionDef))]
        namespace = dict(Model=object, ACTION="action", re=re, np=np, io=io, urllib=urllib,
                         MolmoAct2Model=Mock(), warmup=Mock(), warm_observation=Mock(), torch=Mock())
        exec(compile(module, str(path), "exec"), namespace)
        self.model = namespace["Hybrid"]()
        self.sent = []
        self.actions = None
        request = patch.object(urllib.request, "urlopen", side_effect=self.worker)
        request.start()
        self.addCleanup(request.stop)

    def worker(self, url, *, data, timeout):
        self.assertEqual((url, timeout), ("http://127.0.0.1:8210", 14))
        with np.load(io.BytesIO(data)) as packet:
            self.sent.append({k: packet[k].copy() for k in packet.files})
        response = io.BytesIO()
        np.save(response, self.actions)
        response.seek(0)
        return response

    def call(self, grip, joint=0, cmd=(1,) * 8, session="a"):
        frame = np.full((4, 3, 3), len(self.sent), dtype=np.uint8)
        state = np.array([joint] + [0] * 6 + [grip], dtype=np.float32)
        obs = dict(task="pick up the cup.", state=state, images=[frame + 1, frame + 2, frame + 3])
        self.actions = np.arange(len(cmd) * 8, dtype=np.float32).reshape(-1, 8)
        self.actions[:, -1] = cmd
        result = np.array([row["action"] for row in self.model(obs, session_id=session)])
        np.testing.assert_array_equal(result, self.actions[:len(result)])
        self.assertEqual(state[-1], np.float32(grip))
        np.testing.assert_allclose(self.sent[-1]["state"], np.r_[state[:-1], state[-1] * 0.824033], rtol=1e-6)
        return len(result)

    def test_moving_closed_grasp_with_further_measured_closure(self):
        self.assertEqual(self.call(.40), 8)
        self.assertEqual(self.call(.44, .10), 4)
        self.assertEqual(self.call(.445, .23), 8)
        self.assertEqual([int(p["step"]) for p in self.sent], [0, 1, 2])
        self.assertEqual([int(p["count"]) for p in self.sent], [2, 4, 4])
        np.testing.assert_array_equal(self.sent[0]["img0"], self.sent[1]["img0"])
        np.testing.assert_array_equal(self.sent[0]["img1"], self.sent[1]["img2"])

    def test_requires_arm_motion_and_a_previously_seated_grip(self):
        for idx, (before, after, movement) in enumerate([
            (.40, .49, .015), (.40, .405, .15), (.40, .30, .15),
            (.02, .60, .20), (.99, 1.00, .20),
        ]):
            with self.subTest(idx=idx):
                self.call(before, session=str(idx))
                self.assertEqual(self.call(after, movement, session=str(idx)), 8)

    def test_open_transitions_and_predicted_release(self):
        for idx, cmd in enumerate([(0,) * 8, (1,) * 7 + (0,), (1,) * 9 + (0,) * 3,
                                   (1,) * 13 + (0,) * 3]):
            with self.subTest(cmd=cmd):
                self.call(.30, session=str(idx))
                self.assertEqual(self.call(.42, .20, cmd, session=str(idx)), len(cmd))
                self.assertEqual(self.call(.52, .30, session=str(idx)), 8)
        self.call(.30, cmd=(0,) * 3 + (1,) * 5, session="transition")
        self.assertEqual(self.call(.42, .20, session="transition"), 8)

    def test_interleaved_sessions_reuse_and_fallback(self):
        self.call(.31)
        self.assertEqual(self.call(.45, .13, session="b"), 8)
        self.assertEqual(self.call(.45, .13), 4)
        self.model.end_session("a")
        self.assertEqual(self.call(.55, .24), 8)
        self.model({"task": "open the drawer"}, session_id="b")
        self.assertEqual(self.call(.60, .25, session="b"), 8)
        self.assertEqual(self.call(.64, .35, session="b"), 4)
        self.model.fallback.end_session.assert_called_once_with("a")

    def test_failed_worker_does_not_advance_state(self):
        self.call(.31)
        with patch.object(urllib.request, "urlopen", side_effect=TimeoutError), self.assertRaises(TimeoutError):
            self.call(.45, .13)
        self.assertEqual(self.call(.45, .13), 4)
        self.assertEqual([int(p["step"]) for p in self.sent], [0, 1])


if __name__ == "__main__":
    unittest.main()
