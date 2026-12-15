"""Experimental common exposure correction at admission. No mutation of images or actions."""
from pathlib import Path
import numpy as np
from learned import Model, features, state_vector, text_vector

def estimate_bias(templates,query):
    t=templates.astype(np.int16)
    x=query.astype(np.int16)
    diff=np.stack((t-x,t-x[[1,0,2]]),axis=1)
    if not len(diff):return 0
    i,j=np.unravel_index(np.abs(diff).mean((2,3,4,5)).argmin(),(len(t),2))
    d=diff[i,j]
    offset=int(np.rint(np.median(d[:2])))
    if abs(offset) not in (2,3):return 0
    centers=np.median(d,axis=(1,2))
    if np.max(np.abs(centers[:2]-offset))>1:return 0
    if np.sign(offset)*np.median(centers[2])<.5 or abs(np.median(centers[2])-offset)>3:return 0
    if np.min(np.mean(np.abs(d[:2]-offset)<=1,axis=(1,2,3)))<.56:return 0
    return offset

class Balanced(Model):
    def start(self,obs):
        try:
            x=state_vector(obs)
            d=self.data
            v=text_vector(obs['task'])
            matches=(self.usable & (d['language'] @ v>.975) &
                (np.max(np.abs(d['start'][:,:7]-x[:7]),axis=1)<.028) &
                (abs(d['start'][:,7]-x[7])<.09))
            if not np.any(matches):return None
            g=features(obs['images'])
            offset=estimate_bias(d['initial'][matches],g)
            if offset:
                g=np.clip(g.astype(np.int16)+offset,0,255).astype(np.uint8)
            return super().start(dict(obs,images=list(g)))
        except (IndexError,ValueError,KeyError,TypeError,AttributeError):
            return None
from skill_queue import Skills


def pool(frame):
    if frame.ndim!=3 or frame.shape[-1]!=3 or frame.dtype!=np.uint8:raise ValueError('RGB')
    a,b=frame.shape[:2]
    h,w=a//36,b//64
    if min(h,w)<1:raise ValueError('resolution')
    pixels=frame[:h*36,:w*64].reshape(36,h,64,w,3)
    return np.rint(pixels.sum(axis=1,dtype=np.float32).sum(axis=2,dtype=np.float32)/(h*w)).astype(np.uint8)

def align_views(p,flip):
    if p.shape[0]!=3:raise ValueError('views')
    return p[[1,0,2]] if flip else p

EXTERIOR_LIMIT=52
WRIST_LIMIT=32
def aligned(reference,query):
    if (reference.shape!=(3,36,64,3) or query.shape!=reference.shape or
            reference.dtype!=np.uint8 or query.dtype!=np.uint8):
        return False
    error=np.abs(reference.astype(np.int16)-query.astype(np.int16)).sum(-1,dtype=np.int16).reshape(3,-1)
    exterior=np.partition(error[:2],-12,axis=1)[:,-12:].sum(axis=1)
    wrist=np.partition(error[2],-24)[-24:].sum()
    return bool(exterior.max()<=EXTERIOR_LIMIT*36 and wrist<=WRIST_LIMIT*72)

class Confirmed(Balanced):
    def __init__(self,path):
        super().__init__(path)
        self.regions=self.data['regions']
        if self.regions.shape!=(len(self.usable),3,36,64,3) or self.regions.dtype!=np.uint8:raise ValueError('controller alignment')
    def start(self,obs):
        tracker=super().start(obs)
        if tracker is None:return None
        try:
            samples=np.stack([pool(x) for x in obs['images']])
            q=align_views(samples,tracker.swap)
            return tracker if aligned(self.regions[tracker.which],q) else None
        except (ValueError,TypeError,KeyError,IndexError,AttributeError):
            return None



class Layered:
    def __init__(self, extension, prior):
        self.extension = extension
        self.prior = prior

    def start(self, obs):
        controller = self.extension.start(obs)
        if controller is not None:
            return controller
        return self.prior.start(obs)


def partition(role,count):
    if (role.dtype!=np.uint8 or role.shape!=(count,) or not np.any(role==0) or np.any(role>2)):
        raise ValueError('Invalid expert groups')
    return [role==k for k in (0,1,2)]


"""Only calibrated controllers can yield to the existing visual policy after a gripper mismatch."""
import numpy as np

