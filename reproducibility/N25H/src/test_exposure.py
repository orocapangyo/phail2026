import unittest
from extension import estimate_bias
import numpy as np
class Exposure(unittest.TestCase):
    def test_strict_evidence(self):
        data=np.arange(3*9*16*3,dtype='i2').reshape(3,9,16,3)%100+50
        ref=data[None,...]
        self.assertEqual(estimate_bias(ref,data-2),2)
        self.assertEqual(estimate_bias(ref,data+3),-3)
        self.assertEqual(estimate_bias(ref,data+7),0)
        self.assertEqual(estimate_bias(ref,data),0)
        self.assertEqual(estimate_bias(ref,data[[1,0,2]]+2),-2)
        self.assertEqual(estimate_bias(ref,data+np.array([2,-2,0])[:,None,None,None]),0)
        self.assertEqual(estimate_bias(ref,data+np.array([2,0,-2])[None,None,None,:]),0)
    def test_wrist_shift(self):
        data=np.arange(3*9*16*3,dtype='i2').reshape(3,9,16,3)%100+50
        query=data+2
        query[2]+=2
        self.assertEqual(estimate_bias(data[None,...],query),-2)
        query[2]-=7
        self.assertEqual(estimate_bias(data[None,...],query),0)
