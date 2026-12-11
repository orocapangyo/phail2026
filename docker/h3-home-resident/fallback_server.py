"""Home-pose fallback using the verified BF16 checkpoint restore path."""
import logging

import configuronic as cfn
from carton_server import CartonExpert
from h3_server import PiWorker, TeamHybrid
from hybrid import use_bot
from positronic import keys
from positronic.offboard.server import serve
from positronic.vendors.molmoact2.server import droid_3cam
from priority_queue import PriorityQueue
from session_routes import SessionRoutes


class PriorityFallback(CartonExpert):
    def __init__(self):
        super().__init__()
        self.routes = SessionRoutes(use_bot)
        self.queue = PriorityQueue(pi_wait=8.0)
        self.pi = PiWorker(None)

    def request_lock(self, session_id, raw_obs):
        route = self.routes.select(session_id, raw_obs.get(keys.JOINTS), raw_obs.get(keys.TASK, ''))
        return self.queue.ticket(route == 'pi05')

    def operation(self, op):
        super().operation(op)
        logging.info('weight_transition=%s', op)

    def __call__(self, obs, *, session_id):
        with self.lock:
            route = self.routes.select(session_id, obs['state'][:-1], obs['task'])
            self.dispatch.select({'pi05': 'carton', 'molmobot': 'bot', 'molmoact2': 'act2'}[route])
            if route == 'pi05':
                return self.pi(obs)
            return TeamHybrid.__call__(self, obs, session_id=session_id, use_molmobot=route == 'molmobot')

    def end_session(self, session_id):
        try:
            super().end_session(session_id)
        finally:
            self.routes.end(session_id)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    cfn.cli({'': serve.override(model=cfn.Config(PriorityFallback), pipeline=droid_3cam)})
