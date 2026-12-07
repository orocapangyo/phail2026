#!/usr/bin/env bash
set -euo pipefail

mode=${1:?Choose both, bowl_bin, cube_or_banana, yellow_stack or none}
case "$mode" in
    both|bowl_bin|cube_or_banana|yellow_stack|none) ;;
    *) echo "Unknown route selection: $mode" >&2; exit 2 ;;
esac
tag=${2:-phail-local/dec07-research:skill-route-${mode//_/-}-frozen}
cd "$(dirname "$0")"
epoch=1796649000

# Normalize COPY metadata so a fresh checkout produces the same layer.
tar --format=gnu --mtime="@$epoch" --owner=0 --group=0 --mode=0644 \
    -cf - Dockerfile route.py |
    docker buildx build --network none --load --platform=linux/amd64 \
        --build-arg "SOURCE_DATE_EPOCH=$epoch" --build-arg "SKILL_ROUTES=$mode" \
        --tag "$tag" -
docker image inspect --format '{{.Id}}' "$tag"
