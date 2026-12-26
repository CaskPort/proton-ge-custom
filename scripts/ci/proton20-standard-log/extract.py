#!/usr/bin/env python3
"""Authenticate and filter one failed hosted job. Never emit/store raw excerpts."""
from collections import deque, Counter
import datetime as dt
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

REPO_ID=1389971584
REPO="CaskPort/proton-ge-custom"
HEAD="db0423602c57f72b0f4543104abb45cd6e339310"
BASE="75e2e7034c24f4adb83a5dd49e279a46ee2e76c9"
MERGE="ee00158e6a685e3430ee1f92ce0a4f80d970ee62"
BRANCH="dot/fix-proton18-clean-external-build"
BASE_BRANCH="diag/p9-winepulse-8cd755ee"
RUN=51989186598
JOB=160743331586
MAKE="Make devel-base-20261209-25-gee00158e-dot-fix-proton18-clean-external-build"
JOB_NAME="Build / Build devel-base-20261209-25-gee00158e-dot-fix-proton18-clean-external-build"
FILTER_BLOB="3e196458a205b02c27b8438b081ca40b84c87beb"
MAX_BYTES=1024*1024**2
MAX_LINE=64*1024
TIME=re.compile(rb"^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,9})?Z) (.*)$")
EXIT=re.compile(r"^##\[error\]Process completed with exit code (\d+)\.?$")
# Static indicators only: no substring of the log is emitted by these rules.
SIGNALS={
    "no_space": re.compile(r"\bNo space left on device\b",re.I),
    "out_of_memory": re.compile(r"\b(?:out of memory|oom-kill|cannot allocate memory)\b",re.I),
    "segmentation_fault": re.compile(r"\bSegmentation fault\b",re.I),
    "undefined_reference": re.compile(r"\bundefined reference\b",re.I),
    "duplicate_symbol": re.compile(r"\b(?:multiple definition|duplicate symbol)\b",re.I),
    "no_such_file": re.compile(r"\bNo such file or directory\b",re.I),
    "enosys": re.compile(r"\b(?:ENOSYS|Function not implemented)\b",re.I),
    "eperm": re.compile(r"\b(?:EPERM|Operation not permitted)\b",re.I),
    "permission_denied": re.compile(r"\bPermission denied\b",re.I),
    "wineserver_socket": re.compile(r"\bwineserver:.*(?:socket|connect)",re.I),
    "wine_start_failure": re.compile(r"\bwine:.*(?:failed|could not load|could not open)",re.I),
    "docker_failure": re.compile(r"\b(?:docker: Error response from daemon|Cannot connect to the Docker daemon)\b",re.I),
    "network_failure": re.compile(r"\b(?:Connection timed out|Connection reset by peer|Could not resolve host|TLS handshake timeout)\b",re.I),
}
def req(value):
    if not value:
        raise ValueError("identity or evidence check failed")
def stamp(value):
    req(isinstance(value,str) and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,9})?Z",value))
    return dt.datetime.fromisoformat(value.replace("Z","+00:00"))
def provenance(run,job):
    req(run["id"]==RUN and run["workflow_id"]==446859951 and run["run_number"]==19
        and run["event"]=="pull_request" and run["run_attempt"]==1
        and run["status"]=="completed" and run["conclusion"]=="failure"
        and run["head_sha"]==HEAD and run["head_branch"]==BRANCH
        and run["repository"]["id"]==run["head_repository"]["id"]==REPO_ID
        and run["repository"]["full_name"]==run["head_repository"]["full_name"]==REPO
        and run["path"]==".github/workflows/smoke.yml")
    prs=run["pull_requests"]
    req(len(prs)==1 and prs[0]["number"]==20)
    p=prs[0]
    req(p["head"]["sha"]==HEAD and p["head"]["ref"]==BRANCH and p["head"]["repo"]["id"]==REPO_ID
        and p["base"]["sha"]==BASE and p["base"]["ref"]==BASE_BRANCH and p["base"]["repo"]["id"]==REPO_ID)
    req(job["id"]==JOB and job["run_id"]==RUN and job["run_attempt"]==1
        and job["head_sha"] in (HEAD,MERGE)
        and job["status"]=="completed" and job["conclusion"]=="failure"
        and job["name"]==JOB_NAME)
    steps=job["steps"]
    req(len({s["name"] for s in steps})==len(steps))
    rows={s["name"]:s for s in steps}
    for name,num,result in (
        ("Patch",6,"success"),("Configure",7,"success"),(MAKE,8,"failure"),
        ("Upload filtered Make failure evidence",9,"skipped"),("Save cache",10,"success")):
        r=rows[name]
        req(r["number"]==num and r["status"]=="completed" and r["conclusion"]==result)
    start,finish=map(stamp,(rows[MAKE]["started_at"],rows[MAKE]["completed_at"]))
    req(stamp(job["started_at"])<=start<finish<=stamp(job["completed_at"]))
    # API step timestamps have seconds resolution; retain a +/- one-second
    # documented boundary allowance and distinguish boundary rows explicitly.
    return start,finish
