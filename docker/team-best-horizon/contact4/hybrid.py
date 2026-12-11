import io
import re
import urllib.request

import configuronic as cfn
import numpy as np
import torch

from positronic.offboard.server import serve
from positronic.offboard.server_utils import warmup
from positronic.offboard.spec import Model
from positronic.policy.codecs import ACTION
from positronic.vendors.molmoact2.policy import MolmoAct2Model, warm_observation
from positronic.vendors.molmoact2.server import droid_3cam


def use_bot(task):
    # Route single-object kitchen pickups, preserving the incumbent for other intents.
    text = task.lower().strip().rstrip('.')
    if re.fullmatch(r"pick up the [^,]+ and place it (?:on|in|in or on) the [^,]+", text):
        return True
    if not text.startswith("pick up the ") or re.search(r"\b(and|then|from|onto|into|place|put|drawer|shelf)\b", text):
        return False
    return bool(re.search(r"\b(apple|potato|egg|bottle|fork|spoon|ladle|kettle|bowl|cup|shaker|tissue|remote|towel|knife|spatula|mug|box|plate|pan|soap|glass|pot|sponge|spray|pepper|salt|bread|tomato)\b", text))


class Hybrid(Model):
    def __init__(self):
        self.fallback = MolmoAct2Model('allenai/MolmoAct2-DROID', num_steps=5)
        warmup(self.fallback, warm_observation())
        torch.cuda.empty_cache()
        self.sessions = {}
        self.closed_states = {}

    def __call__(self, obs, *, session_id):
        task = obs['task']
        if not use_bot(task):
            self.closed_states.pop(session_id, None)
            return self.fallback(obs, session_id=session_id)
        cameras = (obs['images'][0], obs['images'][-1])
        step, previous = self.sessions.get(session_id, (0, None))
        frames = [img for idx, cur in enumerate(cameras) for img in ([previous[idx], cur] if previous is not None else [cur])]
        measured = np.array(obs['state'], dtype=np.float32, copy=True)
        state = measured.copy()
        state[-1] *= 0.824033
        payload = io.BytesIO()
        np.savez(payload, state=state, task=task, step=step, count=len(frames), **{f'img{i}':v for i,v in enumerate(frames)})
        with urllib.request.urlopen('http://127.0.0.1:8210', data=payload.getvalue(), timeout=14) as response:
            actions = np.load(io.BytesIO(response.read()))
        # Closure is measured on [0, 1] in the original observation. A further
        # close under an already closed command can mean the object is shifting.
        last_closed = self.closed_states.pop(session_id, None)
        if len(actions) == 8 and np.all(actions[:, 7] == 1):
            if last_closed is not None:
                closure_change = measured[-1] - last_closed[-1]
                joint_motion = np.max(np.abs(measured[:7] - last_closed[:7]))
                if closure_change >= 0.025 and joint_motion >= 0.05:
                    actions = actions[:4]
                    print(f'contact-reobserve step={step} closure_delta={closure_change:.4f} '
                          f'max_joint_motion_rad={joint_motion:.4f} prefix=4', flush=True)
            if 0.20 <= measured[-1] < 0.97:
                self.closed_states[session_id] = measured
        self.sessions[session_id] = (step + 1, cameras)
        return [{ACTION:a} for a in actions]

    def end_session(self, session_id):
        self.sessions.pop(session_id, None)
        self.closed_states.pop(session_id, None)
        self.fallback.end_session(session_id)

    def close(self):
        self.fallback.close()


if __name__ == '__main__':
    cfn.cli({'': serve.override(model=cfn.Config(Hybrid),pipeline=droid_3cam)})
