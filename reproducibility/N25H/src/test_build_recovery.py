import numpy as np
from pathlib import Path
def program():return Path('policy/h3_server.py').read_text()
def support():return Path('recovery_logic.py').read_text()
import unittest
from types import SimpleNamespace
class FakeTeam:
 def __init__(self):self.used=[];self.failure=''
 def __call__(self,obs,*,session_id,use_molmobot):
  self.used.append((session_id,use_molmobot))
  if use_molmobot and self.failure=='error':raise RuntimeError()
  seq=np.tile(obs['state'],(8 if use_molmobot else 15,1)).astype('d'if use_molmobot else'f')
  if use_molmobot and self.failure=='close':seq[-1,7]=.61
  return [{'a':row}for row in seq]
 def end_session(self,s):pass
class Bank:
 def __init__(self):self.engaged=set();self.switch=False
 def infer(self,sid,obs):
  if self.switch:
   self.engaged.add(sid);return np.zeros((15,8))
 def admit(self,sid,x):return False
 def clear(self,sid):self.engaged.discard(sid)
 def preserve_dtype(self,s,chunk,k):return chunk
class Router:
 def __init__(self,b):pass
 def select(self,s,q,t):return 'molmoact2'
 def end(self,s):pass
class Resident(unittest.TestCase):
 def setUp(self):
  self.team=FakeTeam()
  self.bank=Bank()
  src=program()
  self.assertNotIn('LOCALONLY',src)
  self.assertNotIn('yellow-block-in-cup',src)
  a=src.index('class HomeResident')
  end=src.index('def load_residents')
  import asyncio,os,logging
  env=dict(Model=object,keys=SimpleNamespace(TASK='task',JOINTS='q'),ACTION='a',SessionRoutes=Router,controllers=lambda:(self.bank,Bank()),use_bot=None,asyncio=asyncio,os=os,np=np,logging=logging)
  exec(support()+src[a:end],env)
  self.server=env['HomeResident'](self.team,None)
  a=np.zeros((180,320,3),np.uint8);b=a.copy();a[105:113,101:109]=[126,100,24];b[100:108,211:219]=[126,100,24]
  self.obs=dict(task='Put the yellow block in the cup',state=np.zeros(8,'f'),images=[a,b,a*0])
 def once(self,k,s='k',other=None):
  obs=self.obs.copy()
  if other:obs['task']=other
  if k==0:obs['state']=np.r_[.32,np.zeros(7)].astype('f')
  self.server.request_lock(s,obs)
  result=self.server(obs,session_id=s)
  self.assertEqual(result[0]['a'].dtype,np.float32)
  return len(result)
 def test_exactly_one(self):
  self.assertEqual([self.once(k)for k in range(22)],[15]*10+[8]+[15]*11)
  self.assertEqual(self.team.used.count(('k',True)),1)
  self.server.end_session('k')
  self.assertEqual(len(self.server.approach),0)
 def test_no_cross(self):
  for k in range(20):self.once(k,'a');self.once(k,'b','Put a yellow mug on the table')
  self.assertEqual(self.team.used.count(('b',True)),0)
  self.assertEqual(self.team.used.count(('a',True)),1)
 def test_abort(self):
  for failure in ('close','error'):
   self.team.failure=failure
   self.assertEqual([self.once(k)for k in range(15)],[15]*15)
   self.assertEqual(self.team.used.count(('k',True)),1)
   self.team.used=[];self.server.end_session('k')
 def test_prior(self):
  self.bank.engaged.add('k')
  self.assertEqual([self.once(k)for k in range(15)],[15]*15)
  self.assertEqual(self.team.used.count(('k',True)),0)
 def test_end_at_change(self):
  for k in range(18):self.once(k,other='Pick up the cup' if k==5 else None)
  self.assertEqual(self.team.used.count(('k',True)),0)
