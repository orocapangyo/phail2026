"""Patch the two reviewed call sites in the pinned parent image."""
from pathlib import Path


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise RuntimeError(f'Expected one occurrence of {old!r}')
    return source.replace(old, new)


model = Path('/opt/molmobot/carton_server.py')
text = model.read_text()
old_route = "'carton' if use_carton(instruction) else ('bot' if use_bot(instruction) else 'act2')"
text = replace_once(text, 'class CartonExpert(Hybrid):', f'''def route_for(instruction):
    return {old_route}


class CartonExpert(Hybrid):
    @staticmethod
    def request_group(raw_obs):
        task = raw_obs.get('task') if isinstance(raw_obs, dict) else None
        return route_for(task) if isinstance(task, str) else None

    def resident_group(self):
        if self.dispatch.pi_ready:
            return 'carton'
        if not self.dispatch.blocks_parked:
            return 'act2'
        return None
''')
text = replace_once(text, 'route = ' + old_route, 'route = route_for(instruction)')
model.write_text(text)

server = Path('/positronic/positronic/offboard/server.py')
text = server.read_text()
text = replace_once(text, 'from .protocol import deserialise, serialise',
                    'from .protocol import deserialise, serialise\nfrom .resident_queue import ResidentQueue')
text = replace_once(text, '        self._model = self._build_model()', """        self._model = self._build_model()
        if callable(getattr(self._model, 'resident_group', None)) and callable(getattr(self._model, 'request_group', None)):
            self._infer_lock = ResidentQueue(self._model.resident_group)""")
text = replace_once(text, '                    await self._infer_lock.acquire()', """                    if isinstance(self._infer_lock, ResidentQueue):
                        await self._infer_lock.acquire(self._model.request_group(raw_obs))
                    else:
                        await self._infer_lock.acquire()""")
server.write_text(text)
