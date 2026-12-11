#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tag=phail-local/team-best-carton:fair3-yellow-default-dec09
DOCKER_BUILDKIT=0 docker build --pull=false --network none -t "$tag" .
docker run --pull=never --rm --network none --volume "$PWD/test_route.py:/tmp/test_route.py:ro" \
    --entrypoint /positronic/.venv/bin/python "$tag" /tmp/test_route.py
docker image inspect --format '{{.Id}}' "$tag"
