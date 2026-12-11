"""Serve the frozen two-task residents with two shared inference slots."""
import asyncio
import logging

import configuronic as cfn
from positronic.offboard.server import serve
from positronic.vendors.molmoact2.server import droid_3cam

from h3_server import load_residents


class ExpertAdmission:
    def __init__(self, expert_lock, slots):
        self.expert_lock = expert_lock
        self.slots = slots

    async def acquire(self):
        # Only the head of each expert's queue can wait for a device slot.
        await self.expert_lock.acquire()
        try:
            await self.slots.acquire()
        except BaseException:
            self.expert_lock.release()
            raise
        return True

    def release(self):
        self.slots.release()
        self.expert_lock.release()


def load_two_slot_residents():
    model = load_residents()
    slots = asyncio.BoundedSemaphore(2)
    model.locks = {expert: ExpertAdmission(lock, slots) for expert, lock in model.locks.items()}
    return model


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    cfn.cli({'': serve.override(model=cfn.Config(load_two_slot_residents), pipeline=droid_3cam)})
