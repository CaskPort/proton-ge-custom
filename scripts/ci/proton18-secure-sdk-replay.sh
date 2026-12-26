#!/usr/bin/env bash
# The container has the ordinary default Docker confinement; no extra caps.
set -euo pipefail
root="${1:?runtime}"; out="${2:?receipt}"; source="${3:?source}"
[[ "$(id -u)" != 0 ]]
mkdir -p "$out"
# Read-only proof of actual AppArmor attachment and enforcement inside container.
[[ "$(cat /proc/self/attr/current)" == 'docker-default (enforce)' ]]
echo 'CONTAINER_APPARMOR docker-default enforce' > "$out/security-gate.txt"
for bits in 64 32; do
    cc -m"$bits" -Wall -Wextra -Werror "$source/scripts/ci/proton18-secure-socket-gate.c" -o "$out/socket-$bits"
    "$out/socket-$bits" | tee -a "$out/security-gate.txt"
    env LD_LIBRARY_PATH="$root/lib/x86_64-linux-gnu:$root/lib/i386-linux-gnu" "$out/socket-$bits" | tee -a "$out/security-gate.txt"
done
# Only after all allow/deny controls have passed.
bash "$source/scripts/ci/proton18-archive-replay.sh" baseline "$root" "$out/baseline" "$source"
grep -Fxq 'BASELINE_HELPER_EXIT 0' "$out/baseline/status.txt"
grep -Eq '^PREFIX_PROC_QUIESCENCE live=0 unknown=0( preexisting_opaque=[0-9]+)?$' "$out/baseline/status.txt"
for phase in wineboot wineserver-wait dll-symlinks drive-links user-registry system-registry; do
    grep -Eq "^[0-9]+: PROTON_DEFAULT_PFX $phase ok$" "$out/baseline/excerpt.txt"
done
echo 'SECURE_SDK_FULL_DEFAULT_PREFIX PASS' >> "$out/security-gate.txt"
