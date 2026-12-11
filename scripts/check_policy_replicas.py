"""Exercise two copies of one running policy image with 12 independent sessions on each."""
import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from threading import Barrier

import numpy as np
from positronic import keys
from positronic.offboard.client import InferenceSession
from positronic_wire.websocket import WebsocketClientConnection
from websockets.sync.client import connect


def observation(index, step, prompt):
    rng = np.random.default_rng(1024 * index + step)
    obs = {cam: rng.integers(0, 256, (352, 624, 3), dtype=np.uint8)
           for cam in (keys.EXTERIOR_IMAGE, keys.EXTERIOR_IMAGE_2, keys.WRIST_IMAGE)}
    obs.update({keys.JOINTS: np.array([0, -0.8, 0, -2.4, 0, 1.6, 0.8], dtype=np.float32),
                keys.GRIP: 0.01, keys.TASK: prompt})
    return obs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replicas", nargs=2, metavar="HOST:PORT")
    args = parser.parse_args()
    if args.replicas[0] == args.replicas[1]:
        parser.error("Provide separate endpoints for the two replicas.")

    sessions = []
    with ExitStack() as stack, ThreadPoolExecutor(max_workers=24) as pool:
        for endpoint in args.replicas:
            for _ in range(12):
                conn = WebsocketClientConnection(connect(f"ws://{endpoint}/api/v1/session", proxy=None))
                session = InferenceSession(conn, infer_timeout=15)
                stack.callback(session.close)
                sessions.append(session)

        for step in range(2):
            barrier = Barrier(len(sessions), timeout=30)

            def infer(index):
                prompt = "Pick up the cup" if index % 2 else "Open the drawer"
                obs = observation(index, step, prompt)
                barrier.wait()
                started = time.monotonic()
                actions = sessions[index].infer(obs)
                elapsed = time.monotonic() - started
                if not isinstance(actions, list) or not actions:
                    raise ValueError(f"Empty action chunk for session {index}")
                wire = sessions[index].wire_timing
                return {"send_ms": wire["send_ms"], "recv_ms": wire["recv_ms"], "replica": index // 12, "session": index % 12, "step": step,
                        "client_seconds": elapsed, "actions": len(actions)}

            for record in pool.map(infer, range(len(sessions))):
                print(json.dumps(record), flush=True)


if __name__ == "__main__":
    main()
