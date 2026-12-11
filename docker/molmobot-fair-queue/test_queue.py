"""Exercise the actual deployed wire observation and cleanup paths with CPU-only model doubles."""

import asyncio
from functools import partial
import sys
import threading
import unittest

sys.path.insert(0, "/opt/molmobot")
from carton_server import CartonExpert
from hybrid import use_bot
from route import use_carton
from positronic.offboard import server
from positronic.offboard.spec import PolicyDeployment
from positronic_model_server import protocol

CARTON = "Put the recyclable cartons in the grey bin"
PEN = "Move the pen to the right side"
BOT = "pick up the spoon."


class Local:
    def to_spec(self):
        return {}


class Connection:
    def __init__(self, session, observations):
        self.responses = []
        self.requests = iter(
            [
                *(
                    {protocol.SESSION_ID: session, protocol.OBSERVATION: obs}
                    for obs in observations
                ),
                {protocol.SESSION_ID: session, protocol.END_SESSION: True},
            ]
        )

    async def receive(self):
        return server.serialise(next(self.requests))

    async def send(self, message):
        self.responses.append(server.deserialise(message))


class TestModel:
    def __init__(self):
        self.dispatch = type(
            "Residency", (), {"pi_ready": False, "blocks_parked": False}
        )()
        self.calls = []
        self.running = threading.Event()
        self.resume = threading.Event()

    def request_group(self, obs):
        return CartonExpert.request_group(obs)

    def resident_group(self):
        return CartonExpert.resident_group(self)

    def __call__(self, obs, *, session_id):
        task = obs["task"]
        route = "carton" if use_carton(task) else "bot" if use_bot(task) else "act2"
        self.calls.append((session_id, route))
        if session_id == "first":
            self.running.set()
            assert self.resume.wait(5), "test did not release backend"
        if obs.get("error"):
            raise ValueError("policy error")
        if route != "bot":
            self.dispatch.pi_ready = self.dispatch.blocks_parked = route == "carton"
        return [session_id, route, obs["id"]]


class ProductionQueueTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.model = TestModel()
        self.server = server.PolicyServer(lambda: self.model, PolicyDeployment(Local()))
        self.server._load()
        self.tasks = []

    async def asyncTearDown(self):
        self.model.resume.set()
        await asyncio.gather(*self.tasks, return_exceptions=True)

    def submit(self, session, *observations):
        wire = Connection(session, observations)
        task = asyncio.create_task(
            self.server._answer_observations(
                wire, partial(self.model, session_id=session), session
            )
        )
        self.tasks.append(task)
        return wire, task

    async def start_blocked(self):
        self.submit("first", dict(task=PEN, id=0))
        self.assertTrue(await asyncio.to_thread(self.model.running.wait, 3))

    async def test_pending_work_favors_residency_then_serves_oldest(self):
        await self.start_blocked()
        replies = []
        for session, task in (
            [("carton", CARTON)]
            + [(f"pen-{n}", PEN) for n in range(6)]
            + [("bot", BOT)]
        ):
            replies.append(
                (session, task, *self.submit(session, dict(task=task, id=session)))
            )
        await asyncio.sleep(0)
        self.model.resume.set()
        await asyncio.gather(*self.tasks)
        observed = [sid for sid, _ in self.model.calls]
        self.assertEqual(observed[:5], ["first", "pen-0", "pen-1", "pen-2", "carton"])
        for session, task, wire, _ in replies:
            route = "carton" if use_carton(task) else "bot" if use_bot(task) else "act2"
            self.assertEqual(
                wire.responses[0][protocol.RESULT], [session, route, session]
            )

    async def test_changing_task_errors_and_session_order(self):
        conn, task = self.submit(
            "changing",
            dict(task=CARTON, id=1),
            dict(task=BOT, id=2, error=True),
            dict(task=PEN, id=3),
        )
        await asyncio.wait_for(task, 3)
        self.assertEqual(conn.responses[0][protocol.RESULT], ["changing", "carton", 1])
        self.assertIn("policy error", conn.responses[1][protocol.ERROR])
        self.assertEqual(conn.responses[2][protocol.RESULT], ["changing", "act2", 3])
        self.assertEqual(
            self.model.calls,
            [("changing", "carton"), ("changing", "bot"), ("changing", "act2")],
        )

    async def test_cancellation_pending_and_in_flight_releases_after_worker(self):
        await self.start_blocked()
        cancelled, waiting = self.submit("cancelled", dict(task=CARTON, id=1))
        live, success = self.submit("live", dict(task=BOT, id=2))
        await asyncio.sleep(0)
        waiting.cancel()
        self.tasks[0].cancel()
        await asyncio.sleep(0)
        self.assertEqual(self.model.calls, [("first", "act2")])
        self.model.resume.set()
        await asyncio.wait_for(success, 3)
        self.assertEqual(cancelled.responses, [])
        self.assertEqual(live.responses[0][protocol.RESULT], ["live", "bot", 2])
        async with self.server._infer_lock:
            self.assertEqual(self.model.calls, [("first", "act2"), ("live", "bot")])

    async def test_non_participating_models_keep_native_fifo_lock(self):
        generic = server.PolicyServer(lambda: object(), PolicyDeployment(Local()))
        generic._load()
        self.assertIsInstance(generic._infer_lock, asyncio.Lock)
        conn = Connection("other", [{"task": CARTON, "id": 5}])
        await generic._answer_observations(conn, lambda obs: obs["id"], "other")
        self.assertEqual(conn.responses[0][protocol.RESULT], 5)

    async def test_idle_grant_and_cancelled_handoff(self):
        lock = self.server._infer_lock
        immediate = lock.acquire("carton").__await__()
        with self.assertRaises(StopIteration):
            next(immediate)
        cancelled = asyncio.create_task(lock.acquire("carton"))
        next_call = asyncio.create_task(lock.acquire("act2"))
        await asyncio.sleep(0)
        lock.release()
        cancelled.cancel()
        await asyncio.gather(cancelled, return_exceptions=True)
        await asyncio.wait_for(next_call, 1)
        lock.release()

    def test_hints_use_production_routes_and_actual_weight_residency(self):
        for text, group in [(CARTON, "carton"), (BOT, "bot"), (PEN, "act2")]:
            self.assertEqual(CartonExpert.request_group({"task": text}), group)
        self.assertIsNone(CartonExpert.request_group({}))
        self.assertIsNone(CartonExpert.request_group([]))
        for parked, ready, group in [
            (False, False, "act2"),
            (True, True, "carton"),
            (True, False, None),
        ]:
            self.model.dispatch.blocks_parked = parked
            self.model.dispatch.pi_ready = ready
            self.assertEqual(self.model.resident_group(), group)


if __name__ == "__main__":
    unittest.main()
