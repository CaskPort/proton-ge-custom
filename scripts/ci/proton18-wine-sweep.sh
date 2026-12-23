#!/usr/bin/env bash
set -euo pipefail
out="$RUNNER_TEMP/proton18-wine-sweep.txt"
raw="$(mktemp "$RUNNER_TEMP/proton18-sweep.XXXXXX")"
trap 'rm -f -- "$raw"' EXIT
printf 'Wine build-only sweep, no Proton distribution.\n' > "$out"
result=0
for abi in i386 x86_64; do
    printf '\nABI %s: wine-%s-build\n' "$abi" "$abi" >> "$out"
    set +e
    timeout --kill-after=30s 65m make -k -j"$(nproc)" "wine-$abi-build" > "$raw" 2>&1
    rc=$?
    set -e
    printf 'make_exit=%d\n' "$rc" >> "$out"
    python3 ../scripts/ci/proton18-wine-sweep-excerpt.py "$raw" >> "$out"
    if (( rc != 0 )); then result=1; fi
    if (( rc == 0 )) && [[ ! -f ".wine-$abi-build" ]]; then
        echo 'Missing build stamp' >> "$out"
        result=1
    fi
done
exit "$result"