def classify(value,centers):
    held,empty=centers
    gap=empty-held
    if not np.isfinite(value):return 0
    if abs(value-held)<=.30*gap:return 1
    if abs(value-empty)<=.30*gap:return -1
    return 0

def branch(tracker,measured,centers):
    i=tracker.cursor
    if tracker.disabled or i<5 or i>=len(tracker.state):return 0
    if np.min(tracker.drive[i-4:i,7])<.90:return 0
    window=tracker.state[i-4:i+1,7]
    if np.ptp(window)>.020:return 0
    expected=classify(float(np.median(window)),centers)
    actual=classify(measured,centers)
    return actual if expected*actual==-1 else 0

class Monitor:
    def __init__(self,tracker,centers):
        self.core=tracker
        self.centers=centers
        self.early=False
    def __getattr__(self,key):
        return getattr(self.core,key)
    def step(self,obs):
        try:
            state=np.asarray(obs['state'],np.float32)
            if state.shape!=(8,)or not np.isfinite(state).all():raise ValueError('state')
            mismatch=branch(self.core,float(state[7]),self.centers)
        except (IndexError,KeyError,ValueError,TypeError):
            mismatch=0
        if mismatch==-1:
            return self.core.end('missed_grip')
        if mismatch==1 and self.early:
            return self.core.end('early_grip')
        self.early=mismatch==1
        return self.core.step(obs)

def wrap(tracker,params):
    if tracker is None:return None
    row=params[tracker.which]
    if not np.any(row):return tracker
    if row.shape!=(2,)or not (.5<row[0]<row[1]<=1. and .05<row[1]-row[0]<.2):raise ValueError('invalid grip bands')
    return Monitor(tracker,row)

class ContactPolicy:
    def __init__(self,actor,params):
        self.actor=actor
        self.params=params
    def start(self,obs):
        return wrap(self.actor.start(obs),self.params)



def masks(group,other):
    initial,added,transfer=partition(group,len(group))
    if (other.dtype!=np.uint8 or other.shape!=group.shape or
        np.any(other>1) or not np.any(other) or np.any((other==1)&~added)):
        raise ValueError('Invalid lighting group')
    return initial,added&(other==0),transfer,other==1


"""Use a bounded per-camera brightness adjustment for the initial skill comparison only."""
import numpy as np
from learned import Model,Tracker,state_vector,text_vector


def reshape_coarse(a):
    return np.rint(a.reshape(3,9,4,16,4,3).mean((2,4))).astype('uint8')

def reexpose(reference,query):
    if (reference.shape!=(3,36,64,3) or reference.shape!=query.shape or
        reference.dtype!=np.uint8 or query.dtype!=np.uint8):
        return None
    diff=reference.astype(np.int16)-query
    offset=np.rint(np.median(diff,axis=(1,2,3))).astype(np.int16)
    centers=np.median(diff,axis=(1,2))
    if np.abs(offset).max()>13 or np.abs(centers-offset[:,None]).max()>2:
        return None
    if np.mean(np.abs(diff-offset[:,None,None,None])<=7,axis=(1,2,3)).min()<.72:
        return None
    normalized=np.clip(query.astype(np.int16)+offset[:,None,None,None],0,255).astype(np.uint8)
    return normalized,tuple(map(int,offset))

def quality(reference,query):
    fit=reexpose(reference,query)
    if fit is None:return None
    compared,shift=fit
    if not aligned(reference,compared):return None
    features_a=reshape_coarse(reference)
    features_b=reshape_coarse(compared)
    loss=np.abs(features_a.astype(np.int16)-features_b).mean((1,2,3))
    if loss.mean()>3.2 or loss.max()>6.5:return None
    return float(loss.mean()),shift

