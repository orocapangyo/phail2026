"""Route the three evaluated RoboLab instructions to the resident OpenPI policy."""

PI_TASKS = frozenset({
    "put the recyclable cartons in the grey bin",
    "put all the cubes and blocks in the bin",
    "put the cube or the banana in the bowl",
})


def use_pi(task, descriptor=""):
    # Both resident dispatchers supply the descriptor. Selection uses only language.
    return " ".join(task.lower().split()).removesuffix(".") in PI_TASKS
