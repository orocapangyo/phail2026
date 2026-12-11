#!/usr/bin/env bash
# Exercise the code packaged in a local image with CPU-only wire tests.
set -euo pipefail
cd "$(dirname "$0")"
variant=${1:?expected mixed, targeted, shared-workers, two-slots, priority8, bf16, or int8}
image=${2:?expected a local image tag or ID}
case "$variant" in
  mixed|targeted|shared-workers|two-slots|bf16|int8|priority8) ;;
  *) echo "Unknown H3 variant: $variant" >&2; exit 2 ;;
esac
testdir=$(mktemp -d)
trap 'rm -rf -- "$testdir"' EXIT
cp test_home_route.py test_runtime.py "$testdir/"
tests=(test_home_route test_runtime)
if [[ "$variant" == priority8 ]]; then
  cp test_priority.py variant_tests/test_fallback_wire.py "$testdir/"
  tests+=(test_priority test_fallback_wire)
elif [[ "$variant" == targeted || "$variant" == shared-workers || "$variant" == two-slots ]]; then
  cp variant_tests/test_targeted_routes.py "$testdir/"
  tests+=(test_targeted_routes)
  if [[ "$variant" == shared-workers ]]; then
    cp variant_tests/test_shared_workers.py "$testdir/"
    tests+=(test_shared_workers)
  elif [[ "$variant" == two-slots ]]; then
    cp variant_tests/test_two_slots.py "$testdir/"
    tests+=(test_two_slots)
  fi
fi
docker run --rm --network none --pull=never --workdir /opt/molmobot \
  --volume "$testdir:/tmp/h3-tests:ro" --entrypoint /positronic/.venv/bin/python "$image" \
  -Bc 'import sys, unittest; sys.path.append("/tmp/h3-tests"); unittest.main(module=None, verbosity=2)' "${tests[@]}"
case "$variant" in
  mixed|targeted|shared-workers|two-slots|int8)
    precision=$variant
    if [[ "$variant" != int8 ]]; then precision=mixed; fi
    docker run --rm --network none --pull=never --workdir /opt/molmobot \
      --entrypoint /.venv/bin/python "$image" \
      -Bc 'import importlib, sys; importlib.import_module(sys.argv[1]).install()' "pi_$precision"
    ;;
esac
docker image inspect --format '{{.Id}}' "$image"
