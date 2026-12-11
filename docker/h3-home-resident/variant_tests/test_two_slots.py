import asyncio
import unittest
from unittest.mock import patch

from positronic import keys

from two_slot_server import load_two_slot_residents


class TwoSlotTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        with patch('h3_server.TeamHybrid'), patch('h3_server.PiWorker.start'):
            self.model = load_two_slot_residents()

    def lock(self, session, task):
        home = [0, -0.628, 0, -2.513, 0, 1.885, 0]
        return self.model.request_lock(session, {keys.JOINTS: home, keys.TASK: task})

    async def test_waiting_expert_can_use_the_next_slot_before_another_session_of_a_busy_expert(self):
        bot = self.lock('bot', 'Pick up the ladle')
        act = self.lock('act', 'Close the drawer')
        pi = self.lock('pi', 'Stack the yellow block on the red block')
        await bot.acquire()
        await act.acquire()
        another_bot = asyncio.create_task(self.lock('bot2', 'Pick up the spoon').acquire())
        last_bot = asyncio.create_task(self.lock('bot3', 'Pick up the spoon').acquire())
        waiting_pi = asyncio.create_task(pi.acquire())
        await asyncio.sleep(0)
        self.assertFalse(waiting_pi.done())
        bot.release()
        await asyncio.wait_for(waiting_pi, 1)
        self.assertFalse(another_bot.done())
        act.release()
        await asyncio.wait_for(another_bot, 1)
        self.assertFalse(last_bot.done())
        bot.release()
        await asyncio.wait_for(last_bot, 1)
        bot.release()
        pi.release()

    async def test_cancelling_waiters_returns_expert_and_gpu_capacity(self):
        bot = self.lock('bot', 'Pick up the ladle')
        act = self.lock('act', 'Close the drawer')
        pi = self.lock('pi', 'Stack the yellow block on the red block')
        await act.acquire()
        await pi.acquire()
        waiting_gpu = asyncio.create_task(bot.acquire())
        waiting_expert = asyncio.create_task(bot.acquire())
        await asyncio.sleep(0)
        for waiter in (waiting_expert, waiting_gpu):
            waiter.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await waiter
        retry = asyncio.create_task(bot.acquire())
        await asyncio.sleep(0)
        self.assertFalse(retry.done())
        act.release()
        await asyncio.wait_for(retry, 1)
        bot.release()
        pi.release()
        await asyncio.wait_for(asyncio.gather(act.acquire(), pi.acquire()), 1)
        act.release()
        pi.release()

    async def test_cancelling_woken_waiter_before_it_resumes_returns_the_slot(self):
        bot = self.lock('bot', 'Pick up the ladle')
        act = self.lock('act', 'Close the drawer')
        pi = self.lock('pi', 'Stack the yellow block on the red block')
        await act.acquire()
        await bot.acquire()
        waiter = asyncio.create_task(pi.acquire())
        await asyncio.sleep(0)
        act.release()
        waiter.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await waiter
        await asyncio.wait_for(pi.acquire(), 1)
        bot.release()
        pi.release()
