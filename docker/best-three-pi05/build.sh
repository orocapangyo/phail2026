#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tag=${1:-phail-local/best-three-pi05:dec08}
# Match the fixed COPY timestamp convention used for the deployed resident variants.
epoch=1796649000
tar --format=gnu --mtime="@$epoch" --owner=0 --group=0 --mode=0644 -cf - Dockerfile route.py |
    docker buildx build --load --network none --platform=linux/amd64 \
      --build-arg "SOURCE_DATE_EPOCH=$epoch" --tag "$tag" -
docker image inspect --format '{{.Id}}' "$tag"
