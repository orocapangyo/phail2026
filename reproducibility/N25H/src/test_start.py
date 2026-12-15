import unittest
from test_learned import place
from robot_fit import settling
import numpy as np
class Start(unittest.TestCase):
    def test_start(self):
        s=place()
        s['state'][:5]=s['state'][0]
        a=settling(s)
        self.assertEqual(a['idx'][0],2)
        np.testing.assert_array_equal(s['idx'],a['idx'][1:])
        np.testing.assert_array_equal(s['command'],a['command'][1:])
    def test_moving(self):
        s=place()
        self.assertIs(s,settling(s))
