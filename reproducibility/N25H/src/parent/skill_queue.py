"""Admit low-latency observations independently of the general model's GPU queue."""
import asyncio
import logging
import threading
import numpy as np
from learned import Model
from positronic import keys


class Skills:
    def __init__(self,model=None):
        self.policy=Model() if model is None else model
        self.lock=asyncio.Lock()
        self.guard=threading.Lock()
        self.active={}
        self.waiting={}
        self.engaged=set()

    def evaluate(self,session,obs):
        if session not in self.active:
            self.active[session]=self.policy.start(obs)
            if self.active[session] is not None:
                logging.info('session %s visual_controller=accepted',session)
        controller=self.active[session]
        if controller is None:
            return None
        actions=controller.step(obs)
        if actions is None:
            logging.info('session %s visual_controller=ended reason=%s',session,controller.reason)
            self.active[session]=None
        else:
            self.engaged.add(session)
        return actions

    def preserve_dtype(self,session,chunk,action_key):
        # Recorders expect one joint-vector dtype from a session, even when re-planning.
        with self.guard:
            served = session in self.engaged
        if not served:
            return chunk
        return [{**record,action_key:np.asarray(record[action_key],np.float64)} for record in chunk]

    def admit(self,session,raw):
        with self.guard:
            # Each connection has one in-flight observation. Duplicate admission does not advance it.
            if session in self.waiting:
                return self.waiting[session][0] is raw
            if session in self.active and self.active[session] is None:
                return False
            try:
                obs={'images':[raw[k] for k in (keys.EXTERIOR_IMAGE,keys.EXTERIOR_IMAGE_2,keys.WRIST_IMAGE)],
                     'task':raw[keys.TASK],
                     'state':np.concatenate([np.asarray(raw[keys.JOINTS]).reshape(-1),
                                             np.asarray(raw[keys.GRIP]).reshape(-1)]).astype(np.float32)}
            except (KeyError,ValueError,TypeError,AttributeError):
                self.active[session]=None
                return False
            actions=self.evaluate(session,obs)
            if actions is None:
                return False
            self.waiting[session]=(raw,actions)
            return True

    def infer(self,session,obs):
        with self.guard:
            prepared=self.waiting.pop(session,None)
            if prepared is not None:
                return prepared[1]
            return self.evaluate(session,obs)

    def clear(self,session):
        with self.guard:
            self.waiting.pop(session,None)
            self.active.pop(session,None)
            self.engaged.discard(session)
