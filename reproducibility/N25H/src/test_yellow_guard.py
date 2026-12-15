from recovery_logic import *
import unittest,asyncio
class Route(unittest.TestCase):
 def setUp(self):
  self.x=np.array([.13,-.32,.05,-2.56,-.13,2.28,-.46,.012])
  self.command=np.tile(self.x,(15,1)).astype('f')
  a=np.zeros((180,320,3),np.uint8);b=a.copy();a[110:117,114:121]=[125,114,14];b[114:121,218:226]=[127,118,15]
  self.obs=dict(task='Put the yellow block in the cup',state=self.x,images=[a,b,np.zeros_like(a)])
 def active(self):
  g=ReturnToBlock(self.obs['task'])
  for j in range(10):
   y=self.x.copy()
   if j==0:y[1]=.08
   g.remember(dict(self.obs,state=y),self.command)
  return g
 def test_first(self):
  g=ReturnToBlock(self.obs['task'])
  self.assertIsNone(g.propose(self.obs))
  self.assertIsNone(g.propose(self.obs))
  g=self.active();v=g.propose(self.obs)
  self.assertEqual(v['task'],'Pick up the yellow cube and place it in the cup.')
  self.assertIs(v['images'][0],self.obs['images'][0])
  self.assertIs(v['state'],self.x)
  self.assertIsNone(g.propose(self.obs))
  self.assertEqual(self.obs['task'],'Put the yellow block in the cup')
 def test_orientation(self):
  a,b,c=self.obs['images']
  self.assertIs(self.active().propose(dict(self.obs,images=[b,a,c]))['images'][0],a)
  for pair in ([a,a,c],[a,c,b],[a,b,a],[a,b,np.zeros(2)],[]):
   self.assertIsNone(self.active().propose(dict(self.obs,images=pair)))
 def test_no_change(self):
  g=self.active();g.remember(self.obs,np.ones((15,8)))
  self.assertIsNone(g.propose(self.obs))
  self.assertIsNone(self.active().propose(dict(self.obs,task='Close the top drawer')))
  self.assertIsNone(self.active().propose(dict(self.obs,state=np.ones(8))))
 def test_approvals(self):
  g=self.active();g.propose(self.obs)
  arm=self.command[:8].astype('d')
  got=g.convert(self.obs,arm)
  self.assertTrue(np.array_equal(arm,got))
  self.assertEqual(got.dtype,self.command.dtype)
  for v in (np.ones((8,8)),self.command,arm[:6],None):
   self.assertIsNone(g.convert(self.obs,v))
 def test_cleanup(self):
  g=self.active()
  self.assertIsNone(g.convert(self.obs,self.command[:8]))
  g.remember(self.obs,self.command[:5]);self.assertIsNone(g.propose(self.obs))
class Locks(unittest.IsolatedAsyncioTestCase):
 async def test_both(self):
  a,b=asyncio.Lock(),asyncio.Lock();t=WorkerPair(a,b)
  await t.acquire();self.assertTrue(a.locked()and b.locked());t.release()
  self.assertFalse(a.locked()or b.locked())
  await b.acquire()
  job=asyncio.create_task(t.acquire());await asyncio.sleep(0);job.cancel()
  with self.assertRaises(asyncio.CancelledError):await job
  self.assertFalse(a.locked());self.assertTrue(b.locked());b.release()
