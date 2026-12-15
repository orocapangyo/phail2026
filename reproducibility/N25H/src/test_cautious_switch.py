from recovery_logic import *
import unittest
class Policy(unittest.TestCase):
 def setUp(self):
  self.q=np.array([0.,-.3,0.,-1.7,.1,1.8,.25,0.])
  self.y=np.tile(self.q,(15,1))
 def test_envelope(self):
  self.assertTrue(within(self.q,self.y))
  for val in [np.nan,np.inf,-np.inf,1.]:
   u=self.y.copy();u[4,2]=val
   self.assertFalse(within(self.q,u))
  for val in [-1,1.9]:
   u=self.y.copy();u[1,-1]=val
   self.assertFalse(within(self.q,u))
  self.assertFalse(within(self.q,self.y[:1]))
  self.assertFalse(within(self.q,np.ones((7,8))))
  self.assertFalse(within(self.q,None))
 def test_switch(self):
  self.assertTrue(usable(self.q,self.y))
  q=self.y.copy();q[-1,7]=.8
  self.assertFalse(usable(self.q,q))
  q=self.y.copy();q[3,7]=.32
  self.assertFalse(usable(self.q,q))
  self.assertFalse(usable(np.ones(8),self.y))
 def test_direct(self):
  self.assertTrue(within(self.q,self.y[:8]))
  self.assertFalse(within(self.q,self.y[:10]))
  self.assertFalse(within(self.q,np.r_[self.y,self.y]))
  self.assertFalse(within(np.zeros(7),self.y))
  self.assertFalse(within(np.zeros(8),self.y))
  self.assertFalse(within(self.q,self.y[:,:7]))
