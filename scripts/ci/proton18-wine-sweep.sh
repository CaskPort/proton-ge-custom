#!/usr/bin/env bash
set -euo pipefail
out="$RUNNER_TEMP/proton18-wine-sweep.txt"
raw="$(mktemp "$RUNNER_TEMP/proton18-sweep.XXXXXX")"
trap 'rm -f -- "$raw"' EXIT
printf 'Wine build-only sweep, no Proton distribution.\n' > "$out"
# Both real targets share a single container and Make dependency graph.
# Avoid a second outer source sync deleting autoconf-generated inputs.
set +e
timeout --kill-after=30s 115m make -k -j"$(nproc)" wine-build > "$raw" 2>&1
rc=$?
set -e
printf 'combined_make_exit=%d\n' "$rc" >> "$out"
python3 ../scripts/ci/proton18-wine-sweep-excerpt.py "$raw" >> "$out"
result=0
if (( rc != 0 )); then result=1; fi
for abi in i386 x86_64; do
    if [[ -f ".wine-$abi-build" ]]; then
        printf 'ABI %s completed build/install stamp\n' "$abi" >> "$out"
    else
        printf 'ABI %s missing build/install stamp\n' "$abi" >> "$out"
        result=1
    fi
done
exit "$result"
