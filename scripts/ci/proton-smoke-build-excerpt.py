#!/usr/bin/env python3
"""Extract bounded, redacted first and last actionable Make diagnostics."""

from collections import deque
import os
from pathlib import Path
import re
import sys

ANSI = re.compile(r"\x1b(?:\[[0-?]*[ -/]*[@-~]|\][^\x07]*\x07)")
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
CREDENTIAL = re.compile(
    r"(?i)\b(?:authorization|bearer|private[ _-]*key|password|passwd|"
    r"(?:github|gh|access|api|auth|refresh|session|oauth)[ _.-]*(?:token|key)|"
    r"set-cookie)\b|(?:^|\s)[A-Za-z_][A-Za-z0-9_]*=(?:['\"]?\S)"
)
TOKEN = re.compile(
    r"(?i)\b(?:github_pat_|gh[pousr]_|glpat-|AKIA|ASIA|xox[bpasr]-|"
    r"sk-(?:live-|proj-)?)[A-Za-z0-9_-]{8,}\b"
    r"|\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b"
    r"|\b(?:[0-9a-f]{32,}|[A-Za-z0-9_+/=-]{40,})(?![A-Za-z0-9_+/-])"
)
URL = re.compile(r"(?i)\b(?:https?|ssh|git|ftp)://\S+")
EMAIL = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
SOURCE = re.compile(
    r"^(?P<location>[A-Za-z0-9_+./()\\-]{1,200}:\d+(?::\d+)?):\s*"
    r"(?P<message>(?:fatal error|error):\s+.+)$", re.I,
)
RECOGNIZED = re.compile(
    r"^(?:g?make(?:\[\d+\])?:\s+\*{3}\s+|error(?:\[[A-Z0-9]+\])?:\s+|"
    r"fatal error:\s+|CMake Error(?: at [A-Za-z0-9_+./()\\:-]+)?:\s+|"
    r"[A-Za-z0-9_+./()\\:-]{1,160}:\s*"
    r"(?:fatal error|error|cannot|failed|undefined reference|not found|"
    r"no such file|multiple definition|duplicate symbol)\b).+$", re.I,
)

# The diagnostic emits only fixed phase names and bounded numeric/class tokens.
# Exact grammar keeps arbitrary path/registry/exception contents out of evidence.
PFX_MARKER = re.compile(
    r"^PROTON_DEFAULT_PFX "
    r"(?:(?:wineboot|wineserver-wait|dll-symlinks|drive-links|user-registry|system-registry) "
    r"(?:begin|ok|direct-exit -?\d{1,4}|pipe-drain (?:eof|deadline)|failed child-exit -?\d{1,4}|failed os-error [A-Za-z]{1,40} -?\d{1,4} "
    r"(?:wine|wineserver|user\.reg|system\.reg|other)|failed python-error [A-Za-z]{1,40})"
    r"|(?:after-wineboot|after-wineserver) (?:user\.reg|system\.reg) (?:file|other|absent))$"
)
PFX_WINE_CODES = (
    (re.compile(r"^wine: could not load (?:kernel32\.dll|ntdll\.dll), status ([0-9a-fA-F]{8})$"), "wine-loader-status"),
    (re.compile(r"^.*?error while loading shared libraries: ([A-Za-z0-9_.+-]{1,80}): cannot open shared object file"), "elf-shared-library-missing"),
    (re.compile(r"^wine: .*?failed to initialize.*$", re.I), "wine-initialize-failed"),
    (re.compile(r"^wineserver: .*?(?:permission denied|access denied).*$", re.I), "wineserver-permission-denied"),
)


def pfx_code(line):
    for regex, label in PFX_WINE_CODES:
        match = regex.search(line)
        if match:
            suffix = " " + TOKEN.sub("[redacted]", match.group(1)) if match.lastindex else ""
            return label + suffix
    return None

PFX_CHILD = re.compile(r"^PROTON_DEFAULT_PFX_CHILD (wineboot|wineserver-wait) (.{0,4096})$")
# Remove absolute build/host/Windows paths, quoted registry records, and
# credential-like content before retaining bounded child output.
ABSOLUTE_PATH = re.compile(r"(?:(?:[A-Za-z]:[\\/]|/(?!/))[^\s'\";,<>]+)")
REGISTRY_LINE = re.compile(r"^(?:WINE REGISTRY|REGEDIT|Windows Registry Editor|\[|\"|@=|[A-Z]+_LOCAL_MACHINE|HKEY_)", re.I)
CHILD_PREFIX = re.compile(r"^(?:wine(?:64|boot|server|-preloader)?(?::|\b)|(?:[0-9a-f]{4,8}:)?(?:err|warn|fixme|trace):|(?:[A-Za-z0-9_.+-]+: )?error while loading shared libraries:|(?:[A-Za-z0-9_.+-]+: )?cannot open shared object file)", re.I)


