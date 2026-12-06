from io import BytesIO
from urllib.request import urlopen

import configuronic as cfn
import numpy as np
import torch
from accelerate import cpu_offload

from hybrid import Hybrid
from positronic.offboard.server import serve
from positronic.policy.codecs import ACTION, ResizeMode, TransformImages
from positronic.vendors.molmoact2.server import droid_3cam
from route import use_pi


class YellowHybrid(Hybrid):
    def __init__(self):
        super().__init__()
        # Keep the action expert resident across its five denoising steps. Stream text
        # blocks from their immutable CPU copy for the once-per-request language pass.
        blocks = self.fallback._model.model.transformer.blocks
        for block in blocks:
            cpu_offload(block, execution_device=torch.device('cuda:0'),
                        preload_module_classes=[type(block).__name__])
        torch.cuda.empty_cache()
        with urlopen('http://127.0.0.1:8210/activate', timeout=30):
            pass
        self.bound = TransformImages(224, 224, mode=ResizeMode.BOUND)
        self.pad = TransformImages(224, 224, mode=ResizeMode.PAD)

    def __call__(self, obs, *, session_id):
        task = obs['task']
        if not use_pi(task):
            return super().__call__(obs, session_id=session_id)
        exterior, wrist = (self.pad.transform_frame(self.bound.transform_frame(im))
                           for im in (obs['images'][0], obs['images'][-1]))
        data = BytesIO()
        np.savez(data, exterior=exterior, wrist=wrist, state=obs['state'], task=task)
        with urlopen('http://127.0.0.1:8211', data=data.getvalue(), timeout=14) as response:
            actions = np.load(BytesIO(response.read()))
        # Match OpenPI's DROID joint-position action codec.
        actions[:, 7] = actions[:, 7] > 0.5
        return [{ACTION: action} for action in actions]


if __name__ == '__main__':
    cfn.cli({'': serve.override(model=cfn.Config(YellowHybrid), pipeline=droid_3cam)})
