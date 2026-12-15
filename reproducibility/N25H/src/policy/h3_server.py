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
from extension import controllers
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


import numpy as np
from collections import deque
def intent(task):
    if not isinstance(task,str):return None
    s=' '.join(task.strip().lower().split()).removesuffix('.')
    if s=='put the yellow block in the cup':return 'lift'
    if s=='close the top drawer':return 'push'
    return None

def has_yellow(im):
    if not isinstance(im,np.ndarray) or im.dtype!=np.uint8 or im.ndim!=3 or im.shape[-1]!=3:return False
    h,w=im.shape[:2]
    if h<180 or w<320 or h%180 or w%320:return False
    x=im[::h//180,::w//320].astype(np.int16)
    r,g,b=np.moveaxis(x,2,0);v=np.minimum(r,g)
    sel=(v-b>45)&(v>70)&(np.abs(r-g)<75)
    if not 9<=sel.sum()<=2800:return False
    box=sel[1:,:-1]&sel[:-1,:-1]&sel[1:,1:]&sel[:-1,1:]
    return bool(box.sum()>=3)

class PickupWindow:
    def __init__(self,task):
        self.mode=intent(task)
        self.task=task
        self.history=deque(maxlen=7)
        self.origin=None
        self.peak=0.
        self.commands=0
        self.attempts=0
        self.stop=self.mode is None
    def state(self,obs):
        if not isinstance(obs,dict) or obs.get('task')!=self.task:return None
        x=np.asarray(obs.get('state'))
        if x.shape!=(8,)or x.dtype.kind not in 'fi' or not np.isfinite(x).all()or not -.04<=x[-1]<=1.04:return None
        return x
    def commit(self,obs,target):
        if self.stop:return
        x=self.state(obs)
        y=np.asarray(target)
        if (x is None or y.ndim!=1 or not 1<=len(y)<=30 or y.dtype.kind not in 'fi' or
            not np.isfinite(y).all()or y.max()>.25 or y.min()<-.15 or x[7]>.2):
            self.stop=True
            return
        q=x[:7].astype('d',copy=True)
        if self.origin is None:self.origin=q
        self.peak=max(self.peak,float(np.max(np.abs(self.origin-q))))
        self.history.append(q)
        self.commands+=len(y)
    def condition(self,obs):
        if self.stop or self.commands<150 or len(self.history)<7 or self.peak<.22:return ''
        x=self.state(obs)
        if x is None or x[7]>.2:return ''
        reach=np.ptp(np.stack([*self.history,x[:7]]),axis=0)
        if self.mode=='push':
            return 'check_push'if reach.max()<.16 and reach.mean()<.065 else ''
        if reach.max()>.185 or reach.mean()>.095:return ''
        im=obs.get('images',())
        if len(im)!=3 or not(has_yellow(im[0])and has_yellow(im[1])):return ''
        return 'recenter'

def within(state,proposal):
    x=np.asarray(state)
    u=np.asarray(proposal)
    if (x.shape!=(8,)or u.shape not in ((8,8),(15,8)) or x.dtype.kind not in 'if' or u.dtype.kind not in 'if'
        or not np.isfinite(x).all() or not np.isfinite(u).all()):return False
    if u[:,7].min()<-.15 or u[:,7].max()>1.15:return False
    change=np.diff(np.vstack((x,u))[:,:7],axis=0)
    return bool(np.max(np.abs(change))<.30)

def usable(state,proposal):
    if not within(state,proposal):return False
    return bool(-.04<=state[-1]<=.20 and np.asarray(proposal)[:,7].max()<=.25)

class WorkerPair:
    def __init__(self,primary,other):
        self.primary=primary
        self.other=other
    async def acquire(self):
        await self.primary.acquire()
        try:
            await self.other.acquire()
        except BaseException:
            self.primary.release()
            raise
        return True
    def release(self):
        self.other.release()
        self.primary.release()

def yellow_center(frame):
    if not has_yellow(frame):return None
    h,w=frame.shape[:2]
    r,g,b=np.moveaxis(frame[::h//180,::w//320].astype(np.int16),2,0)
    u,v=np.where((np.minimum(r,g)-b>45)&(np.minimum(r,g)>70)&(np.abs(r-g)<75))
    if not (12<=len(u)<=350 and 2<=np.ptp(u)<=21 and 2<=np.ptp(v)<=21):return None
    if len(u)<.35*(np.ptp(u)+1)*(np.ptp(v)+1):return None
    return float(v.mean()/320.),float(u.mean()/180.)

class ReturnToBlock(PickupWindow):
    def __init__(self,task):
        super().__init__(task)
        self.stop=self.mode!='lift'
        self.kind=None
        self.requested=False
    def remember(self,obs,commands):
        if self.stop:return
        data=np.asarray(commands)
        if data.shape!=(15,8)or data.dtype.kind!='f' or not np.isfinite(data).all():
            self.stop=True
            return
        self.kind=data.dtype
        self.commit(obs,data[:,7])
    def propose(self,obs):
        if self.stop or self.kind is None or self.condition(obs)!='recenter':return None
        images=obs['images']
        if len(images)!=3:return None
        a,b,w=images
        if not isinstance(w,np.ndarray) or w.dtype!=np.uint8 or w.shape!=a.shape or w.shape!=b.shape or has_yellow(w):return None
        first,second=yellow_center(a),yellow_center(b)
        if not first or not second or abs(first[1]-second[1])>.25:return None
        if first[0]>second[0]:
            a,b=b,a
            first,second=second,first
        if not (first[0]<.47 and second[0]>.53 and second[0]-first[0]>.12):return None
        self.stop=True
        self.requested=True
        return dict(obs,images=[a,b,w],task='Pick up the yellow cube and place it in the cup.')
    def convert(self,obs,proposal):
        if not self.requested:return None
        self.requested=False
        q=np.asarray(proposal)
        if q.shape!=(8,8)or not usable(obs['state'],q):return None
        out=q.astype(self.kind,copy=False)
        if not np.allclose(q,out,atol=1.e-6,rtol=0):return None
        return out

class HomeResident(Model):
    def __init__(self, team, pi):
        self.team = team
        self.pi = pi
        self.skills, self.extension = controllers()
        self.routes = SessionRoutes(use_bot)
        self.locks = {expert: asyncio.Lock() for expert in ('molmoact2', 'molmobot', 'pi05')}
        if os.environ.get('H3_SHARE_WORKERS') == '1':
            self.locks['pi05'] = self.locks['molmobot']

        self.approach = {}
        self.both = WorkerPair(self.locks['molmoact2'], self.locks['molmobot'])

    def request_lock(self, session_id, raw_obs):
        route = self.routes.select(session_id, raw_obs.get(keys.JOINTS), raw_obs.get(keys.TASK, ''))
        queue = self.skills if route == 'molmoact2' else self.extension
        if queue.admit(session_id, raw_obs):
            return queue.lock
        if route == 'molmoact2' and intent(raw_obs.get(keys.TASK)) == 'lift':
            return self.both
        return self.locks[route]

    def __call__(self, obs, *, session_id):
        # Direct model calls have the same contract as the unmodified DROID codec:
        # state is the seven joints followed by gripper. Wire calls were bound at admission.
        route = self.routes.select(session_id, obs['state'][:-1], obs['task'])
        queue = self.skills if route == 'molmoact2' else self.extension
        actions = queue.infer(session_id, obs)
        if actions is not None:
            return [{ACTION: action} for action in actions]
        pending = self.approach.get(session_id)
        if pending is not None and (route != 'molmoact2' or pending.task != obs['task']):
            pending.stop = True
        if route == 'pi05':
            chunk = self.pi(obs)
        else:
            if route == 'molmoact2' and session_id not in queue.engaged and intent(obs['task']) == 'lift':
                if pending is None:
                    pending = self.approach[session_id] = ReturnToBlock(obs['task'])
                trial = pending.propose(obs)
                if trial is not None:
                    try:
                        suggested = self.team(trial, session_id=session_id, use_molmobot=True)
                        values = pending.convert(obs, [record[ACTION] for record in suggested])
                    except (IndexError, KeyError, OSError, RuntimeError, TypeError, ValueError):
                        values = None
                    logging.info('session %s yellow_approach=%s', session_id, 'used' if values is not None else 'abstained')
                    if values is not None:
                        return [{ACTION: row} for row in values]
            chunk = self.team(obs, session_id=session_id, use_molmobot=route == 'molmobot')
            if pending is not None and not pending.stop:
                pending.remember(obs, [record[ACTION] for record in chunk])
        return queue.preserve_dtype(session_id, chunk, ACTION)

    def end_session(self, session_id):
        try:
            self.team.end_session(session_id)
        finally:
            self.approach.pop(session_id, None)
            self.skills.clear(session_id)
            self.extension.clear(session_id)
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
