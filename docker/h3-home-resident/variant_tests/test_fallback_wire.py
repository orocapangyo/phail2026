"""Exercise the platform handshake, codec, action/error wire, and disconnect cleanup without a GPU."""
import asyncio
import threading
import unittest
from types import SimpleNamespace

import numpy as np
from fallback_server import PriorityFallback
from hybrid import use_bot
from positronic import keys
from positronic.offboard.protocol import deserialise, serialise
from positronic.offboard.server import PolicyServer
from positronic.policy.codecs import ACTION
from positronic.vendors.molmoact2.server import droid_3cam
from positronic_model_server import protocol
from priority_queue import PriorityQueue
from route import Dispatch
from session_routes import SessionRoutes


class Wire:
    peer = 'local-h3-test'
    query_params = {}
    served_address = SimpleNamespace(meta={})

    def __init__(self):
        self.requests = asyncio.Queue()
        self.answers = asyncio.Queue()

    async def receive(self):
        return await self.requests.get()

    async def send(self, response):
        await self.answers.put(deserialise(response))

    async def refuse(self, error):
        raise AssertionError(error)


class LocalAct2:
    def __init__(self):
        self.started = threading.Event()
        self.finish = threading.Event()
        self.ended = threading.Event()

    def __call__(self, obs, *, session_id):
        self.started.set()
        assert self.finish.wait(2)
        return [{ACTION: np.ones(8)}]

    def end_session(self, session_id):
        self.ended.set()


class FallbackWireTest(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.model = PriorityFallback.__new__(PriorityFallback)
        self.model.lock = threading.RLock()
        self.model.queue = PriorityQueue(pi_wait=.03)
        self.model.routes = SessionRoutes(use_bot)
        self.model.logged = {}
        self.model.sessions = {}
        self.model.fallback = LocalAct2()
        self.ops = []
        self.model.dispatch = Dispatch(self.ops.append, lambda: False)
        self.model.pi = lambda obs: [{ACTION: np.arange(8) / 7}]
        self.server = PolicyServer(lambda: self.model, droid_3cam)
        self.server._load()
        self.conn = Wire()
        self.task = asyncio.create_task(self.server._serve_session(self.conn))
        ready = await asyncio.wait_for(self.conn.answers.get(), 2)
        self.sid = ready[protocol.SESSION_ID]

    async def asyncTearDown(self):
        self.model.fallback.finish.set()
        if not self.task.done():
            self.conn.requests.put_nowait(serialise({protocol.SESSION_ID: self.sid, protocol.END_SESSION: True}))
        await asyncio.gather(self.task, return_exceptions=True)

    def send_obs(self, home):
        frame = np.ones((30, 40, 3), dtype=np.uint8)
        joints = np.array([0, -.628, 0, -2.513, 0, 1.885, 0]) if home else np.zeros(7)
        obs = {keys.JOINTS: joints, keys.GRIP: .1, keys.TASK: 'Stack the cup',
               keys.WRIST_IMAGE: frame, keys.EXTERIOR_IMAGE: frame, keys.EXTERIOR_IMAGE_2: frame}
        self.conn.requests.put_nowait(serialise({protocol.SESSION_ID: self.sid, protocol.OBSERVATION: obs}))

    async def test_timeout_is_sent_as_error_then_next_call_uses_same_home_route(self):
        busy = self.model.queue.ticket(False)
        await busy.acquire()
        self.send_obs(home=True)
        with self.assertLogs('positronic.offboard.server', level='ERROR'):
            timeout = await asyncio.wait_for(self.conn.answers.get(), 2)
        self.assertIn('TimeoutError', timeout[protocol.ERROR])
        self.assertNotIn(protocol.RESULT, timeout)
        self.assertEqual(self.ops, [])
        busy.release()
        self.send_obs(home=False)
        response = await asyncio.wait_for(self.conn.answers.get(), 2)
        action = response[protocol.RESULT][0]
        np.testing.assert_allclose(action['robot_command'].positions, np.arange(7) / 7)
        self.assertEqual(action['target_grip'], 1)
        self.assertEqual(self.ops, ['park_blocks', 'activate_pi'])

    async def test_disconnect_waits_for_active_backend_before_session_cleanup(self):
        self.send_obs(home=False)
        self.assertTrue(await asyncio.to_thread(self.model.fallback.started.wait, 2))
        self.task.cancel()
        await asyncio.sleep(.03)
        self.assertFalse(self.model.fallback.ended.is_set())
        self.model.fallback.finish.set()
        with self.assertRaises(asyncio.CancelledError):
            await self.task
        self.assertTrue(self.model.fallback.ended.is_set())
        self.assertEqual(self.model.routes.select(self.sid, [0, -.628, 0, -2.513, 0, 1.885, 0], ''), 'pi05')


if __name__ == '__main__':
    unittest.main()
