"""Compact visual imitation controller. Queries use only language, three cameras and proprioception."""
from pathlib import Path
import zlib
import re
import numpy as np

from vision import grid


def text_vector(text):
    x = np.zeros(512, np.float32)
    if not isinstance(text,str) or not text.strip() or len(text)>512:
        return x
    terms = [w for w in re.findall(r'[a-z0-9]+',text.lower()) if w not in ('please','the','a','an')]
    for s in terms + [a+' '+b for a,b in zip(terms,terms[1:])]:
        key = zlib.crc32(s.encode())
        x[key%len(x)] += 1.0 if key & 0x10000 else -1.0
    return x / max(1.,float(np.linalg.norm(x)))


def features(images):
    if len(images)!=3:
        raise ValueError('three cameras required')
    return np.stack([grid(x) for x in images])


def profile(views):
    shape = views.shape[:-3]
    return np.rint(views.reshape(*shape,3,3,8,2,3).mean(axis=(-4,-2),dtype=np.float32)).astype(np.uint8)


def state_vector(obs):
    state = np.asarray(obs['state'], np.float32)
    if state.shape!=(8,) or not np.isfinite(state).all():
        raise ValueError('incomplete observation')
    return state


class Model:
    def __init__(self,path=None):
        if path is None:
            path=Path(__file__).with_name('skills.npz')
        with np.load(path,allow_pickle=False) as z:
            self.data={key:z[key] for key in z.files}
        data=self.data
        n=len(data['language'])
        if not (n>0 and data['language'].shape==(n,512) and data['initial'].shape==(n,3,9,16,3)
                and data['start'].shape==(n,8) and len(data['cuts'])==n+1 and data['cuts'][0]==0
                and np.min(np.diff(data['cuts']))>0 and data['cuts'][-1]==len(data['reference'])==len(data['drive'])
                and data["ends"].shape==(len(data["drive"]),) and all(np.isfinite(v).all() for v in data.values())):
            raise ValueError('invalid learned policy')
        usable=[]
        for a,b in zip(data['cuts'],data['cuts'][1:]):
            ends=data['ends'][a:b]
            if len(ends)!=len(data['drive'][a:b]) or np.min(ends-np.arange(b-a))<1 or np.max(ends-np.arange(b-a))>30 or ends[-1]!=b-a:
                raise ValueError('invalid chunk boundary')
            residual=data['drive'][a:b,:7]
            targets=data['reference'][a:b,:7]+residual
            usable.append(bool(np.max(abs(residual))<=.49 and np.max(abs(np.diff(targets,axis=0)),initial=0.)<=.53))
        self.usable=np.array(usable,dtype=bool)

    def start(self,obs):
        try:
            x=state_vector(obs)
            data=self.data
            language=text_vector(obs['task'])
            matching=np.flatnonzero(self.usable&(data['language']@language>.975)&
                                (np.max(abs(data['start'][:,:7]-x[:7]),axis=1)<.028)&
                                (abs(data['start'][:,7]-x[7])<.09))
            if not len(matching):return None
            v=features(obs['images']).astype(np.float32)
            ref=data['initial'][matching].astype(np.float32)
            errors=np.stack([abs(ref-v).mean((2,3,4)),abs(ref-v[[1,0,2]]).mean((2,3,4))],axis=1)
            mean=errors.mean(axis=2)
            side=np.argmin(mean,axis=1)
            chosen=errors[np.arange(len(side)),side]
            loss=chosen.mean(axis=1)
            ok=(loss<=3.2)&(chosen.max(axis=1)<=6.5)
            if not np.any(ok):return None
            # Prefer a shorter successful route when the initial views are indistinguishable.
            durations=np.diff(data['cuts'])[matching]
            cost=np.where(ok,loss+.5*durations/3600.,np.inf)
            pos=int(np.argmin(cost))
            return Tracker(data,int(matching[pos]),bool(side[pos]),str(obs['task']),float(loss[pos]))
        except (IndexError,ValueError,KeyError,TypeError,AttributeError):
            return None


class Tracker:
    def __init__(self,data,which,swap,task,distance):
        self.which=which
        self.distance=distance
        self.cursor=0
        self.swap=swap
        self.task=task
        self.disabled=False
        self.reason=''
        self.caution=0
        a,b=data['cuts'][which:which+2]
        i,j=data['views'][which:which+2]
        self.state=data['reference'][a:b]
        self.drive=data['drive'][a:b]
        self.ends=data["ends"][a:b]
        self.pictures=data['profiles'][i:j]
        self.gain=data['gain'][which]
        self.start=data['start'][which]
        self.stats=(0.,0.,0.)

    def end(self,reason):
        self.disabled=True
        self.reason=reason
        return None

    def step(self,obs):
        if self.disabled:return None
        if self.cursor>=len(self.state):return self.end('complete')
        try:
            x=state_vector(obs)
            if self.task!=obs['task']:return self.end('instruction')
            views=features(obs['images'])
        except (TypeError,ValueError,AttributeError,KeyError,IndexError):
            return self.end('missing')
        if self.swap:views=views[[1,0,2]]
        # Match the current stage to a local window in proprioception and visual space.
        nominal=self.cursor
        if nominal:
            anchors=np.arange(max(0,nominal-3),min(len(self.state),nominal+4))
            distances=np.abs(self.state[anchors]-x)
            obs_profile=profile(views).astype(np.int16)
            visual=abs(self.pictures[anchors//3].astype(np.int16)-obs_profile).mean((2,3,4))
            score=(distances[:,:7].mean(axis=1)+.025*distances[:,7]+.001*visual.mean(axis=1)
                  +.007*np.abs(anchors-nominal))
            chosen=int(np.argmin(score))
            phase=int(anchors[chosen])
            joint=float(distances[chosen,:7].max())
            jaw=float(distances[chosen,7])
            image=float(visual[chosen].mean())
            self.stats=joint,jaw,image
            if joint>.22 or image>27. or visual[chosen,:2].mean()>16.:
                return self.end('drift')
            self.caution=self.caution+1 if (joint>.105 or jaw>.43 or image>16.) else 0
            if self.caution>=2:return self.end('lost_alignment')
        else:
            phase=0
            if np.max(abs(self.start[:7]-x[:7]))>.04:return self.end('start')
        # A local affine controller cancels the estimated displacement, with a deadband for sensor noise.
        last=int(self.ends[nominal])
        if last-phase>30 or last<=phase:phase=nominal
        if last<=self.cursor:return self.end('no_progress')
        err=self.state[phase,:7]-x[:7]
        adjust=np.clip(np.sign(err)*np.maximum(abs(err)-.006,0)*self.gain,-.009,.009)
        actions=self.drive[phase:last].copy()
        actions[:,:7]+=self.state[phase:last,:7]
        actions[:,:7]+=np.exp(-np.arange(len(actions))[:,None]*.29)*adjust
        if (not np.isfinite(actions).all() or np.max(abs(actions[0,:7]-x[:7]))>.5 or
                (len(actions)>1 and np.max(abs(np.diff(actions[:,:7],axis=0)))>.55)):
            return self.end('step_bound')
        self.cursor=last
        return actions

