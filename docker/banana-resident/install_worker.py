"""Add two residency controls to the pinned upstream worker and retain its inference I/O."""
from pathlib import Path

path = Path("/opt/molmobot/pi_worker.py")
source = path.read_text()
replacements = [
    ("from openpi.training import config", "from openpi.training import config\nfrom pi_residency import PiResidency"),
    ("example = policy_config.make_example_observation(cfg)",
     "resident = PiResidency(policy)\nexample = policy_config.make_example_observation(cfg)"),
    ("policy.infer(example)", "policy.infer(example)\nresident.park()"),
    ("    def do_GET(self):\n        self.send_response(200)", """    def do_GET(self):
        if self.path not in ('/', '/park', '/activate'):
            self.send_error(404)
            return
        try:
            if self.path == '/park':
                resident.park()
            elif self.path == '/activate':
                resident.activate()
        except Exception:
            traceback.print_exc()
            self.send_error(500)
            return
        self.send_response(200)"""),
]
for old, new in replacements:
    if source.count(old) != 1:
        raise RuntimeError(f"Unexpected pi05 worker at {old!r}")
    source = source.replace(old, new)
path.write_text(source)
