"""Verify both the serving and admission route of the installed carton server."""

import sys
import unittest

sys.path.insert(0, "/opt/molmobot")
from carton_server import CartonExpert, route_for
from hybrid import use_bot
from route import Dispatch, use_carton

TARGET = "Stack the yellow block on the red block"


class RouteTests(unittest.TestCase):
    def test_canonical_target_and_normalization(self):
        for task in (
            TARGET,
            TARGET.upper(),
            "  Stack  the yellow block on the red block. ",
        ):
            with self.subTest(task=task):
                self.assertEqual(route_for(task), "carton")
                self.assertEqual(CartonExpert.request_group({"task": task}), "carton")

    def test_other_prompts_match_the_fair3_policy(self):
        cases = (
            "Stack blocks: yellow on red",
            "Pick up the yellow block on the left and place it precisely on top of the red block in front of the birdhouse",
            "Stack the red block on the yellow block",
            "Stack the yellow block on the red block then remove it",
            "Stack the yellow block on the red bowl",
            "Put all the cubes and blocks in the bin",
            "Put the recyclable cartons in the grey bin",
            "pick up the white mug and place it on the bowl.",
            "Pick up the blue birthday card with fox and rabbit and place it in or on the green ashtray",
            "pick up the spoon.",
            "Move the pen to the right side",
            "",
        )
        for task in cases:
            expected = (
                "carton" if use_carton(task) else "bot" if use_bot(task) else "act2"
            )
            with self.subTest(task=task):
                self.assertEqual(route_for(task), expected)
                self.assertEqual(CartonExpert.request_group({"task": task}), expected)
        self.assertIsNone(CartonExpert.request_group({}))

    def test_dispatch_reuses_worker_and_original_transition(self):
        operations = []
        dispatch = Dispatch(operations.append, lambda: False)
        for task in (
            TARGET,
            "Put the recyclable cartons in the grey bin",
            "pick up the spoon.",
            "Move the pen",
        ):
            dispatch.select(route_for(task))
        self.assertEqual(
            operations, ["park_blocks", "activate_pi", "park_pi", "restore_blocks"]
        )


if __name__ == "__main__":
    unittest.main()
