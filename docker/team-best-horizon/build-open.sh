#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

tag=phail-local/team-best-horizon:open12-dec10
DOCKER_BUILDKIT=0 docker build --network none --pull=false --file Dockerfile.open --tag "$tag" .
docker run --rm --network none \
    --volume "$PWD/../molmobot-steady-grip/test_worker.py:/tmp/test_worker.py:ro" \
    --volume "$PWD/test_open.py:/tmp/test_open.py:ro" \
    --entrypoint /positronic/.venv/bin/python "$tag" /tmp/test_open.py
docker image inspect --format '{{.Id}}' "$tag"
