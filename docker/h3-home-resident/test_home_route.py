import math
import unittest

import numpy as np

from home_route import is_home_pose


HOME = [0, -0.628, 0, -2.513, 0, 1.885, 0]
# Raw values from the six recorded G1 fixtures; labels come from the recording source.
RECORDED_FIRST_Q = (
    # robolab_dec06/pr6-validation/robolab.stage_2.npz
    (True, [0.0, -0.6283185482025146, 0.0, -2.5132741928100586, 0.0, 1.884955644607544, 0.0]),
    # robolab_dec06/pr6-validation/molmo.stage_2.npz
    (False, [-0.022512922063469887, -0.7693192362785339, 0.037033561617136, -2.3686702251434326, 0.009764098562300205, 1.529445767402649, 0.033012449741363525]),
    # robolab_dec06/pr6-validation/molmo.lab_v5.npz
    (False, [-0.028999999165534973, -0.2669999897480011, -0.052000001072883606, -1.6449999809265137, -0.05400000140070915, 1.5789999961853027, 0.08900000154972076]),
    # robolab_dec08/molmo-hard-paired-TpRFHD/runs/h21/baseline/attempt-1/run/000000000000/000000000000/robot_state.q.parquet
    (False, [-0.010613023303449154, -0.5718262195587158, -0.05295579135417938, -2.577315330505371, 0.15752966701984406, 1.6724213361740112, 0.21256761252880096]),
    # robolab_dec08/droid-ladle-592-resume-25zCp6/b-pick-592-1/run/000000000000/000000000000/robot_state.q.parquet
    (False, [-0.043824341148138046, -0.7508318424224854, 0.027635956183075905, -2.335904836654663, 0.019337452948093414, 1.6046253442764282, 0.04334326088428497]),
    # robolab_dec06/pr6-validation/molmo-8-1/run/000000000000/000000000003/robot_state.q.parquet
    (False, [-0.028204457834362984, -0.7509059309959412, -0.02061123214662075, -2.3629958629608154, -0.03874482959508896, 1.592923641204834, -0.04199986159801483]),
)


class HomePoseTests(unittest.TestCase):
    def test_six_recorded_first_poses(self):
        for expected, q in RECORDED_FIRST_Q:
            with self.subTest(q=q):
                self.assertIs(is_home_pose(q), expected)

    def test_supported_representations(self):
        for q in (HOME, tuple(HOME), np.asarray(HOME), np.array(HOME, dtype=np.float32)):
            with self.subTest(q=q):
                self.assertIs(is_home_pose(q), True)

    def test_each_joint_includes_both_endpoints_and_excludes_next_float(self):
        for axis, center in enumerate(HOME):
            for sign in (-1, 1):
                with self.subTest(axis=axis, sign=sign):
                    q = HOME.copy()
                    q[axis] = center + sign * 0.02
                    self.assertIs(is_home_pose(q), True)
                    q[axis] = math.nextafter(q[axis], sign * math.inf)
                    self.assertIs(is_home_pose(q), False)

    def test_invalid_vectors_select_team_best(self):
        for q in (None, 0, "", {}, dict(enumerate(HOME)), [], HOME[1:], HOME + [0],
                  [HOME], np.array(HOME)[:, None], np.array(0.0)):
            with self.subTest(q=q):
                self.assertIs(is_home_pose(q), False)

    def test_invalid_joint_selects_team_best(self):
        for value in (None, False, np.bool_(False), 0j, np.timedelta64(0, "ns"),
                      "0", [0], np.array([0]), math.nan, math.inf, -math.inf, 10**1000):
            with self.subTest(value=value):
                self.assertIs(is_home_pose([value, *HOME[1:]]), False)


if __name__ == "__main__":
    unittest.main()
