"""Fit reference tracking dynamics and regularized inverse controls from local demonstrations."""
import numpy as np
from pathlib import Path
from learned import text_vector, profile

def schedule(events,n,dt):
    """Build short action segments at natural settling points using the sensor sampling rate."""
    if not (len(events)>=2 and 1<=events[0]<events[-1]<n and np.all(np.diff(events)>0) and .065<dt<.0675):
        raise ValueError('invalid clock or action support')
    stride=int(1/(15*dt)>1.002)
    # The next observation arrives before the new target. Reserve one settling sample for perception.
    dividers=np.r_[events[0],events[1:][np.diff(events)>=3],n+1]
    out=[];past=[];stops=[]
    for a,b in zip(dividers,dividers[1:]):
        first=int(a)
        while first<min(n,b-1):
            span=int(b-first-1)
            if span>30+stride:
                span=min(30+stride,(span+1)//2)
            chunk=[first]+list(range(first+1+stride,first+span))
            prior=[first-2 if out else first-1]+[t-1 for t in chunk[1:]]
            out.extend(chunk);past.extend(prior);stops.extend([len(out)]*len(chunk))
            first+=span+1
    return tuple(np.array(x,dtype=np.int32) for x in (past,out,stops))

def fit_episode(source,task):
    state=np.asarray(source['state'],np.float32)
    control=np.asarray(source['command'],np.float64)
    events=source['idx']
    if (state.shape[1]!=8 or len(events)<2 or control.shape!=(len(events),8)
        or int(events[0])<1 or events[-1]>=len(state) or np.any(np.diff(events)<1)
        or not np.isfinite(state).all() or not np.isfinite(control).all()):raise ValueError('bad demo')
    dt=np.median(np.diff(source['times']))*1e-9 if 'times' in source else 1/15.
    before,t,ends=schedule(events,len(state),dt)
    seen=np.searchsorted(events,t,side='right')-1
    target=control[seen].copy()
    target[:,7]=np.clip(target[:,7],0.,1.)
    x=state[before]
    delta=target[:,:7]-x[:,:7]
    velocity=state[t,:7]-state[t-1,:7]
    rate=(delta*velocity).sum(0)/(.0001+(delta*delta).sum(0))
    gain=np.clip(.11*(1-rate),.025,.105)
    # Preserve the local inverse-control residual at native precision across contact changes.
    z=delta.copy()
    drive=np.column_stack((z,target[:,7]))
    learned=profile(source['images'][before[::3]//3])
    if not np.array_equal(source['samples'],np.arange(0,len(state),3)):raise ValueError('video index')
    return dict(language=text_vector(task),initial=source['initial'],start=state[0],reference=x,drive=drive,
                profiles=learned,gain=gain,ends=ends,ticks=t,observed=before)

def bundle(items,dest):
    if not items:raise ValueError('no skills')
    keys=('language','initial','start','gain')
    arrays={key:np.stack([r[key] for r in items]) for key in keys}
    for key in ('reference','drive','profiles','ends'):
        arrays[key]=np.concatenate([r[key] for r in items],axis=0)
    for offsets,key in [('cuts','reference'),('views','profiles')]:
        arrays[offsets]=np.cumsum([0]+[len(r[key]) for r in items]).astype(np.int32)
    np.savez_compressed(dest,**arrays)
    return arrays
