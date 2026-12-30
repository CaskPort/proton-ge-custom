#!/usr/bin/env python3
"""Read-only admission of every direct and nested Gitlink in the exact HEAD tree."""
import argparse
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

OID=re.compile(r"[0-9a-f]{40}")
MAX_DEPTH=32
MAX_LINKS=4096

class PinError(Exception):
    pass

def need(ok, message):
    if not ok: raise PinError(message)

def git(root,*args):
    try:
        p=subprocess.run(["git","-c","core.fsmonitor=false","-C",os.fspath(root),*args],check=True,capture_output=True,timeout=30,env=os.environ|{"GIT_OPTIONAL_LOCKS":"0","GIT_NO_LAZY_FETCH":"1","GIT_TERMINAL_PROMPT":"0"})
    except (subprocess.SubprocessError,OSError) as exc:
        raise PinError(f"Git read failed at {root!s}: {args[0]}") from exc
    return p.stdout

def root_and_head(path):
    top=os.fsdecode(git(path,"rev-parse","--show-toplevel").rstrip(b"\n"))
    need(Path(top)==path,f"not the intended Git root: {path!s}")
    head=git(path,"rev-parse","--verify","HEAD^{commit}").decode("ascii").strip()
    need(OID.fullmatch(head),f"invalid HEAD at {path!s}")
    return head

def pristine(path):
    # Ignore each registered nested module here; it is independently verified.
    # Include ignored paths: a pre-existing generated file can alter a build.
    status=git(path,"status","--porcelain=v1","-z","--untracked-files=all","--ignored=matching","--ignore-submodules=all")
    need(not status,f"checkout is not pristine: {path!s}")

def gitlinks(path,head):
    raw=git(path,"ls-tree","-r","-z","--full-tree",head)
    need(len(raw)<=32*1024*1024,f"tree output exceeds bound: {path!s}")
    need(not raw or raw.endswith(b"\0"),f"truncated tree: {path!s}")
    found=set()
    for row in raw.split(b"\0")[:-1]:
        identity, name=row.split(b"\t",1)
        mode,kind,oid=identity.decode("ascii").split()
        if mode!="160000":continue
        rel=os.fsdecode(name)
        # Git paths are repository-relative POSIX paths; reject all ambiguous parts.
        parts=rel.split("/")
        need(all(p not in ("", ".", "..") for p in parts) and not PurePosixPath(rel).is_absolute(),f"invalid Gitlink path {rel!r}")
        need(kind=="commit" and OID.fullmatch(oid) and rel not in found,f"invalid Gitlink {rel!r}")
        found.add(rel)
        yield rel,oid

def verify(root,expected=None):
    root=Path(root).absolute()
    # Never accept a pathname resolving to a different physical checkout.
    need(root.resolve(strict=True)==root,"repository root is not a canonical directory")
    head=root_and_head(root)
    if expected is not None:need(OID.fullmatch(expected) and head==expected,"root HEAD differs from expected commit")
    seen={root};result=[]
    def visit(parent,parent_head,depth):
        need(depth<=MAX_DEPTH,"nested Gitlink depth exceeds bound")
        for rel,pin in gitlinks(parent,parent_head):
            child=parent/rel
            prefix=child.relative_to(root).as_posix()
            need(len(result)<MAX_LINKS,"recursive Gitlink count exceeds bound")
            try: resolved=child.resolve(strict=True)
            except OSError as exc: raise PinError(f"missing checkout {prefix!r}") from exc
            need(resolved==child and child.is_dir() and child not in seen,f"invalid checkout path {prefix!r}")
            actual=root_and_head(child)
            need(actual==pin,f"Gitlink mismatch {prefix!r}: expected {pin}, checked out {actual}")
            seen.add(child);result.append((prefix,pin));visit(child,pin,depth+1)
    visit(root,head,0)
    # A change to the parent's gitlink source during the scan invalidates the receipt.
    need(root_and_head(root)==head,"root HEAD changed during verification")
    pristine(root)
    for rel,pin in result:
        child=root/rel
        need(child.resolve(strict=True)==child and root_and_head(child)==pin,f"Gitlink changed during verification: {rel!r}")
        pristine(child)
    return head,result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--repo",type=Path,default=Path.cwd());p.add_argument("--expected-head")
    a=p.parse_args()
    try:
        head,rows=verify(a.repo,a.expected_head)
    except (PinError,OSError,ValueError) as exc:
        print(f"FAILED submodule admission: {exc}",file=sys.stderr);return 1
    for rel,pin in rows:print(f"GITLINK {pin} {rel!r}")
    print(f"SUBMODULE_PINS_VERIFIED root={head} count={len(rows)}")
    return 0
if __name__=="__main__":sys.exit(main())
