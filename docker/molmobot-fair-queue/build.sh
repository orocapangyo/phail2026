#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tag=phail-local/team-best-carton:molmobot-steady12-fair3-dec09
DOCKER_BUILDKIT=0 docker build --network none --pull=false --tag "$tag" .
docker run --rm --network none --volume "$PWD/test_queue.py:/tmp/test_queue.py:ro" \
    --entrypoint /positronic/.venv/bin/python "$tag" /tmp/test_queue.py
docker image inspect --format '{{.Id}}' "$tag"
