import numpy as np
def order(r):return (-r['cross']/r['available'],r['cost']+.00002*r['steps'],r['steps'],r['name'])

def separator(pos,neg,n):
 # Use a conservative lower bound on the feature gap across training frames.
 a=np.asarray(pos,dtype='f').reshape(len(pos),-1);b=np.asarray(neg,dtype='f').reshape(len(neg),-1)
 if min(a.shape[0],b.shape[0])<1 or a.shape[1]!=b.shape[1] or a.shape[1]<n:return None
 mid=a.mean(0);other=b.mean(0)
 d=mid-other
 score=np.abs(d)-np.ptp(a,axis=0)-np.ptp(b,axis=0)
 k=np.argsort(-score,kind='stable')[:n].astype('int32')
 if not np.isfinite(score[k]).all() or score[k].mean()<18:return None
 delta=d[k].astype('d')
 w=2*delta/(delta@delta)
 f=-float(w@((mid[k]+other[k])/2))
 if (a[:,k]@w+f).min()<.55 or (b[:,k]@w+f).max()>-.55:return None
 return k,w,f

def passes(r):
 return all(not r[k] for k in ('bad','same','mixed','seen','unsupported','actual')) and bool(r['allowed']) and r['cross']>=2 and r['stable']==5
