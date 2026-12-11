"""Select the nine public RoboLab default instructions supported by the archived comparison."""

DEFAULTS = frozenset({
    "pick up the orange measuring cup",
    "put all the cubes and blocks in the bin",
    "put all the green fruit on the plate",
    "put the cube or the banana in the bowl",
    "put the rubiks cube behind the bowl",
    "put the white mug in the center of the table",
    "put three (3) fruits on the plate",
    "stack the rubiks cubes in a tower",
    "stack the yellow block on the red block",
})


def uses_pi05_default(instruction):
    return " ".join(instruction.lower().split()).removesuffix(".") in DEFAULTS
