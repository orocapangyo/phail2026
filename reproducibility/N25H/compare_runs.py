"""Compare the joint and gripper commands executed in two local trials."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq


def trial(folder):
    (episode,) = [p.parent for p in folder.rglob("static.json")]
    meta = json.loads((episode / "static.json").read_bytes())
    if not meta["eval.terminated"] or not meta["eval.charge_inference_time"]:
        raise ValueError("Expected a complete time-charged trial")

    def field(name):
        return pq.read_table(
            episode / (name + ".parquet"), columns=["ts.emitted.world", "value"]
        ).to_pydict()

    joints = field("robot_command.joints")
    gripper = field("target_grip")
    if len(joints["value"]) != len(gripper["value"]):
        raise ValueError("Missing paired commands")
    anchor = field("robot_state.q")["ts.emitted.world"][0]
    times = (
        np.array(
            [joints["ts.emitted.world"], gripper["ts.emitted.world"]], dtype="<i8"
        ).T
        - anchor
    )
    values = np.column_stack((joints["value"], gripper["value"])).astype("<f8")
    if values.shape[1] != 8 or not len(values) or not np.isfinite(values).all():
        raise ValueError("Invalid joint or gripper command")
    return meta["eval.task"], values, times


def prefix(mask):
    return int(np.logical_and.accumulate(mask).sum())


def compare(left, right):
    task, a, t = trial(left)
    other, b, u = trial(right)
    if other != task:
        raise ValueError("Different tasks")
    n = min(len(a), len(b))
    match = (a[:n] == b[:n]).all(axis=1)
    same_time = (t[:n] == u[:n]).all(axis=1)
    same_intervals = (t[:n] - t[0] == u[:n] - u[0]).all(axis=1)
    return {
        "task": task,
        "commands": [len(a), len(b)],
        "values_sha256": [hashlib.sha256(v.tobytes()).hexdigest() for v in [a, b]],
        "prefix_values": prefix(match),
        "prefix_values_and_times": prefix(match & same_time),
        "prefix_values_and_intervals": prefix(match & same_intervals),
        "first_joint_ns": [int(t[0, 0]), int(u[0, 0])],
        "max_absolute_delta_ns": int(np.max(np.abs(t[:n] - u[:n]))),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=Path)
    parser.add_argument("right", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.left, args.right), indent=2))