class CameraModel(Model):
    def start(self,obs):
        try:
            x=state_vector(obs)
            d=self.data
            candidates=np.flatnonzero(self.usable&(d['language']@text_vector(obs['task'])>.975)&
                (np.max(abs(d['start'][:,:7]-x[:7]),axis=1)<.028)&
                (abs(d['start'][:,7]-x[7])<.09))
            if not len(candidates) or len(obs['images'])!=3:return None
            v=np.stack([pool(im) for im in obs['images']])
            matches=[]
            for j in candidates:
                for switch,query in enumerate((v,v[[1,0,2]])):
                    q=quality(d['regions'][j],query)
                    if q is None:continue
                    loss,shift=q
                    strength=loss+.5*float(d['cuts'][j+1]-d['cuts'][j])/3600.+.03*max(map(abs,shift))
                    matches.append((strength,int(j),bool(switch),loss))
            if not matches:return None
            _,j,switch,loss=min(matches)
            return Tracker(d,j,switch,str(obs['task']),loss)
        except (IndexError,ValueError,KeyError,TypeError,AttributeError):
            return None



"""Sparse contrast between foreground structures in similar scenes."""
import numpy as np

def describe_views(images):
    if len(images)!=3:raise ValueError('camera count')
    out=[]
    for im in images:
        if im.ndim!=3 or im.shape[2]!=3 or im.dtype!=np.uint8:
            raise ValueError('RGB')
        h,w=im.shape[:2]
        if not h or not w or h%180 or w%320:raise ValueError('resolution')
        s=im.reshape(180,h//180,320,w//320,3)
        out.append(np.rint(s.mean((1,3),dtype=np.float32)))
    return np.stack(out)
def residuals(x):
    g=x.reshape(3,36,5,64,5,3)
    return (g-g.mean((2,4),keepdims=True)).reshape(x.shape)
def foreground_margin(x,idx,weights,bias):
    value=float(residuals(x).ravel()[idx]@weights)+bias
    if not np.isfinite(value):raise ValueError('non-finite')
    return value
class ForegroundModel(CameraModel):
    def start(self,obs):
        active=super().start(obs)
        if active is None:return None
        try:
            j=active.which
            code=int(self.data['focus'][j])
            if code==0:return active
            im=obs['images']
            if active.swap:im=[im[1],im[0],im[2]]
            z=describe_views(im)
            d=self.data
            n=code-1
            gap=foreground_margin(z,d['feature_idx'][n],d['feature_coef'][n],float(d['feature_bias'][n]))
            return active if gap>=.20 else None
        except (AttributeError,ValueError,TypeError,IndexError,KeyError):
            return None



def check_focus(z,lighting):
 mode=z['focus'];n=int(mode.max());x=z['feature_idx'];w=z['feature_coef'];b=z['feature_bias']
 a=np.array(lighting)
 if (mode.dtype!=np.uint8 or mode.shape!=a.shape or n<1 or np.any(mode[a==0]) or
     not np.array_equal(np.sort(mode[mode>0]),np.arange(1,n+1))):return False
 return bool(x.shape==w.shape==(n,64)and b.shape==(n,)and x.dtype==np.int32 and x.min()>=2*180*320*3 and x.max()<3*180*320*3
      and np.isfinite(w).all()and np.isfinite(b).all()and all(len(set(r))==64 for r in x))


"""Require matching geometry under mild relighting before starting a standard RoboLab skill."""
import numpy as np
from learned import Model,Tracker,state_vector,text_vector


def gradient_error(reference,query):
    def gradients(x):
        y=x.astype(np.float32).mean(axis=-1)
        return np.stack((np.diff(y,axis=-1)[:,:-1,:],np.diff(y,axis=-2)[:,:,:-1]),axis=-1)
    a=gradients(reference)
    b=gradients(query)
    reduce=(1,2,3)
    return np.sqrt(((a-b)**2).mean(reduce)/((a*a).mean(reduce)+(b*b).mean(reduce)+.5))

def admit(reference,query):
    if (reference.shape!=(3,36,64,3) or query.shape!=reference.shape or
        reference.dtype!=np.uint8 or query.dtype!=np.uint8):
        return None
    distance=np.abs(reference.astype(np.int16)-query).mean((1,2,3))
    if distance.mean()>11. or distance.max()>22.:return None
    edge=gradient_error(reference,query)
    if edge.mean()>.19 or edge.max()>.3:return None
    return float(edge.mean()+.005*distance.mean())

class ContrastModel(Model):
    def start(self,obs):
        try:
            x=state_vector(obs)
            data=self.data
            matches=np.flatnonzero(self.usable&(data['language']@text_vector(obs['task'])>.975)&
                (np.max(np.abs(data['start'][:,:7]-x[:7]),axis=1)<.028)&
                (np.abs(data['start'][:,7]-x[7])<.09))
            if not len(matches) or len(obs['images'])!=3:return None
            v=np.stack([pool(im) for im in obs['images']])
            costs=[]
            for j in matches:
                reference=data['regions'][j]
                for swap,q in enumerate((v,v[[1,0,2]])):
                    loss=admit(reference,q)
                    if loss is not None:
                        cost=loss+.00001*float(data['cuts'][j+1]-data['cuts'][j])
                        costs.append((cost,int(j),bool(swap),loss))
            if not costs:return None
            _,i,swap,loss=min(costs)
            return Tracker(data,i,swap,str(obs['task']),loss)
        except (IndexError,ValueError,KeyError,TypeError,AttributeError):
            return None


def proximity(a,b):
 if a.shape!=(3,36,64,3)or b.shape!=a.shape or a.dtype!=np.uint8 or b.dtype!=np.uint8:return None
 distance=np.abs(a.astype(np.int16)-b).mean((1,2,3))
 if distance.max()>21 or distance.mean()>16:return None
 edge=gradient_error(a,b)
 if edge.mean()>.164 or edge.max()>.26 or edge[2]>.135:return None
 return float(edge.mean()+.005*distance.mean())

def vote(x,k,w,f):
 return float(np.asarray(x).ravel()[k]@w+f)

def contrast_ok(x,yes):
 for k,w,f in yes:
  m=vote(x,k,w,f)
  if not np.isfinite(m) or m<.25:return False
 return True

def signature(w):
 if w.ndim!=4 or w.shape!=(3,180,320,3) or not np.isfinite(w).all():raise ValueError("resolution")
 v=w.astype(np.float32).reshape(3,36,5,64,5,3)
 bg=v.mean((2,4),keepdims=True)
 hp=(v-bg).reshape(w.shape)
 color=w-w.mean(axis=3,keepdims=True)
 return np.concatenate([hp.ravel(),color.ravel()])

def good_lab(d,g):
 a=d['lab_gate'];span=d['lab_span'];k=d['lab_features'];w=d['lab_weight'];b=d['lab_bias']
 if a.dtype!=np.uint8 or a.shape!=g.shape or not np.any(a) or np.any(a>1) or np.any(a>g):return False
 if span.shape!=(len(a)+1,) or span.dtype!=np.int32 or span[0]!=0 or np.any(np.diff(span)<0) or np.any(np.diff(span)[a==0]):return False
 n=int(span[-1])
 if n<0 or k.shape!=w.shape or k.shape!=(n,64)or b.shape!=(n,):return False
 if k.dtype!=np.int32 or np.any(k<0) or np.any(k>=2*3*180*320*3) or any(len(set(v))<64 for v in k):return False
 return all(np.isfinite(x).all()for x in (w,b))

def select_pose(ref,query):
 costs=[]
 for rev,y in enumerate((query,query[[1,0,2]])):
  loss=proximity(ref,y)
  if loss is not None:costs.append((loss,rev))
 if not costs:return None
 loss,r=min(costs)
 return bool(r),loss

class LabCamera(ForegroundModel):
    def __init__(self,path):
        super().__init__(path)
        d=self.data
        if not good_lab(d,d['lighting']):raise ValueError('Lab parameter dimensions')
        from copy import copy
        self.legacy=copy(self)
        self.legacy.usable=(d['lighting']==1)&(d['lab_gate']==0)
    def start(self,obs):
        try:
            d=self.data
            x=state_vector(obs)
            candidates=np.flatnonzero(self.usable & (d['lab_gate']==1) & (d['language']@text_vector(obs['task'])>.975) &
              (np.max(abs(d['start'][:,:7]-x[:7]),axis=1)<.028)&(abs(d['start'][:,7]-x[7])<.09))
            previous=ForegroundModel.start(self.legacy,obs)
            if previous is not None or len(candidates)==0:return previous
            if len(candidates)!=1 or len(obs['images'])!=3:return None
            j=int(candidates[0])
            pixels=obs['images']
            best=select_pose(d['regions'][j],np.stack([pool(im)for im in pixels]))
            if best is None:return None
            turned,loss=best
            a,b=d['lab_span'][j:j+2]
            if b>a:
                if turned:pixels=[pixels[1],pixels[0],pixels[2]]
                q=signature(describe_views(pixels))
                if not contrast_ok(q,zip(d['lab_features'][a:b],d['lab_weight'][a:b],d['lab_bias'][a:b],strict=True)):return None
            return Tracker(d,j,turned,str(obs['task']),loss)
        except (IndexError,ValueError,KeyError,TypeError,AttributeError):
            return None


def samples(im,steps,shape):
 H,W=shape
 h,w=im.shape[:2]
 if h%H or w%W:raise ValueError('unaligned dimensions')
 # Shared integral image. Limit rounding to the final pooled measurement.
 pad=int(np.max(np.abs(steps)))
 # Pre-aggregate tiles exactly when all candidate translations share a common step.
 g=int(np.gcd.reduce(np.r_[np.abs(steps.ravel()),h//H,w//W]))
 lum=im[:,:,0].astype(np.int32);lum+=im[:,:,1];lum+=im[:,:,2]
 z=np.pad(lum,pad,mode='edge')
 if g>1:
  z=z.reshape(z.shape[0]//g,g,z.shape[1]//g,g).sum((1,3),dtype=np.int32)
 dtype=np.int32 if (h+2*pad)*(w+2*pad)*765 < 2**31 else np.int64
 sat=np.pad(np.cumsum(np.cumsum(z,axis=1,dtype=dtype),axis=0),((1,0),(1,0)))
 dy=h//H;dx=w//W
 top=pad+np.arange(H+1)[None,:]*dy-steps[:,:1]
 left=pad+np.arange(W+1)[None,:]*dx-steps[:,1:2]
 scan=sat[(top//g)[:,:,None],(left//g)[:,None,:]]
 return ((scan[:,1:,1:]-scan[:,:-1,1:])-(scan[:,1:,:-1]-scan[:,:-1,:-1])).astype('f')/(3*dx*dy)

def fit_offset(ref,im):
 if im.dtype!=np.uint8 or im.ndim!=3 or im.shape[2]!=3 or ref.shape!=(36,64,3) or ref.dtype!=np.uint8:return None
 h,w=im.shape[:2]
 if h%36 or w%64 or min(h//36,w//64)<10 or max(h,w)>2048:return None
 step=max(1,int(round(min(h/36,w/64)/10)))
 offsets=np.array([(y*step,x*step)for y in range(-4,5)for x in range(-4,5)])
 b=samples(im,offsets,(36,64))
 a=ref.mean(axis=2,dtype='f')
 g=np.stack([np.diff(a,axis=-1)[:-1],np.diff(a,axis=-2)[:,:-1]],axis=-1)
 q=np.stack([np.diff(b,axis=-1)[:,:-1,:],np.diff(b,axis=-2)[:,:,:-1]],axis=-1)
 diffuse=((q-g)**2).sum(-1)
 scale=(q*q+g*g).sum(-1)
 # Determine spatial consistency independently on checkerboard sets of 8x8 cells.
 yy,xx=np.indices(g.shape[:2])
 errs=[]
 for m in (0,1):
  mask=((yy//8+xx//8)%2==m)
  e=np.sqrt(diffuse[:,mask].mean(1)/(scale[:,mask].mean(1)+.5))
  errs.append(e)
 total=(errs[0]+errs[1])*.5
 i=int(np.argmin(total+.002*np.linalg.norm(offsets,axis=1)/step))
 motion=offsets[i]
 if total[i]>.255 or max(x[i]for x in errs)>.325:return None
 if any(np.max(abs(offsets[int(np.argmin(z))]-motion))>step for z in errs):return None
 if np.any(motion) and total[i]>=total[40]*.90:return None
 return tuple(map(int,motion))

def apply(im,d):
 if d==(0,0):return im
 h,w=im.shape[:2]
 a,b=d
 x=np.empty_like(im)
 x[max(a,0):min(h,h+a),max(b,0):min(w,w+b)]=im[max(-a,0):min(h,h-a),max(-b,0):min(w,w-b)]
 if b>0:x[:,:b]=x[:,b:b+1]
 if b<0:x[:,w+b:]=x[:,w+b-1:w+b]
 if a>0:x[:a]=x[a:a+1]
 if a<0:x[h+a:]=x[h+a-1:h+a]
 return x

def near(ref,z):
 if ref.shape!=z.shape or ref.shape!=(3,36,64,3) or ref.dtype!=np.uint8 or z.dtype!=np.uint8:return False
 d=np.abs(ref.astype(np.int16)-z).mean((1,2,3))
 if d[2]>21 or d.mean()>19 or max(d)>25:return False
 return bool(gradient_error(ref[2:],z[2:])[0]<=.135)

def calibrate(p,images):
 x=np.stack([pool(im)for im in images])
 if not near(p,x)and not near(p,x[[1,0,2]]):return None
 proposals=[]
 for rev in (False,True):
  ix=(1,0) if rev else (0,1)
  a=fit_offset(p[0],images[ix[0]])
  if a is None:continue
  b=fit_offset(p[1],images[ix[1]])
  if b is None or a==b==(0,0):continue
  aligned=[apply(images[ix[0]],a),apply(images[ix[1]],b),images[2]]
  q=np.stack([pool(y)for y in aligned])
  candidate=select_pose(p,q)
  if candidate is None or candidate[0]:continue
  proposals.append((candidate[1],rev,aligned,a,b))
 if len(proposals)!=1:return None
 return proposals[0]

class SteadyLab(LabCamera):
    def start(self,obs):
        primary=super().start(obs)
        if primary is not None:return primary
        try:
            d=self.data
            x=state_vector(obs);images=obs['images']
            candidates=np.flatnonzero(self.usable & (d['lab_gate']==1)&(d['language']@text_vector(obs['task'])>.975)&
              (np.max(abs(d['start'][:,:7]-x[:7]),axis=1)<.028)&(abs(d['start'][:,7]-x[7])<.09))
            if len(candidates)!=1 or len(images)!=3 or any(f.shape!=(720,1280,3) or f.dtype!=np.uint8 for f in images):return None
            j=int(candidates[0])
            proposal=calibrate(d['regions'][j],images)
            if proposal is None:return None
            cost,turned,new,left,right=proposal
            trial=super().start(dict(obs,images=new))
            if trial is None or trial.which!=j or trial.swap:return None
            trial.swap=turned
            return trial
        except (TypeError,ValueError,IndexError,KeyError,AttributeError,OverflowError):
            return None


class IfUnclaimed:
    def __init__(self,extension,prior,defer):
        self.extension=extension
        self.prior=prior
        self.defer=defer
    def start(self,obs):
        selected=self.extension.start(obs)
        if selected is None:return self.prior.start(obs)
        if self.defer[selected.which]:
            seen=self.prior.start(obs)
            if seen is not None:return seen
        return selected


def policy(path):
    # Preserve the original priority before trying newly learned experts on the remaining observations.
    first = Confirmed(path)
    if not first.usable.all():
        raise ValueError('Invalid control weights')
    initial, added, transfer, special = masks(first.data['group'],first.data['lighting'])
    first.usable = initial
    actor = first
    if np.any(added):
        from copy import copy
        second = copy(first)
        second.usable = added
        actor = Layered(actor,second)
    if np.any(transfer):
        third = ContrastModel(path)
        third.usable = transfer
        keep=first.data['retain']
        if keep.shape!=transfer.shape or keep.dtype!=np.uint8 or not keep.any() or np.any(keep>1) or np.any((keep==1)&~transfer):
            raise ValueError('Prior standard mask')
        prior_visual=Model(path)
        prior_visual.usable=keep==1
        third=Layered(prior_visual,third)
        actor = Layered(actor,third)
    if not check_focus(first.data,first.data['lighting']):raise ValueError('Invalid foreground classifier')
    reserve=SteadyLab(path)
    reserve.usable=special
    defer=first.data['defer']
    if defer.shape!=special.shape or defer.dtype!=np.uint8 or np.any(defer>1) or np.any((defer==1)&~special) or int(defer.sum())!=0:raise ValueError('Invalid expert assignment')
    actor=IfUnclaimed(reserve,actor,defer)
    centers=first.data['grip_centers']
    if centers.shape!=(len(first.usable),2):raise ValueError('calibration size')
    return ContactPolicy(actor,centers)


def controllers():
    extension = policy(Path(__file__).with_name('extensions.npz'))
    combined = Skills(Layered(extension,Model()))
    extra = Skills(extension)
    extra.lock = combined.lock
    return combined,extra
