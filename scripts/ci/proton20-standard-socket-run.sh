#!/usr/bin/env bash
set -euo pipefail
receipt="${1:?destination receipt}"
raw="$(mktemp "$RUNNER_TEMP/proton20-socket-private.XXXXXX")"
trap 'rm -f -- "$raw"' EXIT
set +e
timeout --kill-after=15s 120s docker run --rm --user "$(id -u):$(id -g)" \
  --mount "type=bind,source=$GITHUB_WORKSPACE/scripts/ci/proton20-standard-unix-socket.c,target=/test.c,readonly" \
  "${SDK_IMAGE%:*}@$EXPECTED_DIGEST" /bin/bash -c '
    set -uo pipefail
    test "$(id -u)" != 0 || exit 2
    test "$(cat /proc/self/attr/current)" = "docker-default (enforce)" || exit 3
    echo "CONTAINER_APPARMOR docker-default enforce"
    tmp=$(mktemp -d); trap '\''rm -rf -- "$tmp"'\'' EXIT
    status=0
    for bits in 64 32; do
      cc -m"$bits" -Wall -Wextra -Werror /test.c -o "$tmp/socket-$bits"
      compile_status=$?
      printf "SOCKET_COMPILE bits=%s exit=%s\n" "$bits" "$compile_status"
      if (( compile_status != 0 )); then status=1; continue; fi
      timeout --kill-after=3s 15s "$tmp/socket-$bits"
      test_status=$?
      printf "SOCKET_RUN bits=%s exit=%s\n" "$bits" "$test_status"
      if (( test_status != 0 )); then status=1; fi
    done
    exit "$status"
  ' >"$raw" 2>&1
status=$?
set -e
grep -E '^(CONTAINER_APPARMOR docker-default enforce|SOCKET_(COMPILE|RUN) bits=(32|64) exit=[0-9]+|UNIX_SOCKET_CONTEXT bits=(32|64) libc=[0-9.]+ seccomp=[0-9]+|UNIX_SOCKET bits=(32|64) route=libc flags=(plain|cloexec) phase=(listener|bind|listen|client|connect|accept|write|read) errno=[0-9]+ result=(pass|fail))$' "$raw" > "$receipt" || true
printf 'CONTAINER_EXIT %s\n' "$status" >> "$receipt"
