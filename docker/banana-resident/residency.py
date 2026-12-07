"""Coordinate the two optional workers while MolmoAct2 stays on the GPU."""
import os
import select


class WorkerProcesses:
    """Observe the original worker processes, even after Linux reuses a numeric PID."""
    def __init__(self, pids):
        self.fds = {}
        try:
            for worker, pid in pids.items():
                try:
                    self.fds[worker] = os.pidfd_open(pid)
                except ProcessLookupError:
                    self.fds[worker] = None
        except BaseException:
            self.close()
            raise

    def exited(self, worker):
        fd = self.fds[worker]
        if fd is None:
            return True
        poller = select.poll()
        poller.register(fd, select.POLLIN)
        for _, flags in poller.poll(0):
            if flags & select.POLLNVAL:
                raise OSError(f"Invalid process descriptor for {worker}")
            return bool(flags & (select.POLLIN | select.POLLHUP))
        return False

    def close(self):
        for fd in self.fds.values():
            if fd is not None:
                os.close(fd)
        self.fds.clear()


class Residency:
    def __init__(self, command, exited):
        self.command = command
        self.exited = exited
        self.active = None

    def select(self, worker):
        if worker == "molmoact2":
            return
        if worker not in {"molmobot", "pi05"}:
            raise ValueError(f"Unknown worker {worker}")
        if self.exited(worker):
            if self.active == worker:
                self.active = None
            raise ChildProcessError(f"{worker} process exited")
        if self.active == worker:
            return
        other = "pi05" if worker == "molmobot" else "molmobot"
        self.active = None
        if not self.exited(other):
            try:
                self.command(other, "park")
            except OSError:
                # A lost response from a live worker cannot prove its GPU weights
                # were freed. Only a confirmed process exit permits activating now.
                if not self.exited(other):
                    raise
        self.command(worker, "activate")
        self.active = worker


def banana_enabled():
    value = os.environ.get("BANANA_ENABLE_PI05", "1")
    if value not in {"0", "1"}:
        raise ValueError("BANANA_ENABLE_PI05 must be 0 or 1")
    return value == "1"
