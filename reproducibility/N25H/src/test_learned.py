import numpy as np
import unittest
import tempfile
from pathlib import Path
from learned import text_vector, features, Model, Tracker, profile
from fit import fit_episode, bundle
from vision import grid

def place(n=78):
    q=np.zeros((n,8),dtype=np.float32)
    q[:,:7]=[.01,-.25,-.05,-1.6,-.05,1.6,.09]
    q[:,0]+=.1*np.linspace(0,1,n)
    u=q.copy()
    u[:-1,:7]=q[1:,:7]
    u[:,7]=np.where(np.arange(n)>44,1,0)
    idx=np.r_[5:20,23:38,49:64,70:n]
    frames=np.zeros((3,9,16,3),np.uint8)
    frames[0]=44;frames[1]=150;frames[2]=82
    cams=np.stack([frames for i in range(0,n,3)])
    return dict(state=q,idx=idx,command=u[idx],samples=np.arange(0,n,3),initial=frames,images=cams)
def sample(r,i=0,text='Move the box to the left',rev=False):
    cam=r['initial']
    return {'task':text,'state':r['state'][i].copy(),'images':list(cam[[1,0,2]] if rev else cam)}
class Learned(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/'weights.npz'
        self.r=place();self.obs=sample(self.r)
        self.episode=fit_episode(self.r,self.obs['task'])
        bundle([self.episode],self.path)
        self.m=Model(self.path)
    def test_language(self):
        t=text_vector('Move the box to the left')
        np.testing.assert_allclose(t,text_vector('PLEASE MOVE the BOX to the left.'))
        for query in ('Move the box to the right','Move the mug to the left','Do not move the box to the left','put the box in the drawer','','Move the left to the box'):
            self.assertLess(float(t@text_vector(query)),.97)
    def test_camera(self):
        self.assertIsInstance(self.m.start(self.obs),Tracker)
        self.assertIsInstance(self.m.start(sample(self.r,rev=True)),Tracker)
        self.assertIsNone(self.m.start(sample(self.r,text='Move the box to the right')))
        obs=sample(self.r);obs['state'][0]=.44
        self.assertIsNone(self.m.start(obs))
        obs=sample(self.r);obs['images']=[img+12 for img in obs['images']]
        self.assertIsNone(self.m.start(obs))
    def test_closed_loop(self):
        tr=self.m.start(self.obs);a=tr.step(self.obs)
        self.assertEqual(a.shape[1],8)
        self.assertTrue(np.isfinite(a).all())
        self.assertLessEqual(len(a),24)
        self.assertEqual(tr.cursor,len(a))
        other=self.m.start(self.obs)
        other.step(self.obs)
        ref=sample(self.r,tr.cursor)
        shifted=sample(self.r,tr.cursor);shifted['state'][0]+=.06
        x=tr.step(ref);y=other.step(shifted)
        self.assertIsNotNone(y)
        self.assertTrue(y[0,0]<x[0,0])
        self.assertLess(np.max(np.abs(y-x)),.015)
    def test_stop(self):
        for broken in ('scene','joints','language','nonfinite'):
            t=self.m.start(self.obs);t.step(self.obs)
            obs=sample(self.r,t.cursor)
            if broken=='scene':obs['images']=[np.zeros_like(x) for x in obs['images']]
            if broken=='joints':obs['state'][5]+=.8
            if broken=='language':obs['task']='other task'
            if broken=='nonfinite':obs['state'][1]=float('nan')
            self.assertIsNone(t.step(obs),broken)
            self.assertIsNone(t.step(self.obs))
    def test_end(self):
        t=self.m.start(self.obs)
        count=0
        while t.cursor<len(t.state):
            response=t.step(sample(self.r,self.episode['observed'][t.cursor]))
            self.assertIsNotNone(response)
            count+=1
            self.assertLess(count,100)
        self.assertIsNone(t.step(sample(self.r,-1)))
        self.assertGreaterEqual(count,3)
    def test_malformed(self):
        for shape in [(8,),(4,)]:
            obs=sample(self.r);obs['state']=np.full(shape,np.nan)
            self.assertIsNone(self.m.start(obs))
        with self.assertRaises(ValueError):bundle([],self.path)
        bad=place();bad['command'][4,2]=float('nan')
        with self.assertRaises(ValueError):fit_episode(bad,'test')
    def test_index(self):
        with np.load(self.path,allow_pickle=False) as z:
            self.assertTrue(all(z[k].dtype.kind in 'ifbu' for k in z))
            self.assertFalse(set(z.files)&{'task','score','id','label','success','command','time_limit'})

