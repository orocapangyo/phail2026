#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

tag=phail-local/team-best-carton:molmobot-steady12-dec09
# The legacy builder resolves the pinned config ID from the local Docker store.
# On a fresh host, preload that exact parent with:
# docker pull robertchoi0631/molmoact2-droid-steps5@sha256:f42eff3455e8f7693447f0b9d0cd9a52035269d9b6e47153692fa60e8bc64395
DOCKER_BUILDKIT=0 docker build --network none --pull=false --tag "$tag" .
docker run --rm --network none \
    --volume "$PWD/test_worker.py:/tmp/test_worker.py:ro" \
    --entrypoint /positronic/.venv/bin/python "$tag" /tmp/test_worker.py
docker image inspect --format '{{.Id}}' "$tag"
