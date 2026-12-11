import unittest

from session_routes import SessionRoutes


HOME = [0.0, -0.628, 0.0, -2.513, 0.0, 1.885, 0.0]
YELLOW = "Stack the yellow block on the red block"
BIN = "Put all the cubes and blocks in the bin"


class TargetedRouteTest(unittest.TestCase):
    def setUp(self):
        self.routes = SessionRoutes(lambda text: text.lower().startswith("pick up"))

    def test_home_pose_uses_pi_for_both_target_instructions(self):
        for task in (YELLOW, BIN, "  PUT all the   cubes and blocks in the bin. "):
            with self.subTest(task=task):
                self.assertEqual(self.routes.select(task, HOME, task), "pi05")

    def test_other_home_pose_tasks_follow_the_team_routes(self):
        for task, expected in [
            ("Pick up the spoon.", "molmobot"),
            ("Stack the red block on the yellow block", "molmoact2"),
            (BIN + " then close it", "molmoact2"),
            ("", "molmoact2"),
        ]:
            with self.subTest(task=task):
                self.assertEqual(self.routes.select(task, HOME, task), expected)

    def test_first_pose_binds_only_until_the_session_ends(self):
        self.assertEqual(self.routes.select("s", None, YELLOW), "molmoact2")
        self.assertEqual(self.routes.select("s", HOME, YELLOW), "molmoact2")
        self.routes.end("s")
        self.assertEqual(self.routes.select("s", HOME, YELLOW), "pi05")
        self.assertEqual(self.routes.select("s", None, YELLOW), "pi05")


if __name__ == "__main__":
    unittest.main()
