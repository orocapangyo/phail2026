import unittest
import numpy as np
import extension as m
import camera_fitting as offline
class Tests(unittest.TestCase):
 def setUp(self):
  r=np.random.default_rng(337)
  self.views=r.integers(10,235,(3,36,64,3),dtype=np.uint8)
  self.u=np.tile(np.arange(30,dtype=np.float32),(5,1))
 def test_lighting(self):
  d=m.proximity(self.views,self.views+10)
  self.assertIsNotNone(d)
  self.assertLess(d,.08)
  self.assertIsNone(m.proximity(self.views,self.views[::-1]))
  self.assertIsNone(m.proximity(self.views,self.views.astype('f')))
  self.assertIsNone(m.proximity(self.views,np.zeros_like(self.views)))
  self.assertIsNone(m.proximity(self.views,self.views[:2]))
  a=self.views.copy();a[1]//=3
  self.assertIsNone(m.proximity(self.views,a))
 def test_contrast(self):
  a=self.u+100;b=self.u
  k,w,f=offline.separator(a,b,12)
  self.assertEqual(len(set(map(int,k))),12)
  self.assertAlmostEqual(m.vote(a[0],k,w,f),1,places=5)
  self.assertAlmostEqual(m.vote(b[0],k,w,f),-1,places=5)
  self.assertIsNone(offline.separator(a,a,12))
  self.assertIsNone(offline.separator(a,b+93,12))
  self.assertIsNone(offline.separator(a+np.arange(5)[:,None]*100,b,12))
 def test_target(self):
  r=dict(bad=0,same=0,cross=2,stable=5,mixed=0,seen=0,actual=0.,unsupported=0,allowed=1)
  self.assertTrue(offline.passes(r))
  for n,v in dict(bad=1,cross=1,stable=4,mixed=1,seen=1,actual=.5,unsupported=1,allowed=0,same=1).items():
   self.assertFalse(offline.passes(dict(r,**{n:v})),n)
 def test_ranking(self):
  a=dict(name='s',cross=3,available=4,steps=300,cost=.1)
  for n,v in dict(cross=2,cost=.15,steps=600).items():
   self.assertLess(offline.order(a),offline.order(dict(a,**{n:v})))

 def test_signature(self):
  x=np.repeat(np.repeat(self.views,5,axis=1),5,axis=2).astype('f')
  a=m.signature(x)
  self.assertEqual(a.shape,(x.size*2,))
  self.assertTrue(np.allclose(a,m.signature(x+7),atol=.0001))
  with self.assertRaises(ValueError):m.signature(x[:2])
  trial=(np.arange(2),np.ones(2),.26)
  self.assertTrue(m.contrast_ok(a,[trial]))
  self.assertFalse(m.contrast_ok(a,[(trial[0],trial[1],.24)]))
  self.assertFalse(m.contrast_ok(a,[(trial[0],trial[1],float('nan'))]))

 def test_branch(self):
  t=dict(lab_gate=np.array([0,1,1],dtype='uint8'),lab_span=np.array([0,0,1,1],dtype='int32'),
      lab_features=np.arange(64,dtype=np.int32).reshape(1,64),lab_weight=np.ones((1,64)),lab_bias=np.array([.2]))
  active=np.array([0,1,1],dtype='uint8')
  self.assertTrue(m.good_lab(t,active))
  for field,value in [('lab_gate',np.array([1,1,0],dtype='uint8')),('lab_span',np.array([0,1,1,1],dtype='int32')),
      ('lab_span',np.array([0,0,1,0],dtype='int32')),('lab_bias',np.array([np.inf])),
      ('lab_weight',np.ones((1,63))),('lab_features',np.zeros((1,64),np.int32)),('lab_features',t['lab_features']+2000000)]:
   self.assertFalse(m.good_lab(dict(t,**{field:value}),active),field)
 def test_no_mixed_actions(self):
  q=self.views
  self.assertEqual(m.select_pose(q,q)[0],False)
  self.assertEqual(m.select_pose(q,q[[1,0,2]])[0],True)
  self.assertIsNone(m.select_pose(q,q[[2,1,0]]))

