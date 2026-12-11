#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tag=phail-local/team-best-carton:fair3-yellow-bin-default-dec09
DOCKER_BUILDKIT=0 docker build --pull=false --network none -t "$tag" .
for flag in 1 0; do
    docker run --pull=never --rm --network none -e "PI05_CUBES_AND_BLOCKS_IN_BIN=$flag" \
        --volume "$PWD/test_route.py:/tmp/test_route.py:ro" --entrypoint /positronic/.venv/bin/python "$tag" /tmp/test_route.py
done
docker image inspect --format '{{.Id}}' "$tag"
