#!/usr/bin/env python3
"""Bounded actionable stdout/stderr receipt; never publish unfiltered runtime logs."""
from collections import deque
import importlib.util
from pathlib import Path
import re
import sys

spec=importlib.util.spec_from_file_location("filter",Path(__file__).with_name("proton22-replay-build-excerpt.py"))
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
FRAME=re.compile(r'^File "([^"]+)", line (\d{1,6}), in ([A-Za-z0-9_<>.]{1,80})$')
EXCEPTION=re.compile(r'^(?:[A-Za-z_][A-Za-z0-9_.]{0,80}\.)?(?:[A-Za-z][A-Za-z0-9_]{0,70}(?:Error|Exception)|Exception|SystemExit|KeyboardInterrupt):')
RUNTIME=re.compile(r'^(?:Proton(?:Fixes)?(?::|\b)|protonfixes(?:\b|:)|xvfb-run(?::|\b)|Xvfb(?::|\b)|xauth(?::|\b)|Fatal server error:|wine(?:64|boot|server|-preloader)?(?::|\b)|(?:[0-9a-f]{4,8}:)?(?:err|warn|fixme):|(?:[A-Za-z0-9_.+-]+: )?error while loading shared libraries:|/[^\s:]+: (?:error|cannot|fatal))',re.I)
QUOTED_PATH=re.compile(r"""(?:"[^"\n]*[/\\][^"\n]*"|'[^'\n]*[/\\][^'\n]*')""")
SENTINEL=re.compile(r'^PROTON18_PE_BITS=(?:32|64) TOKEN=P18_[0-9]+_[0-9]+$')

def select(raw):
    line=f.CONTROL.sub("",f.ANSI.sub("",raw[:4096])).strip()
    if SENTINEL.fullmatch(line):return line
    if not line or f.CREDENTIAL.search(line) or f.REGISTRY_LINE.search(line) or "-----BEGIN " in line:return None
    if line=="Traceback (most recent call last):":return line
    if (m:=FRAME.fullmatch(line)):
        base=m[1].replace("\\","/").rsplit("/",1)[-1]
        if re.fullmatch(r"[A-Za-z0-9_.+-]{1,80}",base) and not f.TOKEN.search(base):
            return f"File <path>/{base}, line {m[2]}, in {m[3]}"
        return f"File <redacted>, line {m[2]}, in {m[3]}"
    if not (EXCEPTION.match(line) or RUNTIME.match(line) or f.RECOGNIZED.fullmatch(line)):return None
    line=f.URL.sub("[redacted URL]",line)
    line=f.EMAIL.sub("[redacted identifier]",line)
    line=QUOTED_PATH.sub("[redacted path]",line)
    line=f.ABSOLUTE_PATH.sub("[redacted path]",line)
    line=f.TOKEN.sub("[redacted token]",line)
    return line[:280]

def extract(path, label):
    first=[];tail=deque(maxlen=30);total=matched=0
    with path.open(encoding="utf-8",errors="replace") as stream:
        for number,line in enumerate(stream,1):
            total+=1
            if (detail:=select(line)) is not None:
                matched+=1
                if len(first)<20:first.append((number,detail))
                tail.append((number,detail))
    print(f"{label}: lines={total} recognized={matched}")
    for number,detail in first:print(f"{number}: {detail}")
    last=first[-1][0] if first else 0
    for number,detail in tail:
        if number>last:print(f"{number}: {detail}")
    if not first:print("No recognized safe diagnostics; underlying failure remains unknown")

if __name__=="__main__":
    if len(sys.argv)!=3:raise SystemExit("usage: stdout.log stderr.log")
    extract(Path(sys.argv[1]),"stdout")
    extract(Path(sys.argv[2]),"stderr")
