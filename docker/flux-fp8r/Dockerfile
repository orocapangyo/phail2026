# syntax=docker/dockerfile:1.10
FROM python:3.12-slim AS checkpoint
RUN pip install --no-cache-dir huggingface_hub==1.30.0
RUN --mount=type=secret,id=hf_token,required=true,env=HF_TOKEN python - <<'PY'
import hashlib
import json
from pathlib import Path
from huggingface_hub import snapshot_download

folder = 'variants/gd-fp8r'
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
COPY --link --from=checkpoint /weights/variants/gd-fp8r/ /opt/flux-gd-fp8r/
LABEL org.opencontainers.image.description="FLUX 3 Action DROID guidance-distilled FP8r with text encoder CPU offload"
CMD ["droid", "--checkpoint=/opt/flux-gd-fp8r", "--revision=None", "--subfolder=None", "--offload_text_encoder=True"]
