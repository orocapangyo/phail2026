"""Serialize inference and limit weight swaps among requests that are already waiting."""
import asyncio
from collections import deque
from dataclasses import dataclass


@dataclass(eq=False)
class _WaitingCall:
    group: str | None
    ready: asyncio.Future
    bypasses: int = 0


class ResidentQueue:
    def __init__(self, resident_group):
        self._resident_group = resident_group
        self._waiting = deque()
        self._owner = None

    def _grant_next(self):
        if self._owner is not None:
            return
        # A cancelled task's future is cancelled before its handler gets a turn.
        while self._waiting and self._waiting[0].ready.cancelled():
            self._waiting.popleft()
        if not self._waiting:
            return
        oldest = self._waiting[0]
        chosen = oldest
        resident = self._resident_group()
        if (resident is not None and oldest.group in ('carton', 'act2')
                and oldest.group != resident and oldest.bypasses < 3):
            for call in self._waiting:
                if call.group == resident and not call.ready.cancelled():
                    chosen = call
                    oldest.bypasses += 1
                    break
        self._waiting.remove(chosen)
        self._owner = chosen
        chosen.ready.set_result(None)

    async def acquire(self, group=None):
        call = _WaitingCall(group, asyncio.get_running_loop().create_future())
        self._waiting.append(call)
        self._grant_next()
        try:
            await call.ready
        except asyncio.CancelledError:
            if self._owner is call:
                # The grant arrived, then the session was cancelled before it resumed.
                self.release()
            elif call in self._waiting:
                self._waiting.remove(call)
            raise
        return True

    def release(self):
        if self._owner is None:
            raise RuntimeError('Inference queue is not acquired')
        self._owner = None
        self._grant_next()

    async def __aenter__(self):
        await self.acquire()

    async def __aexit__(self, exc_type, exc, tb):
        self.release()
