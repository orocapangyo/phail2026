import unittest
import numpy as np
import extension as m
from extension import pool
def shift(im,dy,dx):
    y=np.clip(np.arange(im.shape[0])-dy,0,im.shape[0]-1)
    x=np.clip(np.arange(im.shape[1])-dx,0,im.shape[1]-1)
    return im[y[:,None],x[None,:]]

class ImageRegistration(unittest.TestCase):
 def setUp(self):
  a=np.random.default_rng(324).integers(18,220,(180,320,3),dtype=np.uint8)
  self.image=a.repeat(4,axis=0).repeat(4,axis=1)
  self.ref=pool(self.image)
 def test_every_cell_on_grid(self):
  r=self.ref
  for offset in ((0,0),(5,-6),(-4,6),(10,10)):
   x=shift(self.image,*offset);moved=pool(x)
   a=m.samples(self.image,np.array([offset]),(36,64))
   np.testing.assert_allclose(a[0],moved.mean(axis=2),atol=.51,rtol=0)
 def test_attenuate_changes(self):
  for y,x in ((0,6),(-4,6),(6,6),(0,-8),(2,0),(0,0)):
   q=shift(self.image+5,y,x)
   correction=m.fit_offset(self.ref,q)
   self.assertIsNotNone(correction)
   self.assertEqual(correction,(-y,-x))
   z=m.apply(q,correction)
   self.assertTrue(np.array_equal(z[12:-12,12:-12],(self.image+5)[12:-12,12:-12]))
 def test_skip_noise_and_unrelated_cameras(self):
  q=self.image
  self.assertIsNone(m.fit_offset(self.ref,np.zeros_like(q)))
  self.assertIsNone(m.fit_offset(self.ref,q[:,::-1]))
  self.assertIsNone(m.fit_offset(self.ref,q.astype('f')))
  self.assertIsNone(m.fit_offset(self.ref,q[:29]))
  self.assertIsNone(m.fit_offset(self.ref,shift(q,0,55)))
 def test_no_op(self):
  self.assertTrue(m.apply(self.image,(0,0))is self.image)
 def test_view_validity(self):
  q=np.stack([self.ref]*3)
  self.assertTrue(m.near(q,q))
  self.assertFalse(m.near(q,q.astype('f')))
  r=q.copy();r[2]=0
  self.assertFalse(m.near(q,r))

