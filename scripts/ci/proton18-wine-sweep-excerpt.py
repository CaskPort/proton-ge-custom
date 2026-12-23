#!/usr/bin/env python3
"""Bounded diagnostics from a single ABI; never publish raw build logs."""
from collections import Counter
from pathlib import Path
import re
import runpy
import sys

filter_source = runpy.run_path(str(Path(__file__).with_name("proton-smoke-build-excerpt.py")))
safe_line = filter_source["safe_line"]
source = filter_source["SOURCE"]
counts = Counter()
omitted = 0
cap = 100
skips = 0
with Path(sys.argv[1]).open(encoding="utf-8", errors="replace") as log:
    for line in log:
        if "not remade because of errors" in line:
            skips += 1
        detail = safe_line(line)
        if detail is None:
            # A missing executable can explain exit 127 without exposing a raw command.
            missing = re.fullmatch(r"\s*(?:g?make(?:\[\d+\])?:|/bin/(?:ba)?sh: (?:\d+:)?)\s+"
                    r"([A-Za-z0-9_+.-]{1,80}): (?:command not found|not found|No such file or directory)\s*", line)
            if missing and not filter_source["CREDENTIAL"].search(missing[1]) and not filter_source["TOKEN"].search(missing[1]):
                detail = "missing executable: " + missing[1]
        if detail is None:
            continue
        # Include dependency/link/download failures as distinct from source errors.
        kind = "source" if source.fullmatch(detail) else "other"
        key = (kind, detail)
        if key in counts or len(counts) < cap:
            counts[key] += 1
        else:
            omitted += 1
for (kind, detail), count in counts.items():
    print(f"{kind} x{count}: {detail}")
print(f"dependency_skip_lines={skips}; omitted_lines={omitted}; unique_listed={len(counts)}")