def safe_child(raw):
    line = CONTROL.sub("", ANSI.sub("", raw[:4096])).strip()
    if not line or REGISTRY_LINE.search(line) or CREDENTIAL.search(line) or "-----BEGIN " in line:
        return None
    if not CHILD_PREFIX.search(line):
        return None
    line = URL.sub("[redacted URL]", line)
    line = EMAIL.sub("[redacted identifier]", line)
    line = ABSOLUTE_PATH.sub("[redacted path]", line)
    line = TOKEN.sub("[redacted token]", line)
    return line[:280]


def safe_line(raw):
    line = CONTROL.sub("", ANSI.sub("", raw[:4096].rstrip())).strip()
    if not line or CREDENTIAL.search(line) or "-----BEGIN " in line:
        return None
    line = URL.sub("[redacted URL]", line)
    line = EMAIL.sub("[redacted identifier]", line)
    for variable, marker in (("GITHUB_WORKSPACE", "."), ("RUNNER_TEMP", "<runner-temp>")):
        prefix = os.environ.get(variable)
        if prefix and len(prefix) > 3:
            line = line.replace(prefix.rstrip("/") + "/", marker + "/")
    match = SOURCE.fullmatch(line)
    if match:
        where = match["location"]
        if where.startswith(("/", "\\")):
            where = "<absolute-path>/" + where.replace("\\", "/").rsplit("/", 1)[-1]
        selected = TOKEN.sub("[redacted]", where) + ": " + TOKEN.sub("[redacted]", match["message"])
    elif RECOGNIZED.fullmatch(line):
        selected = TOKEN.sub("[redacted]", line)
    else:
        return None
    return selected[:280]


def extract(path):
    first, tail = [], deque(maxlen=18)
    phases, pfx_codes = deque(maxlen=40), deque(maxlen=20)
    child_lines = deque(maxlen=24)
    child_counts = {"wineboot": [0, 0], "wineserver-wait": [0, 0]}
    active_phase = False
    with path.open(encoding="utf-8", errors="replace") as log:
        for number, line in enumerate(log, 1):
            clean = CONTROL.sub("", ANSI.sub("", line[:4096].rstrip())).strip()
            if PFX_MARKER.fullmatch(clean):
                phases.append((number, clean))
                active_phase = clean.endswith(" begin") and clean.split()[1] in ("wineboot", "wineserver-wait")
            elif (child := PFX_CHILD.fullmatch(clean)) is not None:
                name, value = child.groups()
                child_counts[name][0] += 1
                detail = safe_child(value)
                if detail is not None:
                    child_counts[name][1] += 1
                    child_lines.append((number, name, detail))
                    if (code := pfx_code(value)) is not None:
                        pfx_codes.append((number, code))
            elif active_phase and not CREDENTIAL.search(clean) and (code := pfx_code(clean)) is not None:
                pfx_codes.append((number, code))
            if not clean.startswith("PROTON_DEFAULT_PFX_CHILD ") and (detail := safe_line(line)) is not None:
                if len(first) < 20:
                    first.append((number, detail))
                tail.append((number, detail))
    print("Hosted Proton Make failure excerpt (filtered diagnostics only).")
    if phases:
        print("\nDefault-prefix phase witnesses (fixed markers only):")
        for number, marker in phases:
            print(f"{number}: {marker}")
        for name, (total, safe) in child_counts.items():
            if total:
                print(f"PROTON_DEFAULT_PFX child {name} lines {total} safe {safe}")
        for number, name, detail in child_lines:
            print(f"{number}: PROTON_DEFAULT_PFX child {name}: {detail}")
        for number, code in pfx_codes:
            print(f"{number}: PROTON_DEFAULT_PFX code {code}")
    if not first:
        print("No safe recognized diagnostics; see the hosted Make step log.")
        return
    print("\nFirst actionable diagnostics:")
    for number, detail in first:
        print(f"{number}: {detail}")
    tail = [(number, detail) for number, detail in tail if number > first[-1][0]]
    if tail:
        print("\nFinal actionable diagnostics (not a raw log tail):")
        for number, detail in tail:
            print(f"{number}: {detail}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: proton-smoke-build-excerpt.py MAKE_LOG")
    extract(Path(sys.argv[1]))
