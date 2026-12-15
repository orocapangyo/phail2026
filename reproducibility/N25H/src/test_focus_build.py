import unittest,numpy as np
from extension import check_focus
class Focus(unittest.TestCase):
 def test_valid(self):
  z=dict(focus=np.array([0,1,0,2],dtype='uint8'),feature_idx=np.stack([np.arange(64)]*2).astype('int32')+2*180*320*3,feature_coef=np.ones((2,64),dtype='float32')*.001,feature_bias=np.zeros(2))
  self.assertTrue(check_focus(z,[0,1,1,1]))
  for k,x in [('feature_idx',np.zeros((2,64),dtype='int32')),('feature_coef',np.ones((2,64))*np.nan),('focus',np.array([0,1,0,1],dtype='uint8'))]:
   self.assertFalse(check_focus({**z,k:x},[0,1,1,1]))
  self.assertFalse(check_focus(z,[0,0,1,1]))
