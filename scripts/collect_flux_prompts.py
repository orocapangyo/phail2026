"""Collect the instruction texts that the FLUX image caches at start-up into `docker/flux-fp8r/prompts.json`.

Each source is a JSON file, a text file with one instruction per line, or a directory searched for both.
JSON values under the keys in `KEYS` count as instructions; a value with no space (a task class name) does not.
"""

import argparse
import json
from pathlib import Path

KEYS = {'instruction', 'instruction_variants', 'language_instruction', 'prompt', 'task'}
PROMPT_LIMIT = 230  # Keep equal to `PROMPT_LIMIT` in docker/flux-fp8r/prewarm.py.
OUTPUT = Path(__file__).resolve().parents[1] / 'docker' / 'flux-fp8r' / 'prompts.json'


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def instructions(value):
    if isinstance(value, dict):
        for key, item in value.items():
            yield from strings(item) if key in KEYS else instructions(item)
    elif isinstance(value, list):
        for item in value:
            yield from instructions(item)


def read(path: Path):
    if path.is_dir():
        for child in sorted(path.rglob('*')):
            if child.suffix in ('.json', '.txt'):
                yield from read(child)
    elif path.suffix == '.json':
        yield from instructions(json.loads(path.read_text()))
    else:
        yield from path.read_text().splitlines()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sources', nargs='+', type=Path)
    parser.add_argument('--output', type=Path, default=OUTPUT)
    args = parser.parse_args()
    prompts = list(dict.fromkeys(p for source in args.sources for p in read(source) if ' ' in p.strip()))
    if not prompts:
        raise SystemExit('No instruction found')
    if len(prompts) > PROMPT_LIMIT:
        raise SystemExit(f'{len(prompts)} instructions; the image caches at most {PROMPT_LIMIT}')
    args.output.write_text(json.dumps(prompts, ensure_ascii=False, indent=1) + '\n')
    print(f'{len(prompts)} instructions -> {args.output}')


if __name__ == '__main__':
    main()
