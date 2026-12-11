#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
usage() {
    cat <<'HELP'
Usage: ./build.sh [mixed|targeted|shared-workers|two-slots|priority8|bf16|int8] [local-image-tag]

mixed (default)  Resident W4/W8 OpenPI, original MolmoBot and MolmoAct2.
targeted         Frozen mixed image with OpenPI limited to the yellow-stack and cube-bin tasks.
shared-workers   Frozen two-task image with one FIFO admission lock for MolmoBot and OpenPI.
two-slots        Frozen two-task image allowing any two distinct experts to run together.
priority8        BF16 swapping diagnostic, team priority and an 8s OpenPI queue limit.
bf16             Full BF16 resident capacity diagnostic.
int8             Resident W8 capacity diagnostic.

Uses pinned cached local parent images and no registry/network or GPU. The default
output tag is phail-local/h3-home-resident:<variant>-local. Run verify.sh <variant>
<image> to repeat the CPU tests on an existing image.
HELP
}
if [[ ${1:-} == --help || ${1:-} == -h ]]; then usage; exit 0; fi
variant=${1:-mixed}
case "$variant" in mixed|targeted|shared-workers|two-slots|priority8|bf16|int8) ;; *) usage >&2; exit 2 ;; esac
if (( $# > 2 )); then usage >&2; exit 2; fi
tag=${2:-phail-local/h3-home-resident:$variant-local}
assets=sha256:23bf01fd16dc73c5f23d775e341318a226797598db079136084f0ebbac13e019
mmap=sha256:0f10fd1667464fb4a63eec77987d0a6d95d2c39c9e81c1cac0458d58d064357c
export DOCKER_BUILDKIT=0
build=(docker build --network none --pull=false)
if [[ "$variant" == targeted || "$variant" == shared-workers || "$variant" == two-slots ]]; then
    "${build[@]}" --file "Dockerfile.$variant" --tag "$tag" .
elif [[ "$variant" == priority8 ]]; then
    docker image inspect "$mmap" >/dev/null
    "${build[@]}" --file Dockerfile.fallback --tag "$tag" .
else
    docker image inspect "$assets" >/dev/null
    if [[ "$variant" == bf16 ]]; then
        "${build[@]}" --file Dockerfile --tag "$tag" .
    else
        # The derived ID can depend on the local builder. Run the measured recipe
        # using the base this checkout actually produced.
        parent_tag=phail-local/h3-home-resident:bf16-build-base
        "${build[@]}" --file Dockerfile --tag "$parent_tag" .
        resident=$(docker image inspect --format '{{.Id}}' "$parent_tag")
        "${build[@]}" --file "Dockerfile.$variant" --build-arg "RESIDENT_BASE=$resident" --tag "$tag" .
    fi
fi
./verify.sh "$variant" "$tag"
