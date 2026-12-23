#!/usr/bin/env bash
# Proposed disposable hosted packaging preflight; run from configured build/.
set -euo pipefail
root="$(cd .. && pwd -P)"
target="$root/contrib/xrandr-1.5.4.tar.xz"
old=https://www.x.org/releases/individual/app/xrandr-1.5.4.tar.xz
canonical=https://xorg.freedesktop.org/archive/individual/app/xrandr-1.5.4.tar.xz
expected=2cafccb2aaf2491a4068676117a0d4f90ab307724b96fffc54cd1da953779400
log="$(mktemp "${RUNNER_TEMP:?}/xrandr-preflight.XXXXXX")"
trap 'rm -f -- "$log"' EXIT

verify_archive() {
    [[ -f "$target" && ! -L "$target" ]] || return 1
    printf '%s  %s\n' "$expected" "$target" | sha256sum -c -
}

if [[ -e "$target" || -L "$target" ]]; then
    echo 'Preexisting target: validating bytes, no download.'
    verify_archive
    exit
fi

set +e
timeout --kill-after=15s 120s make -j1 "$target" 2>&1 | tee "$log"
rc=${PIPESTATUS[0]}
set -e
if (( rc == 0 )); then
    verify_archive
    exit
fi

# No fallback for a failed container launch, incomplete target, or unrecognized
# failure. Original recipe removes the file after wget fails.
if [[ -e "$target" || -L "$target" ]] ||
        ! grep -Fq "wget --no-use-server-timestamps -O" "$log" ||
        ! grep -Fq "$old" "$log" ||
        ! grep -Eiq 'ERROR [45][0-9][0-9]|unable to (resolve|establish)|failed:|timed out|certificate|TLS connection' "$log"; then
    printf 'Original Make target failed, unverified fetch cause (exit %d).\n' "$rc" >&2
    exit "$rc"
fi
echo 'Original URL fetch failed; trying exact canonical release URL.'
timeout --kill-after=15s 120s make -j1 "XRANDR_TARBALL_URL=$canonical" "$target"
verify_archive
