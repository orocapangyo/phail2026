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

