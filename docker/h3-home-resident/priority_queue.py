"""Single GPU admission for the swapping fallback. Existing team experts take priority."""
import asyncio
from collections import deque


class PriorityQueue:
    def __init__(self, pi_wait=8.0):
        self.pi_wait = pi_wait
        self.team = deque()
        self.pi = deque()
        self.owner = None

    def ticket(self, pi):
        return Ticket(self, pi)

    def grant(self):
        if self.owner is not None:
            return
        for waiting in (self.team, self.pi):
            while waiting:
                candidate = waiting.popleft()
                if not candidate.ready.cancelled():
                    self.owner = candidate
                    candidate.ready.set_result(None)
                    return


class Ticket:
    def __init__(self, queue, pi):
        self.queue = queue
        self.pi = pi

    async def acquire(self):
        loop = asyncio.get_running_loop()
        deadline = loop.time() + self.queue.pi_wait if self.pi else None
        self.ready = loop.create_future()
        waiting = self.queue.pi if self.pi else self.queue.team
        waiting.append(self)
        self.queue.grant()
        try:
            async with asyncio.timeout_at(deadline):
                await self.ready
            if deadline is not None and loop.time() > deadline:
                raise TimeoutError()
        except BaseException as error:
            if self.queue.owner is self:
                self.release()
            elif self in waiting:
                waiting.remove(self)
            if isinstance(error, TimeoutError):
                raise TimeoutError(f'OpenPI exceeded {self.queue.pi_wait:g}s waiting for GPU admission') from error
            raise

    def release(self):
        if self.queue.owner is not self:
            raise RuntimeError('Ticket does not own the GPU')
        self.queue.owner = None
        self.queue.grant()
