#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

tag=phail-local/team-best-horizon:stable12-dec10
DOCKER_BUILDKIT=0 docker build --network none --pull=false --tag "$tag" .
docker run --rm --network none \
    --volume "$PWD/../molmobot-steady-grip/test_worker.py:/tmp/test_worker.py:ro" \
    --entrypoint /positronic/.venv/bin/python "$tag" /tmp/test_worker.py
docker tag "$tag" phail-local/team-best-horizon:dec10
docker image inspect --format '{{.Id}}' "$tag"
