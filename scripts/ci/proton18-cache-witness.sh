#!/usr/bin/env bash
set -euo pipefail
[[ -n "${CCACHE_DIR:-}" && -d "$CCACHE_DIR" && "${CCACHE_DISABLE:-0}" != 1 ]]
ccache --version
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
# Unique source rules out a prior result; the same path/input is reused.
printf 'const char proton18_cache_probe[] = "%s";\n' "$(cat /proc/sys/kernel/random/uuid)" > "$tmp/probe.c"
export CCACHE_LOGFILE="$tmp/cache.log"
ccache cc -c "$tmp/probe.c" -o "$tmp/probe.o"
cp "$tmp/probe.o" "$tmp/first.o"
grep -Eq 'Result: (cache_miss|direct_cache_miss)' "$CCACHE_LOGFILE"
rm -f "$tmp/probe.o" "$CCACHE_LOGFILE"
ccache cc -c "$tmp/probe.c" -o "$tmp/probe.o"
cmp "$tmp/first.o" "$tmp/probe.o"
grep -Eq 'Result: (direct_cache_hit|preprocessed_cache_hit)' "$CCACHE_LOGFILE"
echo 'PROTON18_CCACHE_WITNESS miss-then-hit same SDK compiler output'
ccache -s
