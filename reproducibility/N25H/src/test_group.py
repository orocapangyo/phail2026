import unittest
import numpy as np
from extension import partition
class Groups(unittest.TestCase):
 def test_exclusive(self):
  p=partition(np.array([1,0,1,0,2],np.uint8),5)
  self.assertTrue(np.all(np.stack(p).sum(0)==1))
  self.assertEqual([int(t.sum()) for t in p],[2,2,1])
 def test_missing_or_invalid(self):
  for x in ([0,3],[2,1],[1,2,0],[]):
   with self.assertRaises(ValueError):partition(np.array(x,np.uint8),2)
