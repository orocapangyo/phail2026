#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tag=phail-local/team-best-horizon:contact4-dec10
DOCKER_BUILDKIT=0 docker build --network none --pull=false -t "$tag" .
docker run --rm --network none --mount "type=bind,src=$PWD/test_policy.py,dst=/tmp/test_policy.py,readonly" \
    --entrypoint /positronic/.venv/bin/python "$tag" /tmp/test_policy.py
docker image inspect --format '{{.Id}}' "$tag"
