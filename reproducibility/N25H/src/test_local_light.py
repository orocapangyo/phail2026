import unittest,numpy as np
from extension import reexpose,quality,reshape_coarse
class LightTest(unittest.TestCase):
 def setUp(self):
  self.x=np.random.default_rng(431).integers(18,226,(3,36,64,3),dtype='uint8')
 def test_median(self):
  b=self.x.copy();b[0]+=6;b[1]+=3;b[2]-=7
  p=reexpose(self.x,b)
  self.assertTrue(np.array_equal(p[0],self.x))
  self.assertEqual(p[1],(-6,-3,7));self.assertEqual(quality(self.x,b)[0],0)
 def test_too_dark(self):
  self.assertIsNone(quality(self.x,self.x-16))
  self.assertIsNone(quality(self.x,self.x.astype(float)))
  self.assertIsNone(quality(self.x,self.x[:,1:]))
 def test_partial_occlusion(self):
  z=self.x.copy();z[0,3:7,5:9]=0
  self.assertIsNone(quality(self.x,z))
 def test_color_invalid(self):
  z=self.x.copy();z[1,:,:,0]+=8
  self.assertIsNone(quality(self.x,z))
 def test_new_scene(self):
  self.assertIsNone(quality(self.x,np.roll(self.x,3,axis=1)))
 def test_swapped(self):
  self.assertIsNone(quality(self.x,self.x[[1,0,2]]))
 def test_pool(self):
  z=reshape_coarse(self.x)
  self.assertEqual(z.shape,(3,9,16,3))
  self.assertEqual(z.dtype,np.uint8)
  self.assertTrue(np.array_equal(z[2,1,2],np.rint(self.x[2,4:8,8:12].mean((0,1)))))
if __name__=='__main__':unittest.main()

