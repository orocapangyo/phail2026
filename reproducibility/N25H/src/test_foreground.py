import unittest,numpy as np
from extension import describe_views,residuals,foreground_margin
class TestForeground(unittest.TestCase):
 def setUp(self):
  self.a=np.random.default_rng(39).integers(0,250,(3,180,320,3),dtype='uint8')
 def test_average(self):
  x=describe_views([a.repeat(2,0).repeat(2,1) for a in self.a])
  np.testing.assert_array_equal(x,self.a)
  self.assertEqual(x.dtype,np.float32)
  with self.assertRaises(ValueError):describe_views(list(self.a[:2]))
  with self.assertRaises(ValueError):describe_views([a[1:]for a in self.a])
 def test_constant(self):
  x=describe_views(self.a)
  self.assertTrue(np.allclose(residuals(x),residuals(x+2),atol=2e-5))
 def test_signature(self):
  x=describe_views(self.a)
  b=np.flip(x,axis=2)
  w=residuals(x)-residuals(b)
  i=np.argsort(-np.abs(w.ravel()))[:300]
  h=w.ravel()[i]
  t=2*h/np.dot(h,h)
  s=-float(np.dot(t,residuals((x+b)*.5).ravel()[i]))
  self.assertGreater(foreground_margin(x,i,t,s),.98)
  self.assertLess(foreground_margin(b,i,t,s),-.98)
  with self.assertRaises(ValueError):foreground_margin(x,i,t,float('nan'))

