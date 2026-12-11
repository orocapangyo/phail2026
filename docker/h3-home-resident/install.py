"""Specialize three call sites in the exact pinned image, preserving the original policy."""
from hashlib import sha256
from pathlib import Path


def pinned_text(path, digest):
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f'Unexpected parent source: {path}')
    return data.decode()


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Expected exactly one {old!r}')
    return text.replace(old, new)


def install():
    hybrid = Path('/opt/molmobot/hybrid.py')
    text = pinned_text(hybrid, '49c2d97ca022be0db6c38501ac628d1cac88e32ca5523fce9c7023e6e0dea926')
    # Use the original branch bodies verbatim, even if a later prompt in the same session changes.
    text = replace_once(text, 'def __call__(self, obs, *, session_id):',
                        'def __call__(self, obs, *, session_id, use_molmobot):')
    text = replace_once(text, 'if not use_bot(task):', 'if not use_molmobot:')
    hybrid.with_name('team_hybrid.py').write_text(text)

    server = Path('/positronic/positronic/offboard/server.py')
    text = pinned_text(server, '166cec50854426ea7e1c392e98c53014aa8d9f743e01152fdbb7d678225b8f1c')
    text = replace_once(text, '                    await self._infer_lock.acquire()',
                        """                    select_lock = getattr(self._model, 'request_lock', None)
                    lock = select_lock(session_id, raw_obs) if select_lock else self._infer_lock
                    await lock.acquire()""")
    text = replace_once(text, '                    self._infer_lock.release()', '                    lock.release()')
    # The original cancellation shield already waits for each session's outstanding call
    # before end_session. Concurrent sessions have distinct, server-issued IDs.
    server.write_text(text)


if __name__ == '__main__':
    install()
