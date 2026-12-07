import logging
import os
from threading import RLock
from urllib.request import urlopen

import configuronic as cfn
import torch

from hybrid import Hybrid, use_bot
from positronic import keys
from positronic.offboard.server import serve
from positronic.policy.codecs import ResizeMode, TransformImages
from positronic.vendors.molmoact2.server import droid_3cam
from residency import Residency, WorkerProcesses, banana_enabled
from route import use_pi
from yellow_server import DESCRIPTOR, RoutingObservationCodec, YellowHybrid

logger = logging.getLogger(__name__)


def worker_command(worker, action):
    port = 8210 if worker == "molmobot" else 8211
    if action == "activate":
        torch.cuda.empty_cache()
    with urlopen(f"http://127.0.0.1:{port}/{action}", timeout=14) as response:
        response.read()


class ResidentHybrid(YellowHybrid):
    def __init__(self):
        # Load and warm the original five-step MolmoAct2 in its native GPU layout.
        Hybrid.__init__(self)
        blocks = self.fallback._model.model.transformer.blocks
        if len(blocks) != 36 or not all(
            p.device.type == "cuda" for block in blocks for p in block.parameters()
        ):
            raise RuntimeError("Expected all 36 MolmoAct2 text blocks on the GPU")
        self.bound = TransformImages(224, 224, mode=ResizeMode.BOUND)
        self.pad = TransformImages(224, 224, mode=ResizeMode.PAD)
        self._logged = set()
        self.session_routes = {}
        self.lock = RLock()
        self.workers = WorkerProcesses({
            "molmobot": int(os.environ["MOLMOBOT_WORKER_PID"]),
            "pi05": int(os.environ["PI05_WORKER_PID"]),
        })
        self.residency = Residency(worker_command, self.workers.exited)
        self.pi_enabled = banana_enabled()
        if not self.workers.exited("molmobot"):
            self.residency.select("molmobot")
        logger.info("ready text_gpu=36 active=%s pi05_route=%d", self.residency.active, self.pi_enabled)

    def __call__(self, obs, *, session_id):
        with self.lock:
            task = obs["task"]
            descriptor = obs.get(DESCRIPTOR, "")
            pi = self.pi_enabled and use_pi(task, descriptor)
            route = "pi05" if pi else ("molmobot" if use_bot(task) else "molmoact2")
            self.residency.select(route)
            if self.session_routes.get(session_id) != route:
                logger.info("session %s descriptor=%r internal_route=%s active=%s",
                            session_id, descriptor, route, self.residency.active)
                self.session_routes[session_id] = route
            if self.pi_enabled:
                return super().__call__(obs, session_id=session_id)
            original = dict(obs)
            original.pop(DESCRIPTOR, None)
            return Hybrid.__call__(self, original, session_id=session_id)

    def end_session(self, session_id):
        with self.lock:
            self.session_routes.pop(session_id, None)
            self._logged.discard(session_id)
            return super().end_session(session_id)


    def close(self):
        try:
            super().close()
        finally:
            self.workers.close()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    observation = cfn.Config(RoutingObservationCodec, exterior_camera_2=keys.EXTERIOR_IMAGE_2)
    pipeline = droid_3cam.override(**{"codec.obs": observation})
    cfn.cli({"": serve.override(model=cfn.Config(ResidentHybrid), pipeline=pipeline)})
