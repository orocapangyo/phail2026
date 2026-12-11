"""Check that only the additional default bin instruction is controlled by the opt-out."""

import os
import sys
import unittest

sys.path.insert(0, "/opt/molmobot")
from carton_server import CartonExpert, route_for
from hybrid import use_bot
from route import use_carton

YELLOW = "Stack the yellow block on the red block"
BIN = "Put all the cubes and blocks in the bin"


class CubeBinRouteTests(unittest.TestCase):
    def test_bin_switch_controls_only_the_default_prompt(self):
        bin_route = (
            "act2"
            if os.environ.get("PI05_CUBES_AND_BLOCKS_IN_BIN") == "0"
            else "carton"
        )
        for task in (BIN, BIN.upper(), "  Put all the cubes  and blocks in the bin. "):
            with self.subTest(task=task):
                self.assertEqual(route_for(task), bin_route)
                self.assertEqual(CartonExpert.request_group({"task": task}), bin_route)
        for task in (YELLOW, "Put the recyclable cartons in the grey bin"):
            with self.subTest(task=task):
                self.assertEqual(route_for(task), "carton")
                self.assertEqual(CartonExpert.request_group({"task": task}), "carton")

    def test_neighboring_instructions_keep_inherited_routes(self):
        tasks = (
            "Put all the cubes and blocks in the bowl",
            "Put all the cubes and blocks in the bin then close it",
            "Put all the blocks in the bin",
            "Put all the cubes in the bin",
            "Put the cube or the banana in the bowl",
            "Stack blocks: yellow on red",
            "Stack the red block on the yellow block",
            "Pick up the yellow block on the left and place it precisely on top of the red block in front of the birdhouse",
            "Pick up the blue birthday card with fox and rabbit and place it in or on the green ashtray",
            "pick up the spoon.",
            "Move the pen to the right side",
        )
        for task in tasks:
            expected = (
                "carton" if use_carton(task) else "bot" if use_bot(task) else "act2"
            )
            with self.subTest(task=task):
                self.assertEqual(route_for(task), expected)
                self.assertEqual(CartonExpert.request_group({"task": task}), expected)


if __name__ == "__main__":
    unittest.main()
