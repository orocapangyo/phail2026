"""One local, public-layout RoboLab trial. Never submits to a hosted evaluation.

Run in the pinned Positronic client environment with two already running local
services. Results include a log of finite command counts, without camera images.
"""

import argparse
import hashlib
import importlib
import ipaddress
import json
import sys
import time
from pathlib import Path

import numpy as np
from positronic.cfg.eval.sim import robolab
from positronic.cli import _internal_main
from positronic.offboard.client import InferenceSession
from positronic.simulator.env_server.proxy import remote_embodiment
from positronic_evals.evals import EvalDefinition, EvalTask
from positronic_evals.labels import ROBOLAB_LABELER
from positronic_evals.scoring import EpisodeScore, MeanEpisodeScore, Scoring

LOCAL_SCORING = Scoring(
    labelers=(ROBOLAB_LABELER,),
    primary=MeanEpisodeScore(episode_score=EpisodeScore(use_subtask_score=True)),
)
TASKS = ("FruitsMovingOrangeOrLimeTask", "BBQSauceInBinTask", "MouseOnKeyboardTask")


def local_address(value):
    host, port = value.rsplit(":", 1)
    address = ipaddress.IPv4Address(host)
    if not (address.is_loopback or address.is_private) or not 1 <= int(port) <= 65535:
        raise ValueError("Expected a local IPv4 address and port")
    return value


def run():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--task", choices=TASKS, default=TASKS[0])
    p.add_argument("--sim", type=local_address, default="127.0.0.1:18981")
    p.add_argument("--policy", type=local_address, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    module = importlib.import_module("positronic.cli.eval.run")

    # Match the Stage 2 empty DROID descriptor. No scene or score data are
    # passed to the policy outside the standard task, camera and state channels.
    def descriptor(proxy, cameras, **options):
        return remote_embodiment(proxy, cameras, **{**options, "descriptor": ""})

    robolab.remote_embodiment = descriptor
    definition = EvalDefinition(
        config=".sim.robolab.benchmark",
        args={"task": args.task, "env_server": args.sim, "instruction_type": "default"},
        tasks=[EvalTask(name=args.task, trials=[{}])],
        time_limit_s=3600,
        scoring=LOCAL_SCORING,
        positronic_revision="bba4e91b340d3957661db6fe1e92693b61b49e40",
    )
    # Supply one local EvalDefinition instead of requesting a hosted suite.
    module._public_eval_definition = lambda name: definition
    original = InferenceSession.infer

    def measured(self, obs):
        start = time.monotonic()
        reply = original(self, obs)
        duration = time.monotonic() - start
        actions = np.array(
            [[*a["robot_command"].positions, a["target_grip"]] for a in reply], dtype="<f8"
        )
        if (
            actions.ndim != 2
            or actions.shape[1] != 8
            or not 1 <= len(actions) <= 30
            or not np.isfinite(actions).all()
        ):
            raise ValueError("Malformed policy reply")
        with (out / "calls.jsonl").open("a") as f:
            print(
                json.dumps(
                    {
                        "seconds": duration,
                        "actions": len(actions),
                        "sha256": hashlib.sha256(actions.tobytes()).hexdigest(),
                    }
                ),
                file=f,
            )
        return reply

    InferenceSession.infer = measured
    host, port = args.policy.rsplit(":", 1)
    sys.argv = [
        sys.argv[0],
        "eval",
        "run",
        "--eval=practice",
        "--policy=.remote",
        "--policy.address.host=" + host,
        "--policy.address.port=" + port,
        "--output_dir=" + str(out / "episodes"),
        "--policy.infer_timeout=15",
        "--charge_inference_time=True",
    ]
    _internal_main()


if __name__ == "__main__":
    run()
