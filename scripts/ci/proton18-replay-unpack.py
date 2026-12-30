#!/usr/bin/env python3
"""Verify the sealed diagnostic artifact, then safely reconstruct its public runtime."""
import argparse
import collections
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import sys
import time
import tarfile
import zipfile

spec = importlib.util.spec_from_file_location("producer", Path(__file__).with_name("proton18-preprefix-archive.py"))
producer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(producer)
ARCHIVE = "proton18-preprefix-runtime.tar.gz"
MANIFEST = "provenance.json"
EVIDENCE = "proton-smoke-make-excerpt.txt"
EXPECTED = {"repository":"CaskPort/proton-ge-custom","head":"1781ceb22eb1309fab689caf40adbf0f2377970c",
            "tree":"35b5e912fbe48a3ce40a0734f1a5e16f779bb19d","wine_gitlink":"c58c5af3568aad567ba0c10b72c75976618e33e5",
            "run_id":51955897061,"run_attempt":1,"runner":"github-hosted"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def unzip(zip_path, output, expected_members, digest):
    require(producer.sha256(zip_path)==digest, "outer ZIP digest mismatch")
    with zipfile.ZipFile(zip_path) as z:
        infos=z.infolist()
        require(len(infos)==len(expected_members) and {i.filename for i in infos}==set(expected_members), "unexpected ZIP members")
        for i in infos:
            require(not i.is_dir() and i.file_size<=expected_members[i.filename], "oversized ZIP member")
            with z.open(i) as src,(output/i.filename).open("xb") as dst:
                shutil.copyfileobj(src,dst)

def member_name(name):
    p=PurePosixPath(name)
    require(name==str(p) and not p.is_absolute() and ".." not in p.parts and p.parts[0]=="files" and producer.allowed(PurePosixPath(*p.parts[1:])), "invalid archive path")
    return p

def extract(archive, output, manifest):
    require(archive.stat().st_size==manifest["archive_size"] and producer.sha256(archive)==manifest["archive_sha256"],"inner archive digest/size mismatch")
    require(0<manifest["members"]<100000 and 0<manifest["source_regular_bytes"]<10*1024**3,"archive limits")
    entries={}; links=[]; dirs=[]; nr=ns=nb=0
    with tarfile.open(archive, "r:gz") as tar:
        for item in tar:
            name=member_name(item.name); target=output.joinpath(*name.parts)
            require(name not in entries and len(entries)<manifest["members"],"duplicate/excess archive member")
            require(all(entries.get(parent) not in ("file","link") for parent in name.parents),"non-directory archive parent")
            require(item.mode & ~0o777 == 0,"unsafe archive mode")
            if item.isdir():
                target.mkdir(parents=True,exist_ok=True); dirs.append((target,item.mode)); entries[name]="dir"
            elif item.isreg():
                entries[name]="file"
                nr+=1;nb+=item.size
                require(nb<=manifest["source_regular_bytes"],"archive byte budget exceeded")
                target.parent.mkdir(parents=True,exist_ok=True)
                with tar.extractfile(item) as src,target.open("xb") as dst: shutil.copyfileobj(src,dst)
                target.chmod(item.mode)
            elif item.issym() or item.islnk():
                entries[name]="link"
                raw=item.linkname
                require(not PurePosixPath(raw).is_absolute(),"absolute archive link")
                dest=member_name(posixpath.normpath(str(name.parent/raw)) if item.issym() else raw)
                ns+=int(item.issym()); links.append((name,target,dest,raw,item.issym()))
            else: raise ValueError("unsupported archive member")
    require((len(entries),nr,ns,nb)==(manifest["members"],manifest["regular_members"],manifest["symlink_members"],manifest["source_regular_bytes"]),"archive manifest counts mismatch")
    for name in entries:
        require(all(entries.get(parent) not in ("file","link") for parent in name.parents),"archive path beneath link/file")
    for name,target,dest,raw,symlink in links:
        target.parent.mkdir(parents=True,exist_ok=True)
        if symlink:
            target.symlink_to(raw)
        else:
            require(entries.get(dest)=="file","hardlink target not regular")
            os.link(output.joinpath(*dest.parts),target)
    files=(output/"files").resolve()
    for name,target,dest,raw,symlink in links:
        if symlink:
            final=target.resolve(strict=False)
            require(final.is_relative_to(files) and producer.allowed(PurePosixPath(*final.relative_to(files).parts)),"unsafe resolved archive symlink")
    for p,mode in sorted(dirs,key=lambda pair:len(pair[0].parts),reverse=True):p.chmod(mode)
    for name in ("wine","wineserver"):
        witness=manifest["executables"][name];p=files/"bin"/name
        if witness["state"]=="absent-or-not-file":
            require(not p.is_file(),"launcher witness disagreement")
        else:
            require(witness["state"]=="file" and p.is_file() and p.resolve().is_relative_to(files),"launcher missing")
            with p.open("rb") as f: magic=f.read(4)
            fmt="ELF" if magic==b"\x7fELF" else "script" if magic.startswith(b"#!") else "other"
            require(producer.sha256(p)==witness["sha256"] and bool(p.stat().st_mode&0o111)==witness["executable"] and fmt==witness["format"],"launcher hash/mode/format mismatch")

def verify(bundle, receipt, extracted, expected, outer, evidence_outer):
    extracted.mkdir(exist_ok=False,parents=True)
    unzip(bundle,extracted,{ARCHIVE:2*1024**3,MANIFEST:65536},outer)
    unzip(receipt,extracted,{EVIDENCE:65536},evidence_outer)
    m=json.loads((extracted/MANIFEST).read_text())
    require(all(m.get(k)==v for k,v in expected.items()),"source provenance mismatch")
    require(m.get("status")=="UNVERIFIED_PRE_PREFIX_RUNTIME_ONLY" and m.get("excluded_prefix") is True and m.get("not_a_release") is True and m.get("wineboot_exit")==1 and m.get("archive")==ARCHIVE,"wrong evidence type")
    evidence=(extracted/EVIDENCE).read_text()
    require(producer.sha256(extracted/EVIDENCE)==m["evidence_sha256"],"evidence hash mismatch")
    for marker in ("wineboot begin","wineboot direct-exit 1","wineboot pipe-drain deadline","wineboot failed child-exit 1"):
        require(re.search(r"(?m)^\d+: PROTON_DEFAULT_PFX "+re.escape(marker)+r"$",evidence),"missing exact historical failure marker "+marker)
    require("wineserver-wait begin" not in evidence,"unexpected historical phase")
    extract(extracted/ARCHIVE,extracted,m)
    print("VERIFIED outer ZIP, inner archive, evidence hash, historical direct-exit 1 and launcher witnesses")
    print("Archive members",m["members"],"regular",m["regular_members"],"symlink",m["symlink_members"])
    return m

def identity(path):
    # /proc stat field 22, after the final ')' which may occur in comm.
    fields=(path/"stat").read_text().rsplit(")",1)[1].split()
    return (path.name,fields[19])

def snapshot_identities(proc):
    result=set()
    for path in proc.iterdir():
        if path.name.isdecimal():
            try:result.add(identity(path))
            except (OSError,IndexError,ValueError):continue
    return result

def scan_prefix_processes(proc, prefix, runtime, uid, before=frozenset()):
    """Preexisting PID+starttime is not a new replay descendant; never ignore an exact match."""
    live=unknown=preexisting=0
    runtime=Path(runtime).resolve()
    env_marker=b"WINEPREFIX="+os.fsencode(prefix)
    for path in proc.iterdir():
        if not path.name.isdecimal():continue
        try:
            status=(path/"status").read_text(errors="replace")
            ids=re.search(r"(?m)^Uid:\s+(\d+)\s+(\d+)",status)
            state=re.search(r"(?m)^State:\s+(\S)",status)
            if not ids or uid not in (int(ids[1]),int(ids[2])) or (state and state[1] in ("Z","X")):continue
            exe_raw=os.readlink(path/"exe")
            exe=Path(exe_raw.removesuffix(" (deleted)"))
            if exe.is_absolute() and exe.is_relative_to(runtime):
                live+=1;continue
            if env_marker in (path/"environ").read_bytes().split(b"\0"):
                live+=1
        except OSError:
            # An exiting process may vanish while inspected. Otherwise use
            # PID + kernel starttime, never PID alone, to classify preexisting
            # opaque processes. A new opaque process still blocks replay.
            try:
                status=(path/"status").read_text(errors="replace")
                ids=re.search(r"(?m)^Uid:\s+(\d+)\s+(\d+)",status)
                state=re.search(r"(?m)^State:\s+(\S)",status)
                if ids and uid not in (int(ids[1]),int(ids[2])):continue
                if state and state[1] in ("Z","X"):continue
            except (FileNotFoundError,ProcessLookupError):continue
            except OSError:
                try:
                    if path.stat().st_uid!=uid:continue
                except (FileNotFoundError,ProcessLookupError):continue
                except OSError:pass
            try:
                if identity(path) in before:preexisting+=1;continue
            except (FileNotFoundError,ProcessLookupError):
                if not path.exists():continue
            except (OSError,IndexError,ValueError):pass
            unknown+=1
    return live,unknown,preexisting

def summarize_trace(directory):
    marker=b"wine: socket : Function not implemented"
    raw=(directory/"raw.log").read_bytes()
    found=collections.Counter(); contexts=collections.Counter()
    for path in directory.glob("syscall.*"):
        current=False
        for line in path.read_text(errors="replace").splitlines():
            # strace -n / -i prefixes are bounded bracket fields; never emit IP.
            prefixes=re.findall(r"^\s*(?:\[([^\]]+)\])",line)
            nr=None
            while line.lstrip().startswith("[") and (p:=re.match(r"^\s*\[([^\]]+)\]\s*",line)):
                token=p[1].strip()
                if token.isdecimal() and len(token)<=6:nr=token
                if not re.fullmatch(r"[0-9a-fA-F ?]+",token):break
                line=line[p.end():]
            if line.lstrip().startswith(">"):
                if current:
                    for module in ("ntdll.so","libc.so.6","wine","wineserver"):
                        if re.search(r"/"+re.escape(module)+r"(?:\(|\s|$)",line):contexts[("STACK_MODULE",module)]+=1;break
                continue
            current=False
            m=re.search(r"runs in (32|64) bit mode",line)
            if m:contexts[("TRACE_ABI_BITS",m[1])]+=1
            err=re.search(r"= -1 ([A-Z][A-Z0-9_]+)\b",line)
            call=re.match(r"^(socket|socketpair|socketcall|connect|bind|listen|accept|accept4|getsockopt|setsockopt|sendmsg|recvmsg|shutdown)\(",line)
            if not (err and call): continue
            fields=(call[1],err[1])
            # Strictly known symbolic socket family/type/protocol or number.
            args=re.match(r"^(?:socket|socketpair)\(((?:AF|PF)_[A-Z0-9_]+|\d+),\s*(SOCK_[A-Z0-9_]+(?:\|SOCK_[A-Z0-9_]+)*|\d+),\s*(IPPROTO_[A-Z0-9_]+|\d+)(?:,|\))",line)
            if args: fields=(call[1],*args.groups(),err[1])
            found[fields]+=1
            if call[1] in ("socket","socketcall","socketpair") and err[1]=="ENOSYS":
                current=True
                if nr is not None:contexts[("TRACE_ENOSYS_NR",nr)]+=1
    with (directory/"trace-summary.txt").open("w") as f:
        print("TRACE_FILES",len(list(directory.glob("syscall.*"))),file=f)
        print("TRACE_WINE_SOCKET_ENOSYS","yes" if marker in raw.splitlines() else "no",file=f)
        for fields,n in sorted(found.items())[:100]:print("TRACE_ERRNO",*fields,"count",n,file=f)
        for fields,n in sorted(contexts.items())[:50]:print(*fields,"count",n,file=f)

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--trace-summary":
        summarize_trace(Path(sys.argv[2]));sys.exit(0)
    if len(sys.argv)>1 and sys.argv[1]=="--snapshot-proc":
        Path(sys.argv[2]).write_text(json.dumps(sorted(snapshot_identities(Path("/proc")))));sys.exit(0)
    if len(sys.argv)>1 and sys.argv[1]=="--check-quiescence":
        prefix,runtime,snapshot=sys.argv[2:]
        before={tuple(pair) for pair in json.loads(Path(snapshot).read_text())}
        # Two bounded passes after kill/wait to catch exit races.
        first=scan_prefix_processes(Path("/proc"),prefix,runtime,os.getuid(),before)
        time.sleep(.1)
        second=scan_prefix_processes(Path("/proc"),prefix,runtime,os.getuid(),before)
        live,unknown,preexisting=(max(first[i],second[i]) for i in range(3))
        print("PREFIX_PROC_QUIESCENCE",f"live={live}",f"unknown={unknown}",f"preexisting_opaque={preexisting}")
        sys.exit(1 if live or unknown else 0)
    p=argparse.ArgumentParser()
    p.add_argument("bundle",type=Path);p.add_argument("receipt",type=Path);p.add_argument("extracted",type=Path)
    a=p.parse_args()
    verify(a.bundle,a.receipt,a.extracted,EXPECTED,
           "1697b469bb49b49d33aaedc6a16ab779e7ba2a42eef5c64fbe3dd070f2ba19e2",
           "ac346d66725a9e6eaa30ca2fbba0cf9b92eb27f017821b5d3f74e0fb6de985cc")
