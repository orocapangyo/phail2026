from robot_fit import *
from test_learned import place
from fit import fit_episode
import unittest,numpy as np
class FirstStep(unittest.TestCase):
    def demo(self):
        r=fit_episode(place(),'box');r['drive'][:,:7]*=0
        r['reference'][:,:7]=0.
        return r
    def test_unchanged(self):
        d=self.demo();d['drive'][0,6]=.47
        self.assertIs(bounded(d),d)
    def test_clips_first_only(self):
        d=self.demo()
        d['drive'][0,6]=-.61;d['drive'][1,6]=-.41
        original=d['drive'].copy()
        new=bounded(d)
        self.assertAlmostEqual(new['drive'][0,6],-.45)
        np.testing.assert_array_equal(new['drive'][1:],d['drive'][1:])
        np.testing.assert_array_equal(new['drive'][0,:6],d['drive'][0,:6])
        np.testing.assert_array_equal(original,d['drive'])
    def test_reject_interior(self):
        for i,v in [(1,.55),(0,.90),(-1,-1.2)]:
            d=self.demo();d['drive'][i,6]=v;self.assertIsNone(bounded(d))
    def test_reject_jump(self):
        d=self.demo();d['drive'][0,6]=.48;d['drive'][1,6]=-.44
        self.assertIsNone(bounded(d))
    def test_invalid(self):
        d=self.demo();d['drive'][1,1]=np.nan
        with self.assertRaises(ValueError):bounded(d)

