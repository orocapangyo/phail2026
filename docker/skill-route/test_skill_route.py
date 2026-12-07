"""Exercise the same use_pi entry point that selects and dispatches the C2 worker."""

import os
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


BOWL = (
    "put the bowl in the grey bin",
    "Pick up the bowl from the table and place it inside the grey bin",
)
EITHER = (
    "Put the cube or the banana in the bowl",
    "Choose either the rubiks cube or the yellow banana and place it inside the bowl",
)
BANANA_FIRST = "put the banana then the cube in the bowl"
YELLOW_ON_RED = (
    "Stack the yellow block on the red block",
    "Stack blocks: yellow on red",
    "Pick up the yellow block on the left and place it precisely on top of the red block in front of the birdhouse",
)


def selector():
    return runpy.run_path(str(Path(__file__).with_name("route.py")))["use_pi"]


class SkillRouteTest(unittest.TestCase):
    def test_independent_selection_and_original_route(self):
        for mode, bowl, either in (
            ("both", True, True),
            ("bowl_bin", True, False),
            ("cube_or_banana", False, True),
            ("none", False, False),
        ):
            with patch.dict(os.environ, SKILL_ROUTES=mode):
                select = selector()
                for text, expected in [
                    *((text, bowl) for text in BOWL),
                    *((text, either) for text in EITHER),
                    (BANANA_FIRST, True),
                ]:
                    with self.subTest(mode=mode, text=text):
                        self.assertIs(select(text), expected)
                        self.assertIs(select("  " + text.upper().replace(" ", "  ") + ". "), expected)
                        self.assertFalse(select(text, " Remote.Molmo_Spaces.Droid "))

    def test_ambiguous_and_unrelated_instructions_keep_the_parent_fallback(self):
        controls = (
            "put away bowl",
            "Choose an object and put it in the bowl",
            "Put the cube and the banana in the bowl",
            "Pick up the rubiks cube and the yellow banana and place both inside the bowl",
            "Put everything in the bowl",
            "Put the cube then the banana in the bowl",
            "Put the cube or the banana in the bowl and then move the bowl",
            "Do not put the bowl in the grey bin",
            "put the bowl in the grey bin then put the mug in the bowl",
            "put the bowl in the left bin",
            "Place the grey bin inside the bowl",
            "Stack the left bowl on the right bowl",
            "Put the mustard in the left bin",
            "Move the bananas to the bagel plate",
            "Move an orange or a lime to the wood bowl",
            "Stack the yellow block on the red block",
            "Pick up the kettle",
            "Pick up the spatula and place it in the bowl",
        )
        with patch.dict(os.environ, SKILL_ROUTES="both"):
            select = selector()
            for text in controls:
                with self.subTest(text=text):
                    self.assertFalse(select(text))

    def test_yellow_stack_mode_only_adds_explicit_yellow_on_red_to_c2(self):
        with patch.dict(os.environ, SKILL_ROUTES="yellow_stack"):
            select = selector()
            for text in (*YELLOW_ON_RED, BANANA_FIRST):
                with self.subTest(text=text):
                    self.assertTrue(select(text, "remote.robolab.droid"))
                    self.assertTrue(select(text))
                    self.assertFalse(select(text, "remote.molmo_spaces.droid"))
            for text in (
                *BOWL, *EITHER,
                "Stack the red block on the yellow block", "Stack the blocks",
                "Stack the yellow block on the red block then pick up the mug",
                "Put the mustard in the left bin", "Pick up the kettle",
            ):
                with self.subTest(text=text):
                    self.assertFalse(select(text, "remote.robolab.droid"))
        for mode in ("both", "bowl_bin", "cube_or_banana", "none"):
            with patch.dict(os.environ, SKILL_ROUTES=mode):
                select = selector()
                for text in YELLOW_ON_RED:
                    self.assertFalse(select(text))

    def test_invalid_build_or_runtime_selection_is_detected_at_startup(self):
        with patch.dict(os.environ, SKILL_ROUTES="bwol_bin"):
            with self.assertRaises(ValueError):
                selector()


if __name__ == "__main__":
    unittest.main()
