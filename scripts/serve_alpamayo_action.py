"""Serve a trained single-task Alpamayo action head on localhost for a RoboLab replay."""

import argparse
import io
import socket
import struct
import subprocess
import sys
import threading
from pathlib import Path

import numpy as np


def send(stream, body):
    stream.write(struct.pack("!I", len(body)))
    stream.write(body)
    stream.flush()


def receive(stream):
    header = stream.read(4)
    if not header:
        raise EOFError("Inference peer closed its socket")
    if len(header) != 4:
        raise ValueError("Truncated message header")
    size = struct.unpack("!I", header)[0]
    if size > 64 * 1024**2:
        raise ValueError("Message exceeds local image limit")
    body = stream.read(size)
    if len(body) != size:
        raise ValueError("Truncated message")
    return body


def worker(args):
    import torch

    from alpamayo_action_head import load_head

    if args.encoder_dir is None:
        from alpamayo_vision import VisionEncoder
    else:
        sys.path.insert(0, str(args.encoder_dir.resolve()))
        from encoder import VisionEncoder

    torch.set_num_threads(2)
    model = load_head(args.head)
    encoder = VisionEncoder(args.vision_checkpoint, device=args.device)
    metadata = torch.load(args.head, map_location="cpu", weights_only=True)
    with socket.socket(fileno=args.fd) as sock, sock.makefile("rwb") as stream:
        send(stream, metadata["instruction"].encode())
        while True:
            try:
                request = receive(stream)
            except EOFError:
                break
            try:
                with np.load(io.BytesIO(request), allow_pickle=False) as obs:
                    frames = [obs[f"cam{i}"] for i in range(3)]
                    state = torch.from_numpy(obs["state"]).reshape(1, 8)
                visual = torch.from_numpy(encoder.encode_rgb(frames)).unsqueeze(0)
                with torch.inference_mode():
                    command = model(visual, state)[0].numpy()
                if not np.isfinite(command).all() or command.shape not in ((8,), (4, 8)):
                    raise ValueError("Invalid robot action")
                send(stream, b"A" + command.astype("<f4").tobytes())
            except Exception as exc:
                send(stream, b"E" + str(exc).encode())


def serve(args):
    from positronic.offboard.server import serve_model, websocket
    from positronic.offboard.spec import Model, PolicyDeployment
    from positronic.policy import Sequential
    from positronic.policy.codecs import ACTION
    from positronic.policy.processors import ChunkedSchedule, TrajectoryPlayer
    from positronic.vendors.molmoact2.codecs import droid_3cam

    class LocalModel(Model):
        def __init__(self):
            local, remote = socket.socketpair()
            encoder_args = ["--encoder-dir", str(args.encoder_dir)] if args.encoder_dir else []
            try:
                self.process = subprocess.Popen(
                    [
                        str(args.worker_python),
                        str(Path(__file__).resolve()),
                        "worker",
                        "--fd",
                        str(remote.fileno()),
                        *encoder_args,
                        "--vision-checkpoint",
                        str(args.vision_checkpoint),
                        "--head",
                        str(args.head),
                        "--device",
                        args.device,
                    ],
                    pass_fds=[remote.fileno()],
                )
            finally:
                remote.close()
            self.lock = threading.Lock()
            self.stream = local.makefile("rwb")
            local.close()
            try:
                self.instruction = receive(self.stream).decode().strip()
            except Exception:
                self.close()
                raise

        def __call__(self, obs, *, session_id):
            if obs["task"].strip() != self.instruction:
                raise ValueError("The trained action head supports one RoboLab instruction")
            buf = io.BytesIO()
            images = obs["images"]
            if len(images) != 3:
                raise ValueError("Three cameras are required")
            np.savez(
                buf,
                state=np.asarray(obs["state"], dtype="<f4"),
                **{f"cam{i}": v for i, v in enumerate(images)},
            )
            with self.lock:
                send(self.stream, buf.getvalue())
                response = receive(self.stream)
            if response[:1] != b"A":
                raise RuntimeError(response[1:].decode(errors="replace"))
            command = np.frombuffer(response[1:], dtype="<f4").copy()
            if command.size not in (8, 32) or not np.isfinite(command).all():
                raise ValueError("Invalid response from local inference worker")
            return [{ACTION: step} for step in command.reshape(-1, 8)]

        def close(self):
            self.stream.close()
            try:
                self.process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.process.terminate()
                self.process.wait(timeout=10)

    pipeline = PolicyDeployment(
        Sequential(TrajectoryPlayer(replan_on_error=True), ChunkedSchedule(15.0)),
        droid_3cam(),
        compress_images=False,
    )
    wire = websocket.override(**{"served_address.host": "127.0.0.1", "served_address.port": args.port})()
    serve_model(LocalModel, pipeline, [wire], idle_timeout_min=None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["serve", "worker"])
    parser.add_argument("--fd", type=int)
    parser.add_argument("--worker-python", type=Path)
    parser.add_argument(
        "--encoder-dir", type=Path, help="Optional directory containing an archived encoder.py"
    )
    parser.add_argument("--vision-checkpoint", type=Path, required=True)
    parser.add_argument("--head", type=Path, required=True)
    parser.add_argument("--port", type=int, default=18762)
    parser.add_argument("--device", choices=["cpu", "cuda"], default="cuda")
    args = parser.parse_args()
    if args.mode == "serve":
        if not args.worker_python:
            parser.error("serve requires --worker-python")
        serve(args)
    else:
        if args.fd is None:
            parser.error("worker requires a private socket file descriptor")
        worker(args)


if __name__ == "__main__":
    main()
