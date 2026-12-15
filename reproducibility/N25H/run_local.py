"""Score one unmodified public RoboLab scene with a local Docker policy."""

import argparse
import hashlib
import json
import os
import re
import signal
import socket
import subprocess
import sys
import time
from contextlib import contextmanager
from pathlib import Path
from urllib import request
from uuid import uuid4

from positronic.drivers.roboarm.models import bundled_franka_model
from positronic.simulator.env_server.protocol import encode

from rebuild import ROOT, require, verify_runtime
from score_local import TASKS

SIM_SHA = "43c7be35b248aed7bf8d21ed73a8edac04349979bcf54980e0dff31846461a27"
META_SHA = "58039f0e9c75bc942b30d0ef668274d7259d4245eab85710cb3714e13184df88"


def call(*cmd):
    return subprocess.check_output(cmd, text=True, timeout=100).strip()


def stop_process(proc):
    if proc.poll() is None:
        os.killpg(proc.pid, signal.SIGTERM)
        try:
            proc.wait(timeout=20)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            proc.wait(timeout=20)


@contextmanager
def server(args, env):
    src = args.positronic.resolve() / "positronic/simulator"
    script = src / "robolab/env.py"
    require(
        hashlib.sha256(script.read_bytes()).hexdigest() == SIM_SHA,
        "Check Positronic simulator version",
    )
    data = encode(bundled_franka_model())
    require(hashlib.sha256(data).hexdigest() == META_SHA, "DROID metadata mismatch")
    meta = args.output / "robot_meta.bin"
    meta.write_bytes(data)
    sim_env = dict(
        env,
        CUDA_DEVICE_ORDER="PCI_BUS_ID",
        CUDA_VISIBLE_DEVICES=str(args.sim_gpu),
        ROBOLAB_ROBOT_META=str(meta),
        PYTHONPATH=os.pathsep.join(str(src / d) for d in ("robolab", "env_server")),
    )
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    with (args.output / "simulator.log").open("w") as log:
        proc = subprocess.Popen(
            [
                str(args.isaac_python.absolute()),
                "-Bu",
                str(script),
                "--host",
                "127.0.0.1",
                "--port",
                str(port),
                "--headless",
            ],
            stdout=log,
            stderr=subprocess.STDOUT,
            env=sim_env,
            cwd=args.output,
            start_new_session=True,
        )
        try:
            for _ in range(720):
                require(proc.poll() is None, "Simulation stopped. See simulator.log")
                if call("ss", "-H", "-ltn", "sport = :" + str(port)):
                    yield "127.0.0.1:" + str(port)
                    return
                time.sleep(0.5)
            raise TimeoutError("Simulation did not become ready. See simulator.log")
        finally:
            stop_process(proc)


@contextmanager
def policy(args):
    name = "n25h-" + uuid4().hex[:12]
    net = call("docker", "network", "create", "--internal", name)
    container = None
    try:
        container = call(
            "docker",
            "run",
            "--pull=never",
            "-d",
            "--network",
            name,
            "--gpus",
            "device=" + str(args.policy_gpu),
            "--cpus=14",
            "--memory=38g",
            "--tmpfs",
            "/tmp:rw,exec,size=2g",
            "--tmpfs",
            "/root/.cache:rw,exec,size=2g",
            "-e",
            "HF_HUB_OFFLINE=1",
            "-e",
            "TRANSFORMERS_OFFLINE=1",
            args.image,
        )
        ip = call(
            "docker",
            "inspect",
            "-f",
            "{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}",
            container,
        )
        req = request.Request("http://" + ip + ":8000/api/v1/keepalive", method="POST")
        op = request.build_opener(request.ProxyHandler({}))
        deadline = time.monotonic() + 360
        while time.monotonic() < deadline:
            require(
                call("docker", "inspect", "-f", "{{.State.Running}}", container)
                == "true",
                "Policy stopped. See policy.log",
            )
            try:
                with op.open(req, timeout=2) as resp:
                    ready = resp.status == 200
            except OSError:
                ready = False
            if ready:
                yield ip
                return
            time.sleep(1)
        raise TimeoutError("Policy did not become ready. See policy.log")
    finally:
        if container is not None:
            with (args.output / "policy.log").open("w") as log:
                subprocess.run(
                    ["docker", "logs", container],
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    check=False,
                )
            call("docker", "rm", "-f", container)
        call("docker", "network", "rm", net)


def score(args, env, endpoint, host):
    logfile = args.output / "client.log"
    with logfile.open("w") as log:
        subprocess.run(
            [
                sys.executable,
                "-Bu",
                str(ROOT / "score_local.py"),
                "--task",
                args.task,
                "--sim",
                endpoint,
                "--policy",
                host + ":8000",
                "--output",
                str(args.output / "trial"),
            ],
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
            check=True,
            timeout=2700,
        )
    matches = re.findall(
        r"^score ([0-9.]+) over 1 episodes?, 0 unscored\s*$", logfile.read_text(), re.MULTILINE
    )
    require(len(matches) == 1, "No complete native score. See client.log")
    calls = [
        json.loads(l)
        for l in (args.output / "trial/calls.jsonl").read_text().splitlines()
    ]
    result = {
        "task": args.task,
        "image": args.image,
        "score": float(matches[0]),
        "calls": len(calls),
        "first_command_chunk_sha256": calls[0]["sha256"],
        "max_seconds": max(r["seconds"] for r in calls),
    }
    (args.output / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", required=True)
    parser.add_argument("--build", type=Path, default=ROOT / ".work/build")
    parser.add_argument("--isaac-python", type=Path, required=True)
    parser.add_argument(
        "--positronic", type=Path, required=True, help="Pinned simulator checkout"
    )
    parser.add_argument("--task", choices=TASKS, default=TASKS[0])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--policy-gpu", type=int, default=0)
    parser.add_argument("--sim-gpu", type=int, default=1)
    args = parser.parse_args()
    os.umask(0o077)
    require(
        args.policy_gpu >= 0 and args.sim_gpu >= 0 and args.policy_gpu != args.sim_gpu,
        "Use distinct GPUs",
    )
    require(
        args.isaac_python.is_file(), "Expected an existing RoboLab Python interpreter"
    )
    require(
        args.image and not args.image.startswith("-"), "Expected a Docker tag or ID"
    )
    args.image = call("docker", "image", "inspect", "--format", "{{.Id}}", args.image)
    verify_runtime(args.build, args.image)
    args.output = args.output.resolve()
    args.output.mkdir(parents=True, exist_ok=False)
    env = dict(
        os.environ,
        HF_HUB_OFFLINE="1",
        TRANSFORMERS_OFFLINE="1",
        UV_OFFLINE="1",
        PIP_NO_INDEX="1",
        OMP_NUM_THREADS="2",
        OPENBLAS_NUM_THREADS="1",
        PYTHONPATH="",
    )
    env.pop("POSITRONIC_PLATFORM_API_KEY", None)
    print("Starting local policy", flush=True)
    with policy(args) as host:
        env["NO_PROXY"] = env["no_proxy"] = host + ",127.0.0.1,localhost,::1"
        print("Starting public-layout simulator", flush=True)
        with server(args, env) as endpoint:
            print("Scoring", args.task, flush=True)
            score(args, env, endpoint, host)


if __name__ == "__main__":
    main()
