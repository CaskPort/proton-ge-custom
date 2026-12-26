#!/usr/bin/env python3
"""Accept only exact baseline ENOSYS signature or full positive post-fix receipt."""
import argparse
from collections import Counter
from pathlib import Path
import re

PHASES = ('listener','bind','listen','client','connect','accept','write','read')
FLAGS = ('plain','cloexec')

def classify(lines, baseline):
    if any(not line or len(line)>200 for line in lines):
        return False
    expected = ['CONTAINER_APPARMOR docker-default enforce']
    for bits in ('64','32'):
        expected.append(f'SOCKET_COMPILE bits={bits} exit=0')
        expected.append(f'UNIX_SOCKET_CONTEXT bits={bits} libc=2.41 seccomp=2')
        failed = baseline and bits == '32'
        for flags in FLAGS:
            for phase in (('listener',) if failed else PHASES):
                expected.append(f'UNIX_SOCKET bits={bits} route=libc flags={flags} phase={phase} errno={38 if failed else 0} result={"fail" if failed else "pass"}')
        expected.append(f'SOCKET_RUN bits={bits} exit={1 if failed else 0}')
    expected.append(f'CONTAINER_EXIT {1 if baseline else 0}')
    return lines == expected

if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode', choices=['baseline','fixed'])
    p.add_argument('receipt',type=Path)
    a=p.parse_args()
    if a.receipt.stat().st_size>10000: raise SystemExit('invalid receipt size')
    if not classify(a.receipt.read_text().splitlines(), a.mode=='baseline'):
        raise SystemExit('receipt deviates from expected signature')
    print('SOCKET_RESULT',a.mode,'PASS')
