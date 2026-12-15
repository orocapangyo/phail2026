import unittest,numpy as np
from extension import classify,Monitor,wrap,branch
class Stub:
 def __init__(self):
  self.state=np.zeros((40,8));self.state[:18,-1]=.902;self.state[18:,-1]=.816
  self.drive=np.zeros((40,8));self.drive[:,-1]=.956
  self.cursor=12;self.disabled=False;self.which=1;self.calls=0
 def end(self,r):self.disabled=True;self.reason=r;return None
 def step(self,obs):
  self.calls+=1
  if self.disabled:return None
  self.cursor+=1
  return self.drive[self.cursor:self.cursor+1]
def obs(x):return {'state':np.r_[np.zeros(7),x]}
class CheckGrip(unittest.TestCase):
 def setUp(self):
  self.band=np.array([.816,.902]);self.base=Stub()
 def test_quiet(self):
  self.assertEqual(classify(.816,self.band),1)
  self.assertEqual(classify(.902,self.band),-1)
  for x in (.15,.96,.86,np.nan):self.assertEqual(classify(x,self.band),0)
  for x in [.45,.88,.856,.897]:
   z=Monitor(Stub(),self.band)
   self.assertIsNotNone(z.step(obs(x)))
  self.assertIs(wrap(self.base,np.zeros((2,2))),self.base)
  self.assertIsNone(wrap(None,np.array([self.band])))
 def test_before_or_ambiguous(self):
  for at in (0,1,2,3,4,18,19):
   self.base.cursor=at;self.assertEqual(branch(self.base,.816,self.band),0)
  self.base.cursor=30;self.base.drive[29,-1]=.43
  self.assertEqual(branch(self.base,.902,self.band),0)
 def test_early_success(self):
  z=Monitor(self.base,self.band)
  self.assertIsNotNone(z.step(obs(.81)))
  self.assertIsNone(z.step(obs(.82)))
  self.assertEqual(z.reason,'early_grip')
  self.assertEqual(self.base.calls,1)
 def test_false_alert_resets(self):
  z=Monitor(self.base,self.band)
  for a in (.817,.86,.819):self.assertIsNotNone(z.step(obs(a)))
 def test_missed(self):
  self.base.cursor=28;z=Monitor(self.base,self.band)
  self.assertIsNone(z.step(obs(.90)))
  self.assertEqual(z.reason,'missed_grip')
  self.assertEqual(self.base.calls,0)
 def test_mismatched_parameters(self):
  with self.assertRaises(ValueError):wrap(self.base,np.array([[0,0],[.90,.81]]))

