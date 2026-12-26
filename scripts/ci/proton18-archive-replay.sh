#!/usr/bin/env bash
# Only disposable, authenticated public runtime on a hosted runner.
set -euo pipefail
mode="${1:?mode}"; root="${2:?runtime}"; out="${3:?result directory}"; source="${4:?checkout}"
[[ "$mode" == baseline || "$mode" == trace ]]
mkdir -p "$out" "$out/home"
export HOME="$out/home"
prefix="$out/pfx"
unset WINEPREFIX
runtime_ld="$root/lib/x86_64-linux-gnu:$root/lib/i386-linux-gnu"
export PROTON_DEFAULT_PFX_DIAGNOSTIC=1
# Fixed ABI and ordinary socket controls, separate from actual wineboot.
{
  uname -m
  for bin in "$root/bin/wine" "$root/bin/wineserver"; do
    [[ -e "$bin" ]] || { echo 'launcher absent'; continue; }
    file -L "$bin" | sed 's/^.*: /launcher: /' || true
    readelf -h "$bin" | grep -E 'Class:|Machine:|OS/ABI:' || true
    readelf -l "$bin" | grep 'Requesting program interpreter' || true
  done
  python3 - <<'PY'
import socket
for label,action in [
    ("unix-stream",lambda: socket.socket(socket.AF_UNIX,socket.SOCK_STREAM)),
    ("unix-stream-cloexec",lambda: socket.socket(socket.AF_UNIX,socket.SOCK_STREAM|socket.SOCK_CLOEXEC)),
    ("unix-socketpair", lambda:socket.socketpair(socket.AF_UNIX,socket.SOCK_STREAM)),
    ("inet-stream",lambda:socket.socket(socket.AF_INET,socket.SOCK_STREAM))]:
    try:
        result=action()
        for s in result if isinstance(result,tuple) else (result,):s.close()
        print("SOCKET_CONTROL",label,"ok")
    except OSError as e:print("SOCKET_CONTROL",label,"errno",e.errno)
PY
} > "$out/platform.txt" 2>&1
if [[ "$mode" == baseline ]]; then
  set +e
  timeout --kill-after=5s 90s python3 "$source/default_pfx.py" "$prefix" "$root" 0 >"$out/raw.log" 2>&1
  status=$?
  set -e
  printf 'BASELINE_HELPER_EXIT %s\n' "$status" > "$out/status.txt"
  python3 "$source/scripts/ci/proton-smoke-build-excerpt.py" "$out/raw.log" > "$out/excerpt.txt"
else
  if ! command -v strace >/dev/null; then
    echo 'TRACE_UNAVAILABLE strace_not_installed' > "$out/status.txt"
    exit 0
  fi
  # Trace a distinct fresh prefix; do not use strace as the baseline observer.
  # Only syscall families and errno tokens are retained, not sockaddr/paths.
  set +e
  timeout --kill-after=5s 90s strace -ff -qq -s 0 -e trace=%network -o "$out/syscall" env WINEPREFIX="$prefix" LD_LIBRARY_PATH="$runtime_ld" WINEDLLPATH="$root/lib/vkd3d" WINEDEBUG=-all "$root/bin/wine" wineboot >"$out/raw.log" 2>&1
  status=$?
  set -e
  printf 'TRACE_WRAPPER_EXIT %s\n' "$status" > "$out/status.txt"
  python3 "$source/scripts/ci/proton18-replay-unpack.py" --trace-summary "$out"
fi
# Distinct runner-only prefix: never use or kill another Wine prefix.
set +e
timeout --kill-after=3s 10s env WINEPREFIX="$prefix" LD_LIBRARY_PATH="$runtime_ld" WINEDLLPATH="$root/lib/vkd3d" WINEDEBUG=-all "$root/bin/wineserver" -k >/dev/null 2>&1
kill_status=$?
timeout --kill-after=3s 10s env WINEPREFIX="$prefix" LD_LIBRARY_PATH="$runtime_ld" WINEDLLPATH="$root/lib/vkd3d" WINEDEBUG=-all "$root/bin/wineserver" -w >/dev/null 2>&1
wait_status=$?
set -e
printf 'PREFIX_SERVER_CLEANUP kill=%s wait=%s\n' "$kill_status" "$wait_status" >> "$out/status.txt"
# Even successful kill/wait are not enough for host-to-host lane isolation.
# The same checker also produces SDK evidence; external container absence
# remains independently required by the workflow.
timeout --kill-after=3s 20s python3 "$source/scripts/ci/proton18-replay-unpack.py" --check-quiescence "$prefix" "$root" >> "$out/status.txt"
