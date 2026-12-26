#!/usr/bin/env bash
# Disposable host path matches the repository's _job_smoke launcher route.
# Run in a host network namespace without external network or real Steam data.
set -euo pipefail
product="${1:?verified product}"; work="${2:?scratch}"; source="${3:?checkout}"; token="${4:?run marker}"
[[ "$(id -u)" != 0 && "$token" =~ ^P18_[0-9]+_[0-9]+$ ]]
mkdir -p "$work"
check="$source/scripts/ci/proton18-replay-unpack.py"
runtime="$product/files"
for bits in 32 64; do
    lane="$work/pe$bits"
    mkdir "$lane"
    mkdir "$lane/home" "$lane/steam" "$lane/compat"
    [[ ! -e "$lane/compat/pfx" ]]
    prefix="$lane/compat/pfx"
    expected="PROTON18_PE_BITS=$bits TOKEN=$token"
    python3 "$check" --snapshot-proc "$lane/proc-before.json"
    set +e
    (cd "$lane"; env -i PATH=/usr/bin:/bin HOME="$lane/home" USER="$(id -un)" \
       STEAM_COMPAT_DATA_PATH="$lane/compat" STEAM_COMPAT_CLIENT_INSTALL_PATH="$lane/steam" \
       timeout --kill-after=10s 180s xvfb-run -a "$product/proton" run "$work/probe-$bits.exe" "$token") \
       > "$lane/stdout.log" 2> "$lane/stderr.log"
    status=$?
    set -e
    printf 'PROTON_PE%s_EXIT %s\n' "$bits" "$status" > "$lane/receipt.txt"
    if tr -d '\r' < "$lane/stdout.log" | grep -Fx "$expected" >/dev/null; then echo "$expected" >> "$lane/receipt.txt"; sentinel=0; else sentinel=1; fi
    set +e
    env -i PATH=/usr/bin:/bin HOME="$lane/home" WINEPREFIX="$prefix" \
       LD_LIBRARY_PATH="$runtime/lib/x86_64-linux-gnu:$runtime/lib/i386-linux-gnu" WINEDEBUG=-all \
       timeout --kill-after=3s 10s "$runtime/bin/wineserver" -k >/dev/null 2>&1
    kill_status=$?
    env -i PATH=/usr/bin:/bin HOME="$lane/home" WINEPREFIX="$prefix" \
       LD_LIBRARY_PATH="$runtime/lib/x86_64-linux-gnu:$runtime/lib/i386-linux-gnu" WINEDEBUG=-all \
       timeout --kill-after=3s 10s "$runtime/bin/wineserver" -w >/dev/null 2>&1
    wait_status=$?
    set -e
    printf 'PREFIX_SERVER_CLEANUP kill=%s wait=%s\n' "$kill_status" "$wait_status" >> "$lane/receipt.txt"
    timeout --kill-after=3s 20s python3 "$check" --check-quiescence "$prefix" "$runtime" "$lane/proc-before.json" >> "$lane/receipt.txt"
    [[ "$status" == 0 && "$sentinel" == 0 ]]
    [[ -d "$prefix" && -f "$prefix/system.reg" && -f "$prefix/user.reg" ]]
    [[ ! -L "$prefix/system.reg" && ! -L "$prefix/user.reg" ]]
    echo "PROTON_PE${bits}_FRESH_PREFIX PASS" >> "$lane/receipt.txt"
done
