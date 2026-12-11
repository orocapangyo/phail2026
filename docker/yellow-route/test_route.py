import unittest
from route import use_pi

class RouteTest(unittest.TestCase):
    def test_known_simulator_takes_precedence(self):
        for task in ("Pick up the cup", "Stack the yellow block on the red block"):
            self.assertTrue(use_pi(task, "remote.robolab.droid"))
            self.assertFalse(use_pi(task, "remote.molmo_spaces.droid"))

    def test_missing_descriptor_keeps_yellow_fallback(self):
        self.assertTrue(use_pi("Stack the yellow block on the red block", ""))
        self.assertFalse(use_pi("Pick up the cup", ""))

if __name__ == "__main__":
    unittest.main()
