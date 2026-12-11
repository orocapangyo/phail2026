"""Exercise the installed worker on CPU with synthetic checkpoint output."""
import ast
from pathlib import Path
import unittest
from unittest.mock import Mock

import numpy as np


def load_infer():
    # Reading only infer avoids starting the model and the worker's HTTP listener.
    path = Path("/opt/molmobot/bot_worker.py")
    module = ast.parse(path.read_text(), filename=str(path))
    module.body = [node for node in module.body
                   if isinstance(node, ast.FunctionDef) and node.name == "infer"]
    model = Mock()
    namespace = {"np": np, "agent": model}
    exec(compile(module, str(path), "exec"), namespace)
    return namespace["infer"], model


class WorkerTest(unittest.TestCase):
    def assert_chunk(self, grip, measured, length):
        infer, model = load_infer()
        prediction = np.arange(16 * 8, dtype=np.float32).reshape(16, 8)
        prediction[:, 7] = grip
        original = prediction.copy()
        model.get_action_chunk.return_value = prediction
        state = np.zeros(8, dtype=np.float32)
        state[-1] = measured
        result = infer([], "pick and place", state)
        self.assertEqual(result.shape, (length, 8))
        np.testing.assert_array_equal(result[:, :7], original[:length, :7])
        np.testing.assert_array_equal(result[:, 7], original[:length, 7] > 128)
        np.testing.assert_array_equal(prediction, original)

    def test_stable_predictions_use_more_of_the_learned_trajectory(self):
        for grip, measured in [(0, 0), (255, 0.4), (128, 0.4), (129, 0)]:
            with self.subTest(grip=grip, measured=measured):
                self.assert_chunk([grip] * 16, measured, 12)

    def test_replan_near_a_predicted_grip_change(self):
        for switch in (1, 7, 8, 11):
            with self.subTest(switch=switch):
                self.assert_chunk([0] * switch + [255] * (16 - switch), 0, 8)
        self.assert_chunk([255] * 8 + [0] * 8, 0.05, 8)
        self.assert_chunk([255] * 10 + [0] + [255] * 5, 0.45, 8)
        self.assert_chunk([0] * 12 + [255] * 4, 0, 12)

    def test_measured_closure_keeps_existing_predicted_release_window(self):
        for switch, length in [(8, 11), (10, 13), (12, 15), (14, 16)]:
            with self.subTest(switch=switch):
                self.assert_chunk([255] * switch + [0] * (16 - switch), 0.45, length)


if __name__ == "__main__":
    unittest.main()
