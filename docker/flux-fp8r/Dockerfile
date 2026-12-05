# syntax=docker/dockerfile:1.10
# The DROID FP8r package of BFL: `sd-fp8r` (1 step) or `gd-fp8r` (guidance-distilled, 4 steps).
ARG VARIANT=sd-fp8r

FROM python:3.12-slim AS checkpoint
ARG VARIANT
RUN pip install --no-cache-dir huggingface_hub==1.30.0
RUN --mount=type=secret,id=hf_token,required=true,env=HF_TOKEN python - <<'PY'
import hashlib
import json
import os
from pathlib import Path
from huggingface_hub import snapshot_download

folder = f"variants/{os.environ['VARIANT']}"
root = Path(snapshot_download(
    'black-forest-labs/flux-3-action-droid',
    revision='3d0887bdc7acee1686b19afac267125d519ff4f1',
    allow_patterns=[f'{folder}/*.json', f'{folder}/model.safetensors'],
    local_dir='/weights',
)) / folder
config = json.loads((root / 'config.json').read_text())
if config.get('quantization') != 'fp8r':
    raise ValueError('Expected the DROID FP8r checkpoint')
hashes = json.loads((root / 'manifest.json').read_text())['sha256']
for name in ('config.json', 'model.safetensors'):
    with (root / name).open('rb') as data:
        if hashlib.file_digest(data, 'sha256').hexdigest() != hashes[name]:
            raise ValueError(f'Checkpoint checksum mismatch: {name}')
PY

# Positronic bba4e91 includes the pinned encoders, offline runtime and model license.
FROM positro/flux3-action@sha256:a27919c0437ef9e95c281ddd458f9d7796d801adae7286ff100ca1ad18a6e958
ARG VARIANT
COPY --link --from=checkpoint /weights/variants/${VARIANT}/ /opt/flux-fp8r/
COPY --link prewarm.py /opt/positronic-vendors/flux3_prewarm.py
COPY --link prompts.json /opt/flux-prompts.json
RUN ["/opt/flux-action/.venv/bin/python", "-c", "import flux3_prewarm as p; print(len(p.read_prompts()), 'prompts')"]
LABEL org.opencontainers.image.description="FLUX 3 Action DROID FP8r with text encoder CPU offload and cached prompt contexts"
ENTRYPOINT ["/opt/flux-action/.venv/bin/python", "-m", "flux3_prewarm"]
CMD ["droid", "--checkpoint=/opt/flux-fp8r", "--revision=None", "--subfolder=None", "--offload_text_encoder=True"]
