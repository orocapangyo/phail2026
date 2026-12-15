from unittest import TestCase
import numpy as np
from extension import gradient_error,admit,ContrastModel
class Gradients(TestCase):
 def setUp(self):
  self.x=np.random.default_rng(65).integers(15,220,(3,36,64,3),dtype=np.uint8)
 def test_bias(self):
  x=self.x
  np.testing.assert_array_equal(gradient_error(x,x),[0,0,0])
  self.assertLess(max(gradient_error(x,x+7)),1e-5)
  self.assertIsNotNone(admit(x,x+7))
  self.assertIsNone(admit(x,x+24))
 def test_mismatch(self):
  x=self.x
  for q in [x[::-1],np.roll(x,3,axis=1),x[:2],x.astype('f'),np.zeros_like(x)]:
   self.assertIsNone(admit(x,q))
  z=x.copy();z[0]=0
  self.assertIsNone(admit(x,z))
 def test_activation(self):
  x=self.x
  from learned import text_vector
  t=ContrastModel.__new__(ContrastModel)
  t.usable=np.ones(1,dtype=bool)
  t.data={'start':np.zeros((1,8)),'language':text_vector('lift cup')[None],'regions':x[None],
     'cuts':np.array([0,2]),'views':np.array([0,1]), 'reference':np.zeros((2,8)),
     'drive':np.zeros((2,8)),'ends':np.array([2,2]),'profiles':np.zeros((1,3,3,8,3)),'gain':np.zeros((1,7))}
  q=dict(images=list(x),state=np.zeros(8),task='lift cup')
  a=t.start(q)
  self.assertIsNotNone(a)
  self.assertFalse(a.swap)
  self.assertTrue(t.start(dict(q,images=list(x[[1,0,2]]))).swap)
  for z in (dict(task='lift plate'),dict(state=np.ones(8)),dict(images=[]),dict(state=np.nan)):
   self.assertIsNone(t.start(dict(q,**z)))

