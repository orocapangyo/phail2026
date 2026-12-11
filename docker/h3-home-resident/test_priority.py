import asyncio
import unittest
from priority_queue import PriorityQueue


class PriorityTest(unittest.IsolatedAsyncioTestCase):
    async def test_team_bypasses_waiting_pi_and_pi_resumes_in_order(self):
        queue = PriorityQueue(pi_wait=1)
        owner = queue.ticket(False)
        await owner.acquire()
        order = []

        async def call(label, pi):
            permit = queue.ticket(pi)
            await permit.acquire()
            try:
                order.append(label)
                await asyncio.sleep(0)
            finally:
                permit.release()

        waiting = [asyncio.create_task(call(label, pi)) for label, pi in
                   [('p1', True), ('b1', False), ('p2', True), ('b2', False)]]
        await asyncio.sleep(0)
        owner.release()
        await asyncio.gather(*waiting)
        self.assertEqual(order, ['b1', 'b2', 'p1', 'p2'])

    async def test_timed_out_pi_cannot_later_take_worker(self):
        queue = PriorityQueue(pi_wait=.03)
        owner = queue.ticket(False)
        await owner.acquire()
        with self.assertRaises(TimeoutError):
            await queue.ticket(True).acquire()
        owner.release()
        recovered = queue.ticket(True)
        await recovered.acquire()
        recovered.release()

    async def test_cancelling_granted_pi_releases_next_team_request(self):
        queue = PriorityQueue(pi_wait=1)
        owner = queue.ticket(False)
        await owner.acquire()
        pi = asyncio.create_task(queue.ticket(True).acquire())
        await asyncio.sleep(0)
        owner.release()
        pi.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await pi
        team = queue.ticket(False)
        await asyncio.wait_for(team.acquire(), .2)
        team.release()


if __name__ == '__main__':
    unittest.main()
