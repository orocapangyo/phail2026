"""Fit a toy controller and reproduce a brightness boundary with synthetic inputs.

Run with PYTHONPATH=src:src/parent:src/policy. This program never contacts a
robot, a registry or a scoring service.
"""

import tempfile
from pathlib import Path

import numpy as np
from extension import Balanced
from learned import Model

from fit import bundle, fit_episode
from test_learned import place, sample


def demonstrate():
    episode = place()
    observation = sample(episode)
    trained = fit_episode(episode, observation["task"])
    with tempfile.TemporaryDirectory() as folder:
        dest = Path(folder) / "one.npz"
        bundle([trained], dest)
        original = Model(dest)
        corrected = Balanced(dest)
        results = []
        for level in (0, 1, 2, 3, 4, 6, 8):
            pixels = np.clip(
                episode["initial"].astype(np.int16) + level, 0, 255
            ).astype(np.uint8)
            obs = dict(observation, images=list(pixels))
            basic = original.start(obs)
            adjusted = corrected.start(obs)
            row = [level, basic is not None, adjusted is not None]
            print("RGB shift, reference admitted, submitted correction admitted", *row)
            results.append(row)
            if level == 0:
                command = adjusted.step(obs)
                if (
                    command.shape[1] != 8
                    or not 1 <= len(command) <= 30
                    or not np.isfinite(command).all()
                ):
                    raise ValueError("Invalid synthetic action chunk")
                print("Finite synthetic targets", command.shape)
        if [r[2] for r in results] != [True, True, True, True, False, False, False]:
            raise ValueError("Unexpected synthetic boundary")
        unrelated = dict(observation, task="Inspect a red cup")
        if corrected.start(unrelated) is not None:
            raise ValueError("Unexpected match on unrelated text")


if __name__ == "__main__":
    demonstrate()
