import unittest,numpy as np
from test_learned import place
from fit import schedule,fit_episode
class MotionTiming(unittest.TestCase):
    def test_smoothing_between_stages(self):
        for dt,step in [(66_666_667,1),(66_000_000,2)]:
            start=np.array([8,29,55,76])
            idx=np.concatenate([i+np.r_[0,np.arange(1,15)+step-1] for i in start])
            poses,events,stops=schedule(idx,99,dt*1e-9)
            self.assertEqual(poses[0],idx[0]-1)
            self.assertTrue(np.array_equal(poses[1:][np.diff(stops)>0],start[1:]-2))
            self.assertTrue(set(idx).issubset(set(events)))
            for f in start:
                i=np.searchsorted(events,f)
                self.assertEqual(events[i+1]-events[i],step)
                self.assertEqual(events[i],f)
            self.assertTrue(np.all((stops-np.arange(len(stops)))<=30))
            self.assertTrue(np.all(stops>np.arange(len(stops))))
            self.assertEqual(stops[-1],len(events))
    def test_idle(self):
        x=place()
        r=fit_episode(x,'Box')
        self.assertTrue(np.allclose(r['reference'][0],x['state'][4]))
        self.assertTrue(np.allclose(r['start'],x['state'][0]))
        self.assertTrue(np.array_equal(r['ticks'],x['idx'][0:15].tolist()+[20,21]+x['idx'][15:30].tolist()+list(range(38,48))+x['idx'][30:45].tolist()+list(range(64,69))+x['idx'][45:].tolist()))
    def test_very_long_hold(self):
        for dt in (.066,.066666667):
            events=np.r_[4:13,60:64,118:213]
            past,at,stops=schedule(events,224,dt)
            self.assertLessEqual(max(stops-np.arange(len(stops))),30)
            self.assertTrue(np.all(np.diff(past)>0))
            self.assertTrue(np.all(at>past))
            self.assertTrue(np.all(np.diff(at)>0))
            self.assertLess(max(np.diff(at)),4)
    def test_invalid(self):
        for idx,n,dt in [([1,1],30,.066),([0,3],30,.066),([3,31],30,.066),([3,4],30,.5)]:
            with self.assertRaises(ValueError):schedule(np.array(idx),n,dt)

