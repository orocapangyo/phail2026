"""Exercise admission and inference routing with canonical text and protected neighbors."""

import json
import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, "/opt/molmobot")
from carton_server import CartonExpert, route_for
from hybrid import use_bot
from route import use_carton

DEFAULTS = (
    "Put all the cubes and blocks in the bin",
    "Put all the green fruit on the plate",
    "Put three (3) fruits on the plate",
    "Pick up the orange measuring cup",
    "Put the rubiks cube behind the bowl",
    "Put the cube or the banana in the bowl",
    "Stack the rubiks cubes in a tower",
    "Stack the yellow block on the red block",
    "Put the white mug in the center of the table.",
)
NEIGHBORS = (
    "Put the rubiks cube in front of the bowl",
    "Put the rubiks cube left of the bowl",
    "Put three fruit on the plate",
    "Put all fruit on the plate",
    "Put all the green fruit in the bin",
    "Pick up the orange bowl",
    "Pick up the measuring cup or spoon",
    "Put the banana then the cube in the bowl",
    "Put all the blocks in the bin",
    "Put the white mug on the corner of the table",
    "Stack the red block on the yellow block",
    "Stack blocks: yellow on red",
    "Stack the yellow block on the red block and then remove it",
    "Put the recyclable cartons in the grey bin",
    "pick up the spoon.",
    "pick up the white mug and place it on the bowl.",
    "Pick up the blue birthday card with fox and rabbit and place it in or on the green ashtray",
    "Move the pen to the right side",
    "",
)


def fair3_group(task):
    return "carton" if use_carton(task) else "bot" if use_bot(task) else "act2"


class PortfolioTests(unittest.TestCase):
    def check_paths(self, task, group):
        self.assertEqual(route_for(task), group)
        self.assertEqual(CartonExpert.request_group({"task": task}), group)

    def test_selected_defaults_and_surface_normalization(self):
        for default in DEFAULTS:
            for task in (
                default,
                default.upper(),
                "  " + default.replace(" ", "  ") + "  ",
            ):
                with self.subTest(task=task):
                    self.check_paths(task, "carton")

    def test_disjoint_instructions_and_unknown_groups(self):
        for task in NEIGHBORS:
            with self.subTest(task=task):
                self.check_paths(task, fair3_group(task))
        self.assertIsNone(CartonExpert.request_group({}))
        self.assertIsNone(CartonExpert.request_group({"task": None}))

    def test_team_best_route_on_lab_successes_lost_by_h1(self):
        # Instructions from the 13 official H1 loss replays, across both lab suites.
        for task in (
            "Put the bottle on the tray",
            "Move the basket to the right",
            "Pick up the screwdriver from the cup and put it on the table",
            "Remove the pen from the cup and put the pen on the book",
            "Flip the cup over",
            "Pick a Rubik's cube from the storage box and put it on the table",
            "Remove the sponge from the drawer",
            "Put the bottle on top of the book",
            "Close the drawer",
            "Remove the marker from the glass and put it on the table",
            "Close the top drawer",
            "Pick up the cup and put it on the left side of the table",
            "Put the marker in the glass",
        ):
            with self.subTest(task=task):
                self.check_paths(task, "act2")

    def test_all_authored_instructions_when_supplied(self):
        path = os.environ.get("ROUTE_OBSERVATIONS")
        if not path:
            self.skipTest(
                "Full authored observations are available in the experiment evidence"
            )
        cases = json.loads(Path(path).read_text())
        self.assertEqual(set(DEFAULTS), set(cases["selected"]))
        for task in cases["other_authored"]:
            with self.subTest(task=task):
                self.check_paths(task, fair3_group(task))


if __name__ == "__main__":
    unittest.main()
