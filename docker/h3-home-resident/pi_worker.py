"""Serve one warmed OpenPI policy on the container's loopback interface."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from io import BytesIO
import traceback

import jax
import numpy as np
from openpi.policies import policy_config
from openpi.training import config

if jax.default_backend() != 'gpu':
    raise RuntimeError('OpenPI requires a CUDA device')

cfg = config.get_config('pi05_droid_jointpos')
policy = policy_config.create_trained_policy(cfg, '/opt/pi05/0')
example = policy_config.make_example_observation(cfg)
policy.infer(example)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        self.send_response(200)
        self.end_headers()

    def do_POST(self):
        try:
            with np.load(BytesIO(self.rfile.read(int(self.headers['Content-Length'])))) as data:
                result = policy.infer({
                    'observation/exterior_image_1_left': data['exterior'],
                    'observation/wrist_image_left': data['wrist'],
                    'observation/joint_position': data['state'][:7],
                    'observation/gripper_position': data['state'][7:],
                    'prompt': str(data['task']),
                })['actions']
            if result.ndim != 2 or result.shape[1] != 8 or not np.isfinite(result).all():
                raise ValueError(f'Invalid π0.5 actions: {result.shape}')
            payload = BytesIO()
            np.save(payload, result)
            self.send_response(200)
            self.end_headers()
            self.wfile.write(payload.getvalue())
        except Exception:
            traceback.print_exc()
            self.send_error(500)


HTTPServer(('127.0.0.1', 8211), Handler).serve_forever()
