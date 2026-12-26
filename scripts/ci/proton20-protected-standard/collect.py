#!/usr/bin/env python3
"""Collect bounded safe diagnostics without writing or retaining raw Make output."""
from collections import deque
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

# Limit each logical line independently; always drain overlong lines.
MAX_LINE = 65536

def collect(stream, redactor):
    first, tail = [], deque(maxlen=18)
    digest = hashlib.sha256()
    rows = bytes_seen = overlong = count = 0
    indicators = dict.fromkeys(('no_space','oom','timeout','permission','undefined_reference','make_error'), 0)
    patterns = dict(zip(indicators, (r'No space left on device',r'(?:out of memory|Killed signal terminated program|oom-kill)',r'(?:timed out|TimeoutExpired)',r'(?:Permission denied|Operation not permitted)',r'undefined reference',r'\b(?:g?make)(?:\[\d+\])?:\s+\*\*\*')))
    while chunk := stream.readline(MAX_LINE + 1):
        rows += 1
        bytes_seen += len(chunk)
        digest.update(chunk)
        if len(chunk) > MAX_LINE:
            overlong += 1
            while not chunk.endswith(b'\n') and (chunk := stream.readline(MAX_LINE + 1)):
                bytes_seen += len(chunk)
                digest.update(chunk)
            continue
        raw = chunk.decode('utf-8', errors='replace')
        for name, pattern in patterns.items():
            indicators[name] += bool(re.search(pattern, raw, re.I))
        if (safe := redactor.safe_line(raw)) is not None:
            count += 1
            line = {'line': rows, 'text': safe}
            if len(first) < 20:
                first.append(line)
            tail.append(line)
    return {'bytes': bytes_seen, 'logical_lines': rows, 'oversize_lines': overlong,
            'sha256': digest.hexdigest(), 'recognized': count, 'indicators': indicators,
            'first': first, 'final': [line for line in tail if not first or line['line'] > first[-1]['line']]}

def main():
    p = argparse.ArgumentParser()
    p.add_argument('redactor', type=Path)
    p.add_argument('receipt', type=Path)
    args = p.parse_args()
    spec = importlib.util.spec_from_file_location('redactor', args.redactor)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    receipt = collect(sys.stdin.buffer, mod)
    temporary = args.receipt.with_suffix('.tmp')
    temporary.write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
    temporary.replace(args.receipt)

if __name__ == '__main__':
    main()
