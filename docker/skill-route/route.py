"""Select C2's resident π0.5 worker for supported, unambiguous requests."""

import os


BANANA_FIRST = "put the banana then the cube in the bowl"
BOWL_BIN = {
    "put the bowl in the grey bin",
    "pick up the bowl from the table and place it inside the grey bin",
}
CUBE_OR_BANANA = {
    "put the cube or the banana in the bowl",
    "choose either the rubiks cube or the yellow banana and place it inside the bowl",
}
YELLOW_STACK = {
    "stack the yellow block on the red block",
    "stack blocks: yellow on red",
    "pick up the yellow block on the left and place it precisely on top of the red block in front of the birdhouse",
}
ADDITIONS = {
    "none": set(),
    "bowl_bin": BOWL_BIN,
    "cube_or_banana": CUBE_OR_BANANA,
    "both": BOWL_BIN | CUBE_OR_BANANA,
    "yellow_stack": YELLOW_STACK,
}
mode = os.environ.get("SKILL_ROUTES", "both")
if mode not in ADDITIONS:
    raise ValueError(f"SKILL_ROUTES must be one of {', '.join(ADDITIONS)}, got {mode!r}")
PI_TASKS = ADDITIONS[mode] | {BANANA_FIRST}


def use_pi(task, descriptor=""):
    # C2 excludes this rig from π0.5, even if two instructions have identical text.
    if (descriptor or "").strip().lower() == "remote.molmo_spaces.droid":
        return False
    return " ".join(task.lower().split()).rstrip(".") in PI_TASKS
