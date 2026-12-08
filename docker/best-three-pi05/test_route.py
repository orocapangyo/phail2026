import unittest
from pathlib import Path
import runpy

use_pi = runpy.run_path(str(Path(__file__).with_name("route.py")))["use_pi"]


TARGETS = (
    "Put the recyclable cartons in the grey bin",
    "Put all the cubes and blocks in the bin",
    "Put the cube or the banana in the bowl",
)
FALLBACK = (
    "Put the banana then the cube in the bowl",
    "Put the cube then the banana in the bowl",
    "Put the cube and the banana in the bowl",
    "Choose either the rubiks cube or the yellow banana and place it inside the bowl",
    "Choose an object and put it in the bowl",
    "Stack the yellow block on the red block",
    "Put all the cubes in the bin",
    "Put all the cubes and blocks in the grey bin",
    "Recycle the cartons",
    "Put the recyclable cartons in the grey bin then open the drawer",
    "Put the bowl in the grey bin",
    "Pick up the spoon and place it on the bowl.",
    "Pick up the shaker.",
)


class RouteTest(unittest.TestCase):
    def test_three_evaluated_instructions(self):
        for text in TARGETS:
            for descriptor in ("", "remote.robolab.droid", "remote.molmo_spaces.droid"):
                with self.subTest(text=text, descriptor=descriptor):
                    self.assertTrue(use_pi(text, descriptor))
                    self.assertTrue(use_pi("  " + text.upper().replace(" ", "  ") + ".  ", descriptor))

    def test_near_misses_use_best_fallback(self):
        for text in FALLBACK:
            with self.subTest(text=text):
                self.assertFalse(use_pi(text))


if __name__ == "__main__":
    unittest.main()
