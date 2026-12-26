#!/usr/bin/env bash
# Execute the proven socket gate in the actual configured Make SDK container,
# before the cache is restored or any product target is built.
set -euo pipefail
source="${1:?source checkout}"
[[ "$(id -u)" != 0 ]]
[[ "$(cat /proc/self/attr/current)" == 'docker-default (enforce)' ]]
echo 'CONTAINER_APPARMOR docker-default enforce'
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
for bits in 64 32; do
    cc -m"$bits" -Wall -Wextra -Werror "$source/scripts/ci/proton18-secure-socket-gate.c" -o "$tmp/socket-$bits"
    "$tmp/socket-$bits"
done
echo 'SECURE_BUILD_GATE PASS'
