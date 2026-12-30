#!/usr/bin/env bash
# Disposable host namespace, self-contained package, no real Steam data.
set -euo pipefail
product="${1:?verified product}"; work="${2:?scratch}"; source="${3:?checkout}"; token="${4:?run marker}"
[[ "$(id -u)" != 0 && "$token" =~ ^P18_[0-9]+_[0-9]+$ ]]
mkdir -p "$work"
check="$source/scripts/ci/proton18-replay-unpack.py"
runtime="$product/files"
overall=0
default_failed=0
cleanup() {
    local phase="$1" kill_status wait_status pre post pre_rc post_rc
    local pre_live pre_unknown pre_opaque post_live post_unknown post_opaque
    local pattern='^PREFIX_PROC_QUIESCENCE live=([0-9]+) unknown=([0-9]+) preexisting_opaque=([0-9]+)$'
    # Exit 1 from wineserver -k can mean no lock owner, or a failure to
    # signal one. Do not interpret it as success by itself. Observe the
    # exact test-owned runtime/prefix before and after the cleanup.
    set +e
    pre=$(timeout --kill-after=3s 20s python3 "$check" --check-quiescence "$prefix" "$runtime" "$lane/$phase-proc-before.json")
    pre_rc=$?
    env -i PATH=/usr/bin:/bin HOME="$lane/home" WINEPREFIX="$prefix" \
       LD_LIBRARY_PATH="$runtime/lib/x86_64-linux-gnu:$runtime/lib/i386-linux-gnu" WINEDEBUG=-all \
       timeout --kill-after=3s 10s "$runtime/bin/wineserver" -k >/dev/null 2>&1
    kill_status=$?
    env -i PATH=/usr/bin:/bin HOME="$lane/home" WINEPREFIX="$prefix" \
       LD_LIBRARY_PATH="$runtime/lib/x86_64-linux-gnu:$runtime/lib/i386-linux-gnu" WINEDEBUG=-all \
       timeout --kill-after=3s 10s "$runtime/bin/wineserver" -w >/dev/null 2>&1
    wait_status=$?
    post=$(timeout --kill-after=3s 20s python3 "$check" --check-quiescence "$prefix" "$runtime" "$lane/$phase-proc-before.json")
    post_rc=$?
    set -e
    if [[ "$pre" =~ $pattern ]]; then
        pre_live=${BASH_REMATCH[1]}; pre_unknown=${BASH_REMATCH[2]}; pre_opaque=${BASH_REMATCH[3]}
        printf 'PREFIX_PROC_PRE_KILL phase=%s rc=%s live=%s unknown=%s preexisting_opaque=%s\n' "$phase" "$pre_rc" "$pre_live" "$pre_unknown" "$pre_opaque" >> "$lane/receipt.txt"
    else
        printf 'PREFIX_PROC_PRE_KILL_INVALID phase=%s rc=%s\n' "$phase" "$pre_rc" >> "$lane/receipt.txt"; return 1
    fi
    printf 'PREFIX_SERVER_CLEANUP phase=%s kill=%s wait=%s\n' "$phase" "$kill_status" "$wait_status" >> "$lane/receipt.txt"
    if [[ "$post" =~ $pattern ]]; then
        post_live=${BASH_REMATCH[1]}; post_unknown=${BASH_REMATCH[2]}; post_opaque=${BASH_REMATCH[3]}
        printf 'PREFIX_PROC_POST_WAIT phase=%s rc=%s live=%s unknown=%s preexisting_opaque=%s\n' "$phase" "$post_rc" "$post_live" "$post_unknown" "$post_opaque" >> "$lane/receipt.txt"
    else
        printf 'PREFIX_PROC_POST_WAIT_INVALID phase=%s rc=%s\n' "$phase" "$post_rc" >> "$lane/receipt.txt"; return 1
    fi
    [[ "$pre_unknown" == 0 && "$wait_status" == 0 && "$post_rc" == 0 && "$post_live" == 0 && "$post_unknown" == 0 ]] || return 1
    if [[ "$pre_live" == 0 ]]; then [[ "$pre_rc" == 0 ]] || return 1
    else [[ "$pre_rc" == 1 ]] || return 1; fi
    # A nonzero kill is allowed only if the separate pre-check already
    # established quiescence. A failed signal with a prior live/unknown
    # process, timeout, or any nonzero wait remains a real red.
    [[ "$kill_status" == 0 || ( "$kill_status" == 1 && "$pre_rc" == 0 && "$pre_live" == 0 ) ]]
}
run_probe() {
    local phase="$1" verb="$2" filename="$3" mark="$4" rc
    local expected="PROTON18_PE_BITS=$bits TOKEN=$mark" witness="$prefix/drive_c/$filename"
    [[ ! -e "$witness" && ! -L "$witness" ]]
    python3 "$check" --snapshot-proc "$lane/$phase-proc-before.json"
    set +e
    (cd "$lane"; env -i PATH=/usr/bin:/bin HOME="$lane/home" USER="$(id -un)" \
       "${extra[@]}" STEAM_COMPAT_DATA_PATH="$lane/compat" STEAM_COMPAT_CLIENT_INSTALL_PATH="$lane/steam" \
       timeout --kill-after=10s 180s xvfb-run -a "$product/proton" "$verb" "$work/probe-$bits.exe" "$mark" "C:\\$filename") \
       > "$lane/$phase-stdout.log" 2> "$lane/$phase-stderr.log"
    rc=$?
    set -e
    printf 'PROTON_PE%s_EXIT phase=%s %s\n' "$bits" "$phase" "$rc" >> "$lane/receipt.txt"
    if tr -d '\r' < "$lane/$phase-stdout.log" | grep -Fx "$expected" >/dev/null; then
        echo 'STDOUT_SENTINEL present' >> "$lane/receipt.txt"
    else echo 'STDOUT_SENTINEL absent' >> "$lane/receipt.txt"; fi
    if ! python3 "$source/scripts/ci/proton18-redist-failure-excerpt.py" "$lane/$phase-stdout.log" "$lane/$phase-stderr.log" > "$lane/$phase-failure-excerpt.txt"; then
        echo 'RUNTIME_EXCERPT_FAILED' >> "$lane/receipt.txt"; overall=1
    fi
    # Quiescence required even if the launcher returned nonzero.
    cleanup "$phase"
    # Exact fixed bytes, no symlink and no checkout-generated witness.
    phase_ok=0
    if [[ "$rc" == 0 && -f "$witness" && ! -L "$witness" && ! -L "$prefix" && ! -L "$prefix/drive_c" && "$(realpath -- "$witness")" == "$witness" ]] &&
       printf '%s\n' "$expected" | cmp -s - "$witness"; then
        printf 'FILE_SENTINEL PASS phase=%s %s\n' "$phase" "$expected" >> "$lane/receipt.txt"
        phase_ok=1
    else
        printf 'FILE_SENTINEL FAIL phase=%s\n' "$phase" >> "$lane/receipt.txt"; overall=1
    fi
}
for variant in default32 default64 umu32 umu64 dxvk64; do
    bits="${variant: -2}"; mode="${variant%??}"
    if [[ "$mode" != default && "$default_failed" != 0 ]]; then
        printf 'OPTIONAL_LANE_SKIPPED_DEFAULT_FAILURE %s\n' "$variant" >> "$work/default64/receipt.txt"; continue
    fi
    lane="$work/$variant"; mkdir "$lane"; mkdir "$lane/home" "$lane/steam" "$lane/compat"
    prefix="$lane/compat/pfx"; [[ ! -e "$prefix" ]]
    extra=()
    if [[ "$mode" == dxvk ]]; then extra=(PROTON_DXVK_D3D8=1); fi
    if [[ "$mode" == umu ]]; then extra=(UMU_ID=umu-0); fi
    run_probe run run proton18-probe.txt "${token}_${variant}"
    normal_ok=$phase_ok
    prefix_ok=0
    for receipt_file in system.reg user.reg; do
        if [[ -f "$prefix/$receipt_file" && ! -L "$prefix/$receipt_file" ]]; then state=file; elif [[ -e "$prefix/$receipt_file" || -L "$prefix/$receipt_file" ]]; then state=other; else state=absent; fi
        printf 'PREFIX_REGISTRY %s %s\n' "$receipt_file" "$state" >> "$lane/receipt.txt"
    done
    asset_mode="$mode"; [[ "$mode" != umu ]] || asset_mode=default
    if [[ -d "$prefix" && -f "$prefix/system.reg" && -f "$prefix/user.reg" && ! -L "$prefix/system.reg" && ! -L "$prefix/user.reg" ]] &&
       python3 "$source/scripts/ci/proton18-redist-stage-proof.py" prefix "$product" "$prefix" "$asset_mode" "$lane/prefix-assets.json" >> "$lane/receipt.txt"; then
        prefix_ok=1
    else overall=1; fi
    if [[ "$normal_ok" == 1 && "$prefix_ok" == 1 ]]; then
        echo "PROTON_PE${bits}_FRESH_PREFIX PASS" >> "$lane/receipt.txt"
    else
        echo "PROTON_PE${bits}_FRESH_PREFIX FAIL" >> "$lane/receipt.txt"; overall=1
        if [[ "$mode" == default ]]; then default_failed=1; fi
    fi
    # Direct Wine via the product's runinprefix verb: never initialize a new
    # prefix via this verb (init_session(false)); never launder run failure.
    if [[ "$mode" == default && "$prefix_ok" == 1 && "$normal_ok" == 1 ]]; then
        run_probe direct runinprefix proton18-direct.txt "${token}_direct$bits"
    elif [[ "$mode" == default ]]; then
        echo "DIRECT_LANE_SKIPPED_PREFIX_UNVERIFIED" >> "$lane/receipt.txt"
    fi
done
exit "$overall"
