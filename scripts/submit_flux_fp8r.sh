#!/usr/bin/env bash
# Submit the digest printed by the FLUX FP8r build to the team's private evaluation.
set -euo pipefail
if [[ $# != 1 || ! $1 =~ ^sha256:[0-9a-f]{64}$ ]]; then
    echo "Usage: $0 sha256:<64 hex characters from the FP8r build>" >&2
    exit 2
fi

image="docker.io/robertchoi0631/molmoact2-droid-steps5@$1"
config=$(docker buildx imagetools inspect --format '{{json .Image}}' "$image")
jq -e '
    .architecture == "amd64" and .os == "linux" and
    (.config.Entrypoint | index("flux3_prewarm") != null) and
    (.config.Cmd | index("--checkpoint=/opt/flux-fp8r") != null) and
    (.config.Cmd | index("--offload_text_encoder=True") != null)
' <<< "$config" >/dev/null || { echo "Unexpected FP8r image configuration" >&2; exit 1; }

exec positronic eval run --eval=robolab.subset_12 --policy-image="$image" \
    --org=user-7e5a230cefc0868a --transaction-key="opg-flux-fp8r-subset12-${1:7:20}"
