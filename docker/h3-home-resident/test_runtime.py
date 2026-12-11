"""CPU tests in the pinned model image. Only the actual neural networks are substituted."""
import asyncio
import io
import os
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest import mock

import numpy as np
from positronic import keys
from positronic.offboard.protocol import deserialise, serialise
from positronic.offboard.server import PolicyServer
from positronic.policy.codecs import ACTION
from positronic.vendors.molmoact2.server import droid_3cam
from positronic_model_server import protocol

from h3_server import HomeResident, PiWorker, TeamHybrid

HOME = [0, -0.628, 0, -2.513, 0, 1.885, 0]
AWAY = [0.4, -0.628, 0, -2.513, 0, 1.885, 0]


def frames(q, task):
    image = np.ones((20, 30, 3), dtype=np.uint8)
    return {'images': [image, image + 1, image + 2], 'state': np.array([*q, 0.4], dtype=np.float32), 'task': task}


def raw(q, task):
    return {keys.JOINTS: np.array(q), keys.TASK: task, 'descriptor': 'pi05', 'scene': 'home'}


class Echo(BaseHTTPRequestHandler):
    def do_POST(self):
        with np.load(io.BytesIO(self.rfile.read(int(self.headers['Content-Length'])))) as data:
            self.server.payloads.append({key: data[key].copy() for key in data})
        payload = io.BytesIO()
        np.save(payload, np.tile([1, 2, 3, 4, 5, 6, 7, 0.65], (9, 1)))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(payload.getvalue())

    def log_message(self, *args):
        pass


class Connection:
    def __init__(self, session, obs):
        self.messages = iter([
            serialise({protocol.SESSION_ID: session, protocol.OBSERVATION: obs}),
            serialise({protocol.SESSION_ID: session, protocol.END_SESSION: True}),
        ])
        self.answers = []

    async def receive(self):
        return next(self.messages)

    async def send(self, data):
        self.answers.append(deserialise(data))


class RuntimeTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.team = TeamHybrid.__new__(TeamHybrid)
        self.team.sessions = {}
        self.team.fallback = mock.Mock(return_value=[{ACTION: np.zeros(8)}])
        self.model = HomeResident(self.team, PiWorker(None))

    def worker(self, port):
        server = HTTPServer(('127.0.0.1', port), Echo)
        server.payloads = []
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return server

    def test_both_worker_protocols_and_first_observation_freeze(self):
        bot, pi = self.worker(8210), self.worker(8211)
        self.model.request_lock('bot', raw(AWAY, 'Pick up the cup'))
        self.model.request_lock('home', raw(HOME, 'Stack the yellow block on the red block'))
        self.model.request_lock('act', raw(AWAY, 'Stack the cup'))
        first = self.model(frames(AWAY, 'Pick up the cup'), session_id='bot')
        self.assertEqual(first[0][ACTION][7], 0.65)
        second = self.model(frames(HOME, 'Stack the cup'), session_id='bot')
        self.assertEqual(len(second), 9)
        self.assertEqual([int(p['count']) for p in bot.payloads], [2, 4])
        self.assertEqual([int(p['step']) for p in bot.payloads], [0, 1])
        self.assertEqual(str(bot.payloads[1]['task']), 'Stack the cup')
        self.assertAlmostEqual(float(bot.payloads[1]['state'][-1]), 0.4 * 0.824033)
        home = self.model(frames(AWAY, 'Different instruction'), session_id='home')
        self.assertEqual(len(home), 9)
        self.assertEqual(home[0][ACTION][7], 1.0)
        self.assertEqual(pi.payloads[0]['exterior'].shape, (224, 224, 3))
        self.assertEqual(pi.payloads[0]['wrist'].max(), 3)
        self.assertEqual(str(pi.payloads[0]['task']), 'Different instruction')
        self.assertEqual(len(self.model(frames(HOME, 'Pick up the cup'), session_id='act')), 1)
        self.model.end_session('bot')
        self.assertNotIn('bot', self.team.sessions)
        self.assertEqual(len(self.model(frames(AWAY, 'Stack the cup'), session_id='bot')), 1)

    async def test_wire_admits_different_experts_independently(self):
        server = PolicyServer(lambda: self.model, droid_3cam)
        server._load()
        started = threading.Event()
        release = threading.Event()
        bot = Connection('a', raw(AWAY, 'Pick up the cup'))
        other_bot = Connection('b', raw(AWAY, 'Pick up the cup'))
        if os.environ.get('H3_SHARE_WORKERS') == '1':
            other = Connection('p', raw(AWAY, 'Close the drawer'))
        else:
            other = Connection('p', raw(HOME, 'Stack the yellow block on the red block'))

        def busy(obs):
            started.set()
            if not release.wait(4):
                raise TimeoutError('timed out waiting for concurrent expert')
            return [1]

        running = asyncio.create_task(server._answer_observations(bot, busy, 'a'))
        try:
            self.assertTrue(await asyncio.to_thread(started.wait, 2))
            waiting = asyncio.create_task(server._answer_observations(other_bot, lambda obs: [2], 'b'))
            await asyncio.wait_for(server._answer_observations(other, lambda obs: [3], 'p'), 2)
            self.assertEqual(other.answers[0][protocol.RESULT], [3])
            self.assertFalse(waiting.done())
        finally:
            release.set()
            await running
        await waiting
        self.assertEqual(other_bot.answers[0][protocol.RESULT], [2])


if __name__ == '__main__':
    unittest.main()
