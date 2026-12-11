#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tag=phail-local/team-best-carton:fair3-pi05-nine-defaults-dec09
additional=()
if [[ -n "${1:-}" ]]; then
    additional+=(--mount "type=bind,src=$(realpath "$1"),dst=/tmp/observations.json,readonly")
    additional+=(-e ROUTE_OBSERVATIONS=/tmp/observations.json)
fi
DOCKER_BUILDKIT=0 docker build --pull=false --network none -t "$tag" .
docker run --pull=never --rm --network none "${additional[@]}" --volume "$PWD/test_routes.py:/tmp/test_routes.py:ro" \
    --entrypoint /positronic/.venv/bin/python "$tag" /tmp/test_routes.py
docker image inspect --format '{{.Id}}' "$tag"