def filter_module(path):
    raw=path.read_bytes()
    # Git blob hash is pinned independently from checkout provenance.
    req(hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==FILTER_BLOB)
    spec=importlib.util.spec_from_file_location("pinned_filter",path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
def scan(path,start,finish,safe_line):
    req(0<path.stat().st_size<=MAX_BYTES and path.is_file() and not path.is_symlink())
    first,tail=[],deque(maxlen=18)
    counts=Counter()
    signal_rows={name:[] for name in SIGNALS}
    count=0; matched=0; seen_before=False; seen_after=False; step_rows=0
    raw_hash=hashlib.sha256(); total=0; overlong=0; exit_codes=[]; boundaries=0
    with path.open("rb") as stream:
        while block:=stream.readline(MAX_LINE+1):
            count+=1
            size=len(block); total+=size; raw_hash.update(block)
            if len(block)>MAX_LINE and not block.endswith(b"\n"):
                overlong+=1
                while not block.endswith(b"\n"):
                    block=stream.readline(MAX_LINE+1)
                    if not block: break
                    total+=len(block); raw_hash.update(block)
                    req(total<=MAX_BYTES)
                continue
            req(total<=MAX_BYTES)
            line=TIME.fullmatch(block.rstrip(b"\r\n"))
            if line is None: continue
            matched+=1
            when=stamp(line[1].decode("ascii"))
            if when<start: seen_before=True
            if when>finish: seen_after=True
            in_strict_window=start<=when<=finish
            if not(start-dt.timedelta(seconds=1)<=when<=finish+dt.timedelta(seconds=1)):continue
            step_rows+=1
            detail=line[2].decode("utf-8","replace")
            if not in_strict_window: boundaries+=1
            if in_strict_window:
                if (m:=EXIT.fullmatch(detail)) is not None:
                    exit_codes.append(int(m[1]))
                for label,pattern in SIGNALS.items():
                    if pattern.search(detail):
                        counts[label]+=1
                        if len(signal_rows[label])<3: signal_rows[label].append(count)
            selected=safe_line(detail)
            if selected is not None:
                row={"line":count,"within_make_interval":in_strict_window,"diagnostic":selected}
                if len(first)<20:first.append(row)
                tail.append(row)
    req(total==path.stat().st_size and count>0 and matched>0 and step_rows>0 and seen_before and seen_after)
    strict=[r for r in first if r["within_make_interval"]]+[r for r in tail if r["within_make_interval"]]
    req(len(exit_codes)<=1 and all(0<code<=255 for code in exit_codes))
    substantive=bool(counts or any(not re.match(r"^g?make(?:\[\d+\])?:\s+\*{3}",r["diagnostic"],re.I) for r in strict))
    return dict(evidence="filtered_job_log_only",raw_bytes=total,raw_sha256=raw_hash.hexdigest(),
        physical_lines=count,timestamped_lines=matched,overlong_rows_skipped=overlong,
        window_rows=step_rows,boundary_allowance_rows=boundaries,make_exit_codes_observed=exit_codes,
        first=first,final=[r for r in tail if not first or r["line"]>first[-1]["line"]],
        static_indicators={k:{"count":counts[k],"first_lines":signal_rows[k]} for k in counts},
        status=("FILTERED_DIAGNOSTICS_AVAILABLE" if substantive else "NO_SUBSTANTIVE_SAFE_DIAGNOSTICS"))
def main(args):
    if len(args)!=5: return 2
    run,job,log,filter_path,out=map(pathlib.Path,args)
    try:
        start,finish=provenance(json.loads(run.read_text()),json.loads(job.read_text()))
        mod=filter_module(filter_path)
        data=scan(log,start,finish,mod.safe_line)
        data.update(repo=REPO,run=RUN,job=JOB,head=HEAD,pr=20,
            make_step_started_at=start.isoformat(),make_step_completed_at=finish.isoformat(),
            standard_make_failure=True,build_replayed=False,root_cause_claimed=False,
            cache_accessed=False)
        out.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
        print(data["status"])
        return 0 if data["status"]=="FILTERED_DIAGNOSTICS_AVAILABLE" else 2
    except (OSError,ValueError,KeyError,TypeError,ImportError):
        # Never print untrusted data or exception strings.
        print("LOG_EXTRACTION_NOT_PROVEN")
        return 2
if __name__=="__main__":
    sys.exit(main(sys.argv[1:]))
