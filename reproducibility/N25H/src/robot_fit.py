import numpy as np
def check(b,s):
    if not b:raise ValueError(s)

def bounded(d,allow_first=True):
    f=d['drive'];z=f[:,:7]
    check(f.ndim==2 and f.shape[1]==8 and len(f)>=2 and np.isfinite(f).all() and np.isfinite(d['reference']).all(),'commands')
    if np.max(abs(z[1:]))>.49:return None
    if np.max(abs(z[0]))>.49:
        if not allow_first or np.max(abs(z[0]))>.68:return None
        f=f.copy()
        f[0,:7]=np.clip(z[0],-.45,.45)
        d=dict(d,drive=f)
    if np.max(abs(np.diff(d['reference'][:,:7]+d['drive'][:,:7],axis=0)))>.53:return None
    return d

def settling(source):
    first=int(source['idx'][0])
    if first<5 or first>32:return source
    state=source['state']
    if np.max(abs(state[:first,7]))>.022 or np.max(abs(state[:first,:7]-state[0,:7]))>.00002:return source
    hold=np.r_[state[0,:7].astype('d'),0.]
    return dict(source,idx=np.r_[2,source['idx']],command=np.vstack((hold,source['command'])))
