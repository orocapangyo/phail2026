import logging
import os
from threading import Lock

from home_route import is_home_pose


_TARGET_TASKS = {
    "stack the yellow block on the red block",
    "put all the cubes and blocks in the bin",
}


class SessionRoutes:
    """Bind each live session to its first observation before queue admission."""

    def __init__(self, use_bot):
        self._use_bot = use_bot
        self._two_tasks = os.environ.get("H3_PI05_TWO_TASKS") == "1"
        self._routes = {}
        self._lock = Lock()

    def select(self, session_id, q, task):
        with self._lock:
            if session_id not in self._routes:
                allow_pi = not self._two_tasks or " ".join(task.lower().split()).removesuffix(".") in _TARGET_TASKS
                if allow_pi and is_home_pose(q):
                    route = 'pi05'
                else:
                    route = 'molmobot' if self._use_bot(task) else 'molmoact2'
                self._routes[session_id] = route
                logging.info('session %s internal_route=%s', session_id, route)
            return self._routes[session_id]

    def end(self, session_id):
        with self._lock:
            self._routes.pop(session_id, None)
