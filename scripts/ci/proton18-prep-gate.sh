#!/usr/bin/env bash
# Diagnostic full-redist preflight only, from exact Proton repo root.
set -euo pipefail
log="$(mktemp "${RUNNER_TEMP:?}/proton18-prep.XXXXXX")"
summary="$RUNNER_TEMP/proton18-prep-summary.txt"
trap 'rm -f -- "$log"' EXIT
set +e
./patches/protonprep-valve-staging.sh 2>&1 | tee "$log"
statuses=("${PIPESTATUS[@]}")
set -e
prep_rc="${statuses[0]}"
tee_rc="${statuses[1]}"
# Explicit terminal markers are different from git-apply messages before GNU fallback.
# Restrict printed names to expected relative patch paths; bound output, not detection.
marker_rc=0
python3 - "$log" "$prep_rc" "$tee_rc" > "$summary" <<'PY' || marker_rc=$?
import collections
import re
import sys

path, prep_rc, tee_rc = sys.argv[1:]
counts = collections.Counter()
pattern = re.compile(r'^(FAILED (?:patch|dir)|OBSOLETE patch)=(\S+)')
allowed = re.compile(r'(?:\.\./){0,2}patches/[A-Za-z0-9._/+\-]+\Z')
with open(path, encoding="utf-8", errors="replace") as stream:
    for line in stream:
        match = pattern.match(line)
        if match:
            category, target = match.groups()
            safe = (target if allowed.fullmatch(target) and len(target) <= 240
                    and '..' not in target[target.index('patches/'):].split('/')
                    else '[redacted]')
            counts[category, safe] += 1
print(f"prep_exit={prep_rc}; tee_exit={tee_rc}; explicit_terminal_markers={sum(counts.values())}")
for (kind, name), count in counts.most_common(30):
    print(f"{kind}={name} count={count}")
print(f"omitted_distinct_markers={max(0, len(counts)-30)}")
sys.exit(bool(counts))
PY

loader_rc=0
grep -Eq '^UNIX_LIBS[[:space:]]*=[[:space:]]*-lopenxr_loader$' \
    wine/dlls/wineopenxr/Makefile.in || loader_rc=$?
printf 'copied_wineopenxr_loader_check_exit=%s\n' "$loader_rc" >> "$summary"
cat "$summary"
(( prep_rc == 0 && tee_rc == 0 && marker_rc == 0 && loader_rc == 0 ))
