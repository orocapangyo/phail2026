# Final image (full-home-ownlock-dec11) with MolmoBot flow-matching steps set by H3_BOT_FLOW_STEPS (default 10 = unchanged).
FROM robertchoi0631/molmoact2-droid-steps5:full-home-ownlock-dec11
RUN python3 - <<'PY'
from pathlib import Path
p = Path('/opt/molmobot/bot_worker.py'); t = p.read_text()
old = "agent = SynthManipMolmoInferenceWrapper('/opt/molmobot/ckpt')\n"
assert t.count(old) == 1
p.write_text(t.replace(old, old + "agent.num_flow_steps = int(os.environ.get('H3_BOT_FLOW_STEPS', '10'))\nprint('molmobot flow steps', agent.num_flow_steps, flush=True)\n"))
PY
ENV H3_BOT_FLOW_STEPS=5
