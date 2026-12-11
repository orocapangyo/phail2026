import asyncio
import unittest

from positronic import keys

from h3_server import HomeResident


class SharedWorkerTest(unittest.IsolatedAsyncioTestCase):
    async def test_external_workers_share_fifo_and_cancelled_waiter_yields(self):
        model = HomeResident(None, None)
        home = [0, -0.628, 0, -2.513, 0, 1.885, 0]

        def lock(session, task):
            return model.request_lock(session, {keys.JOINTS: home, keys.TASK: task})

        bot = 'Pick up the ladle'
        pi = 'Stack the yellow block on the red block'
        act = 'Close the drawer'
        first = lock('running', bot)
        admitted = []

        async def wait_for_turn(session, task):
            async with lock(session, task):
                admitted.append(session)

        async with first:
            cancelled = asyncio.create_task(wait_for_turn('cancelled', pi))
            second = asyncio.create_task(wait_for_turn('second', pi))
            third = asyncio.create_task(wait_for_turn('third', bot))
            await asyncio.sleep(0)
            self.assertEqual(admitted, [])
            cancelled.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await cancelled
            await asyncio.wait_for(wait_for_turn('foreground', act), timeout=1)
            self.assertEqual(admitted, ['foreground'])
        await asyncio.wait_for(asyncio.gather(second, third), timeout=1)
        self.assertEqual(admitted, ['foreground', 'second', 'third'])
        self.assertIs(lock('running', act), first)
