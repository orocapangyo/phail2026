"""Check the open-grip variant against the packaged MolmoBot worker."""
import unittest

import numpy as np
import test_worker as shared


class OpenApproachTest(unittest.TestCase):
    assert_chunk = shared.WorkerTest.assert_chunk

    def test_only_open_approach_extends(self):
        below = np.nextafter(np.float32(0.20), np.float32(0))
        for measured in (0, below):
            self.assert_chunk([128] * 12 + [255] * 4, measured, 12)
        for measured in (0.20, 0.45):
            self.assert_chunk([0] * 16, measured, 8)

    def test_closed_grip_and_impending_changes_reobserve(self):
        for measured in (0, 0.45):
            self.assert_chunk([129] * 16, measured, 8)
            for switch in (1, 7, 8, 11):
                self.assert_chunk([0] * switch + [255] * (16 - switch), measured, 8)

    def test_closed_grip_release_keeps_original_window(self):
        for switch, length in ((8, 11), (10, 13), (12, 15), (14, 16)):
            self.assert_chunk([255] * switch + [0] * (16 - switch), 0.45, length)


if __name__ == "__main__":
    unittest.main()
