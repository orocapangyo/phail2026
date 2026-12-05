"""Start the FLUX server with the text context of each known prompt cached before the listener binds.

With `--offload_text_encoder=True`, each prompt cache miss moves the 8.9 GB text encoder to the GPU and back
(about 5 s). The model server runs every session on one worker thread, so concurrent misses queue past the
15 s response limit.
"""

import json
import logging
import time
from pathlib import Path

import torch
from flux3_serving import server

PROMPTS = Path('/opt/flux-prompts.json')
# FluxActionPolicy clears its whole context cache when it grows past 256 entries. The warm-up caption takes one
# entry, and the rest is left for prompts that the list does not hold.
PROMPT_LIMIT = 230
BATCH = 16

logger = logging.getLogger('flux3_prewarm')


def read_prompts(path: Path = PROMPTS) -> list[str]:
    prompts = json.loads(path.read_text())
    if not isinstance(prompts, list) or not prompts or not all(isinstance(p, str) and p for p in prompts):
        raise ValueError(f'{path} must be a non-empty JSON list of prompts')
    prompts = list(dict.fromkeys(prompts))
    if len(prompts) > PROMPT_LIMIT:
        raise ValueError(f'{path} holds {len(prompts)} prompts; the limit is {PROMPT_LIMIT}')
    return prompts


def prewarm(model, prompts: list[str]) -> None:
    # HACK: FluxActionPolicy has no public API that encodes captions before a request.
    policy = model._policy._policy
    device = next(policy.dit.parameters()).device
    started = time.monotonic()
    policy.set_text_encoder_offload(False)
    try:
        for start in range(0, len(prompts), BATCH):
            policy._contexts(prompts[start : start + BATCH], device)
    finally:
        policy.set_text_encoder_offload(True)
        if device.type == 'cuda':
            torch.cuda.empty_cache()
    missing = [p for p in prompts if p not in policy._ctx_cache]
    if missing:
        raise RuntimeError(f'{len(missing)} prompts are not in the context cache after the prewarm')
    logger.info('Cached the text context of %d prompts in %.1f s', len(prompts), time.monotonic() - started)


_load_model = server.load_model


def load_model(*args, **kwargs):
    prompts = read_prompts()
    model = _load_model(*args, **kwargs)
    try:
        prewarm(model, prompts)
    except BaseException:
        model.close()
        raise
    return model


if __name__ == '__main__':
    # HACK: `server.serve` finds the loader by its module-level name.
    server.load_model = load_model
    server.main()
