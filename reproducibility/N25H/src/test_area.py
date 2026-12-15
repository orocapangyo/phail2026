import unittest
from extension import *
class Guard(unittest.TestCase):
    def test_outline(self):
        a=np.full((3,36,64,3),90,dtype=np.uint8)
        self.assertTrue(aligned(a,a))
        for view,peak,size in [(0,53,12),(1,53,12),(2,33,24)]:
            b=a.copy();b[view,1,:size]+=peak
            self.assertFalse(aligned(a,b))
            b[view,1,:size]-=1
            self.assertTrue(aligned(a,b))
    def test_position(self):
        x=np.zeros((3,36,64,3),dtype='u1');x[0]+=80;x[1]+=140
        self.assertTrue(aligned(x,align_views(x[[1,0,2]],True)))
        self.assertFalse(aligned(x,x[[1,0,2]]))
    def test_window(self):
        a=np.ones((3,36,64,3),dtype='u1')*60
        b=a.copy();b[0,20,20]=250
        self.assertTrue(aligned(a,b))
        b[:,0:5,3:10]=170
        self.assertFalse(aligned(a,b))
    def test_malformed(self):
        x=np.zeros((3,36,64,3),dtype='u1')
        self.assertFalse(aligned(x[:2],x))
        self.assertFalse(aligned(x,x.astype('f')))

