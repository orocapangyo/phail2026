"""Run the team-best policy and a permanently resident OpenPI expert."""
import asyncio
import io
import logging
import os
import subprocess
import time
from urllib.error import URLError
from urllib.request import urlopen

import configuronic as cfn
import numpy as np

from positronic import keys
from positronic.offboard.server import serve
from positronic.offboard.spec import Model
from positronic.policy.codecs import ACTION, ResizeMode, TransformImages
from positronic.vendors.molmoact2.server import droid_3cam
from session_routes import SessionRoutes
from skill_queue import Skills
from team_hybrid import Hybrid as TeamHybrid, use_bot


class PiWorker:
    def __init__(self, process):
        self.process = process
        self.bound = TransformImages(224, 224, mode=ResizeMode.BOUND)
        self.pad = TransformImages(224, 224, mode=ResizeMode.PAD)

    @classmethod
    def start(cls):
        env = dict(os.environ, OPENPI_DATA_HOME='/opt/positronic/openpi-data',
                   XLA_PYTHON_CLIENT_PREALLOCATE='false', XLA_PYTHON_CLIENT_ALLOCATOR='platform')
        worker = cls(subprocess.Popen(['/.venv/bin/python', '-u', '/opt/molmobot/pi_worker.py'], env=env))
        try:
            while worker.process.poll() is None:
                try:
                    with urlopen('http://127.0.0.1:8211/', timeout=1):
                        return worker
                except URLError:
                    time.sleep(0.5)
            raise RuntimeError(f'OpenPI worker exited during warmup: {worker.process.returncode}')
        except BaseException:
            worker.close()
            raise

    def __call__(self, obs):
        exterior, wrist = [self.pad.transform_frame(self.bound.transform_frame(image))
                           for image in (obs['images'][0], obs['images'][-1])]
        data = io.BytesIO()
        np.savez(data, exterior=exterior, wrist=wrist, state=obs['state'], task=obs['task'])
        with urlopen('http://127.0.0.1:8211/', data=data.getvalue(), timeout=14) as response:
            actions = np.load(io.BytesIO(response.read()), allow_pickle=False)
        actions[:, 7] = actions[:, 7] > 0.5
        return [{ACTION: action} for action in actions]

    def close(self):
        if self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()


class HomeResident(Model):
    def __init__(self, team, pi):
        self.team = team
        self.pi = pi
        self.skills = Skills()
        self.routes = SessionRoutes(use_bot)
        self.locks = {expert: asyncio.Lock() for expert in ('molmoact2', 'molmobot', 'pi05')}
        if os.environ.get('H3_SHARE_WORKERS') == '1':
            self.locks['pi05'] = self.locks['molmobot']

    def request_lock(self, session_id, raw_obs):
        route = self.routes.select(session_id, raw_obs.get(keys.JOINTS), raw_obs.get(keys.TASK, ''))
        if route=='molmoact2' and self.skills.admit(session_id,raw_obs):
            return self.skills.lock
        return self.locks[route]

    def __call__(self, obs, *, session_id):
        # Direct model calls have the same contract as the unmodified DROID codec:
        # state is the seven joints followed by gripper. Wire calls were bound at admission.
        route = self.routes.select(session_id, obs['state'][:-1], obs['task'])
        if route=='molmoact2':
            actions=self.skills.infer(session_id,obs)
            if actions is not None:
                return [{ACTION:a} for a in actions]
        if route == 'pi05':
            return self.pi(obs)
        chunk = self.team(obs, session_id=session_id, use_molmobot=route == 'molmobot')
        return self.skills.preserve_dtype(session_id, chunk, ACTION) if route=='molmoact2' else chunk

    def end_session(self, session_id):
        try:
            self.team.end_session(session_id)
        finally:
            self.skills.clear(session_id)
            self.routes.end(session_id)

    def close(self):
        try:
            self.pi.close()
        finally:
            self.team.close()


def load_residents():
    team = TeamHybrid()
    try:
        if any(p.device.type != 'cuda' for p in team.fallback._model.parameters()):
            raise RuntimeError('MolmoAct2 has parameters outside its team-best GPU layout')
        pi = PiWorker.start()
    except BaseException:
        team.close()
        raise
    logging.info('ready experts=molmobot,molmoact2,pi05')
    return HomeResident(team, pi)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    cfn.cli({'': serve.override(model=cfn.Config(load_residents), pipeline=droid_3cam)})
