#!/usr/bin/env python3
"""Seal only the successful, ordinary #22 producer, then classify its new replay."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import zipfile

HERE = Path(__file__).resolve().parent

def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, HERE / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

v = load("verify", "proton18-redist-verify.py")
assets = load("assets", "proton18-redist-assets.py")
stage = load("stage", "proton18-redist-stage-proof.py")
gate = load("gate", "proton-smoke/socket-result.py")

RUN = 52670617552
HEAD = "d448a0ffc404d3fa6ccac3dbf7d2341a0b5bdc05"
BASE = "db0423602c57f72b0f4543104abb45cd6e339310"
MERGE = "6820dd25f3adba33c8a0097006bb3a3248c64e9b"
TREE = "0c0ece7a0db10622a3f57fe9c68807ec15a88d22"
BRANCH = "dot/fix-proton20-protected-standard-ci"
REPO = 1389971584
BUILD = "devel-base-20261209-26-g6820dd25-dot-fix-proton20-protected-standard-ci"
NAMES = {"archive": BUILD+".tar.gz", "checksum": BUILD+".sha512sum",
         "gate": "proton-smoke-protected-gate-1", "smoke": "smoke-diag-"+BUILD}
VERSION_JOB = 163000760048
BUILD_JOB = 163000886603
LANES = ("default32", "default64", "umu32", "umu64", "dxvk64")
MEASURE_INNER = "MEASURE_AFTER_OUTER_SHA256"
MAX_ARCHIVE = 8*1024**3

def pin_int(x, limit):
    return type(x) is int and 0 < x <= limit

def pin_hash(x, digits):
    return isinstance(x,str) and re.fullmatch(r"[0-9a-f]{%d}" % digits,x) is not None

def validate(p):
    v.require(all(p.get(k)==x for k,x in {"run_id":RUN,"run_attempt":1,"head_sha":HEAD,"merge_sha":MERGE,
        "product_tree":TREE,"version_job":VERSION_JOB,"build_job":BUILD_JOB}.items()),"wrong source pins")
    v.require(pin_int(p.get("smoke_job"),10**15) and p["smoke_job"] not in (VERSION_JOB,BUILD_JOB),"pending smoke job")
    ids=[]
    for kind in NAMES:
        row=p.get(kind,{})
        v.require(pin_int(row.get("id"),10**15) and pin_int(row.get("size"),8*1024**3 if kind=="archive" else 1024**2)
                  and pin_hash(row.get("sha256"),64),"pending/invalid "+kind+" pin")
        ids.append(row["id"])
    v.require(len(set(ids))==len(ids),"duplicate artifact IDs")
    v.require(pin_hash(p["archive"].get("inner_sha512"),128) and (pin_int(p["archive"].get("inner_bytes"),MAX_ARCHIVE) or p["archive"].get("inner_bytes")==MEASURE_INNER),"pending inner archive seal")

def metadata(p,run,jobs,merge,artifact):
    validate(p)
    v.require(run["id"]==RUN and run["head_sha"]==HEAD and run["head_branch"]==BRANCH and run["event"]=="pull_request"
        and run["path"]==".github/workflows/smoke.yml" and run["status"]=="completed" and run["conclusion"]=="success"
        and run["run_attempt"]==1 and run["repository"]["id"]==run["head_repository"]["id"]==REPO,"source run not exact completed green")
    prs=run["pull_requests"]
    v.require(len(prs)==1 and prs[0]["number"]==22 and prs[0]["head"]["sha"]==HEAD and prs[0]["base"]["sha"]==BASE
              and prs[0]["head"]["repo"]["id"]==prs[0]["base"]["repo"]["id"]==REPO,"wrong source PR identity")
    v.require(merge["sha"]==MERGE and merge["tree"]["sha"]==TREE and [i["sha"] for i in merge["parents"]]==[BASE,HEAD],"wrong merge/tree")
    by={j["id"]:j for j in jobs["jobs"]}
    ids=(VERSION_JOB,BUILD_JOB,p["smoke_job"])
    v.require(len(by)==len(jobs["jobs"])==3 and set(by)==set(ids),"unexpected source job set")
    for jid,name,need in (
        (VERSION_JOB,"Version",("Checkout","Version","Record the Wine gitlink tested by this assembly")),
        (BUILD_JOB,"Build / Build "+BUILD,("Checkout","Establish verified protected Docker and ordinary socket gate","Patch","Configure","Make "+BUILD,
         "Confirm protected Smoke container quiescence","Upload protected Smoke gate evidence","Verify protected Smoke redist checksum",
         "Upload artifact "+BUILD+".tar.gz","Upload artifact "+BUILD+".sha512sum")),
        (p["smoke_job"],"Smoke / Smoke "+BUILD,("Download assembled Proton","Extract and locate proton","Boot prefix and run trivial PE",
         "Assert sentinel and prefix","Upload smoke diagnostics"))):
        j=by[jid]
        v.require(j["name"]==name and j["run_id"]==RUN and j["run_attempt"]==1 and j["head_sha"]==HEAD
                  and j["status"]=="completed" and j["conclusion"]=="success","source job not exact completed green")
        steps={i["name"]:i["conclusion"] for i in j["steps"]}
        v.require(all(steps.get(n)=="success" for n in need),"required producer step not green")
    for kind,name in NAMES.items():
        a=artifact[kind]; wf=a["workflow_run"]; pin=p[kind]
        v.require(a["id"]==pin["id"] and a["name"]==name and a["size_in_bytes"]==pin["size"]
                and a["digest"]=="sha256:"+pin["sha256"] and a["expired"] is False
                and wf["id"]==RUN and wf["head_sha"]==HEAD and wf["head_branch"]==BRANCH
                and wf["repository_id"]==wf["head_repository_id"]==REPO,"wrong "+kind+" artifact")

def small(path,pin,required,optional=r"(?!)"):
    v.require(path.stat().st_size==pin["size"] and v.hash_file(path,"sha256")==pin["sha256"],"outer receipt seal")
    with zipfile.ZipFile(path) as z:
        infos=z.infolist(); names={i.filename for i in infos}
        v.require(len(infos)==len(names)<=8 and required<=names and
            all(re.fullmatch(optional,n) or n in required for n in names) and
            all(not i.is_dir() and 0<=i.file_size<=1024**2 for i in infos),"unexpected receipt members")
        return {n:z.read(n) for n in names}

def receipts(d,p):
    g=small(d/"gate.zip",p["gate"],{"proton-smoke-engine.txt","proton-smoke-socket.txt"})
    engine=g["proton-smoke-engine.txt"].decode().splitlines()
    v.require(len(engine)==4 and engine[0] in ("DOCKER_SERVER_BEFORE 29.4.2","DOCKER_SERVER_BEFORE 29.10.2") and engine[1:]==[
        "DOCKER_SERVER_AFTER 29.10.2","DOCKER_CLIENT_AFTER 29.10.2","DOCKER_ENGINE_DEFAULT_SECURITY apparmor=yes seccomp=builtin"],"engine witness")
    v.require(gate.classify(g["proton-smoke-socket.txt"].decode().splitlines(),False),"socket gate not complete")
    s=small(d/"smoke.zip",p["smoke"],{"smoke-token-at-return.txt","smoke-stdout.log","smoke-stderr.log"},r"steam-[0-9]+\.log")
    v.require(s["smoke-token-at-return.txt"]==b"exact\n","standard smoke token not exact")
    return {"protected_engine":"29.10.2","ordinary_socket_positive_rows":32,"standard_smoke_at_return":"exact",
            "standard_smoke_stdout_bytes":len(s["smoke-stdout.log"]),"standard_smoke_stderr_bytes":len(s["smoke-stderr.log"])}

def inspect(product):
    core=v.inspect_product(product,v.LAUNCHER_BLOB)
    for name in ("steam.exe","umu.exe"):
        a=product/"files/lib/wine/x86_64-windows"/name
        b=product/"files/share/default_pfx/drive_c/windows/system32"/name
        v.require(a.resolve().is_relative_to(product.resolve()) and b.resolve().is_relative_to(product.resolve())
            and v.pe_class(a)==v.pe_class(b)==64 and v.hash_file(a,"sha256")==v.hash_file(b,"sha256"),"packaged helper mismatch")
        core[name+"_sha256"]=v.hash_file(a,"sha256")
    inventory=assets.inventory(product)
    v.require(len(inventory["rows"])==70 and inventory["missing_or_invalid_default"]==0 and inventory["missing_or_invalid_feature"]==0
              and all(r["match"] for r in inventory["rows"] if r["condition"]=="not-built"),"packaged assets incomplete")
    return core,inventory

def seal_inner_archive(bundle,pin,output):
    # The exact connector cannot materialize the large archive locally.
    # Outer size+digest and independent inner SHA512 are already measured;
    # read the inner length only from the authenticated ZIP on hosted replay.
    length=pin["inner_bytes"]
    v.require(pin_int(length,MAX_ARCHIVE) or length==MEASURE_INNER,"unmeasured archive length mode")
    file=v.load_member(bundle,NAMES["archive"],pin["sha256"],pin["size"],output,
                       MAX_ARCHIVE if length==MEASURE_INNER else length)
    size=file.stat().st_size
    v.require(pin_int(size,MAX_ARCHIVE) and (length==MEASURE_INNER or size==length)
              and v.hash_file(file,"sha512")==pin["inner_sha512"],"inner archive hash/size mismatch")
    return file,size

def seal(d,o,p):
    metadata(p,json.loads((d/"run.json").read_text()),json.loads((d/"jobs.json").read_text()),
             json.loads((d/"merge.json").read_text()),{kind:json.loads((d/(kind+".json")).read_text()) for kind in NAMES})
    receipt=receipts(d,p)
    o.mkdir(exist_ok=False,parents=True)
    a=p["archive"]; c=p["checksum"]
    archive,actual_size=seal_inner_archive(d/"archive.zip",a,o/NAMES["archive"])
    checksum=v.load_member(d/"checksum.zip",NAMES["checksum"],c["sha256"],c["size"],o/NAMES["checksum"],4096)
    v.require(checksum.read_bytes()==(a["inner_sha512"]+"  "+NAMES["archive"]+"\n").encode(),"inner archive hash/size mismatch")
    product,manifest=v.extract(archive,o/"product",BUILD)
    core,inventory=inspect(product)
    manifest.update({"source_run":RUN,"head_sha":HEAD,"merge_sha":MERGE,"tree":TREE,"archive_sha512":a["inner_sha512"],
        "archive_bytes":actual_size,"archive_length_mode":a["inner_bytes"],"archive_outer_sha256":a["sha256"],"status":"STANDARD_ARCHIVE_VERIFIED_NOT_RUNTIME",
        "core":core,"inventory_sha256":hashlib.sha256(json.dumps(inventory,sort_keys=True).encode()).hexdigest(),"inventory_rows":70,
        "source_receipts":receipt})
    (o/"manifest-receipt.json").write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")

def owned_file(path,root):
    v.require(path.is_file() and not path.is_symlink() and path.resolve()==path and path.is_relative_to(root),
              "missing or aliased route file")
    return path

def cleanup_receipt(lines,phase,exit_line,file_line):
    phase_pattern=re.escape(phase)
    def one(pattern,label):
        rows=[(i,m) for i,line in enumerate(lines) if (m:=re.fullmatch(pattern,line))]
        v.require(len(rows)==1,"missing/duplicate "+label+" "+phase)
        return rows[0]
    pi,pre=one(r"PREFIX_PROC_PRE_KILL phase="+phase_pattern+r" rc=([01]) live=([0-9]+) unknown=([0-9]+) preexisting_opaque=([0-9]+)","pre-kill observation")
    ki,kill=one(r"PREFIX_SERVER_CLEANUP phase="+phase_pattern+r" kill=([01]) wait=0","cleanup return")
    wi,post=one(r"PREFIX_PROC_POST_WAIT phase="+phase_pattern+r" rc=0 live=0 unknown=0 preexisting_opaque=([0-9]+)","post-wait observation")
    rc,live,unknown,_=map(int,pre.groups())
    v.require(unknown==0 and rc==int(live!=0),"uncertain pre-kill observation "+phase)
    v.require(kill[1]=="0" or (rc==0 and live==0),"kill failed after live process "+phase)
    v.require(lines.index(exit_line)<pi<ki<wi<lines.index(file_line),"out-of-order cleanup "+phase)
    return {"kill":int(kill[1]),"wait":0,"pre_live":live,"pre_unknown":unknown,
            "post_live":0,"post_unknown":0,"classification":"SIGNALED" if kill[1]=="0" else "ALREADY_QUIESCENT"}

def classify(work,token,product):
    work=work.resolve(strict=True)
    product=product.resolve(strict=True)
    v.require(re.fullmatch(r"P18_[0-9]+_[0-9]+",token) is not None,"wrong replay token")
    routes=[]
    for lane in LANES:
        root=work/lane; path=owned_file(root/"receipt.txt",work)
        prefix=root/"compat/pfx"
        v.require(prefix.is_dir() and prefix.resolve()==prefix,"missing or aliased replay prefix")
        v.require(path.stat().st_size<32768,"receipt cap")
        lines=path.read_text().splitlines()
        bits=lane[-2:]; direct=lane.startswith("default")
        phases=("run","direct") if direct else ("run",)
        v.require(sum(x.startswith("STDOUT_SENTINEL ") for x in lines)==len(phases),"stdout report incomplete")
        stdout=[x.removeprefix("STDOUT_SENTINEL ") for x in lines if x.startswith("STDOUT_SENTINEL ")]
        v.require(all(x in ("present","absent") for x in stdout),"wrong stdout state")
        for index,phase in enumerate(phases):
            marker=token+"_"+(lane if phase=="run" else "direct"+bits)
            checks=[f"PROTON_PE{bits}_EXIT phase={phase} 0",f"FILE_SENTINEL PASS phase={phase} PROTON18_PE_BITS={bits} TOKEN={marker}"]
            v.require(all(lines.count(x)==1 for x in checks),"missing exact route witness: "+lane+"/"+phase)
            cleanup=cleanup_receipt(lines,phase,*checks)
            v.require(phase!="direct" or stdout[index]=="present","direct PE stdout missing")
            # The runner already checked after each exit. Independently read
            # these same test-owned files again at finalization, after both
            # direct lanes, rather than trusting a stale text receipt.
            expected=f"PROTON18_PE_BITS={bits} TOKEN={marker}".encode()
            filename="proton18-probe.txt" if phase=="run" else "proton18-direct.txt"
            witness=owned_file(prefix/"drive_c"/filename,prefix)
            v.require(witness.stat().st_size==len(expected)+1 and witness.read_bytes()==expected+b"\n","post-runtime PE witness differs")
            output=owned_file(root/(phase+"-stdout.log"),root)
            v.require(output.stat().st_size<=64*1024*1024,"runtime stdout too large for final verification")
            with output.open("rb") as f:
                actual=any(line.replace(b"\r",b"").rstrip(b"\n")==expected for line in f)
            v.require(actual==(stdout[index]=="present"),"stdout witness differs from route receipt")
            routes.append({"lane":lane,"phase":phase,"bits":int(bits),"stdout":stdout[index],"file":"exact","cleanup":cleanup})
        for prefix_marker in ("PREFIX_PROC_PRE_KILL","PREFIX_SERVER_CLEANUP","PREFIX_PROC_POST_WAIT"):
            v.require(sum(x.startswith(prefix_marker) for x in lines)==len(phases),"cleanup phase count "+prefix_marker)
        v.require(all(lines.count(x)==1 for x in ("PREFIX_REGISTRY system.reg file","PREFIX_REGISTRY user.reg file",f"PROTON_PE{bits}_FRESH_PREFIX PASS",
            "PREFIX_ASSET_COPY_MATCH_NOT_GRAPHICS_RUNTIME")),"fresh prefix incomplete")
        v.require(not any("FAIL" in x or "SKIPPED" in x or "RUNTIME_EXCERPT_FAILED" in x for x in lines),"failure/skipped route")
        for reg in ("system.reg","user.reg"):
            hive=owned_file(prefix/reg,prefix)
            v.require(hive.stat().st_size>0,"empty final registry hive")
        receipt=owned_file(root/"prefix-assets.json",root)
        v.require(receipt.stat().st_size<=32768,"oversize prefix asset receipt")
        copy=json.loads(receipt.read_text())
        mode="dxvk" if lane=="dxvk64" else "default"
        expected={"vrclient/bin/vrclient.dll":32,"vrclient/bin/vrclient_x64.dll":64,"windows/syswow64/d3d8.dll":32}
        if mode=="dxvk": expected["windows/system32/d3d8.dll"]=64
        v.require(copy["status"]=="PREFIX_ASSET_COPY_MATCH_NOT_GRAPHICS_RUNTIME" and copy["mode"]==mode
            and len(copy["rows"])==len(expected) and {r["path"]:r["abi"] for r in copy["rows"]}==expected
            and all(pin_hash(r["sha256"],64) for r in copy["rows"]),"wrong prefix asset receipt")
        v.require(stage.prefix_copy(product,prefix,mode)==copy,"final prefix copies disagree with earlier packaged asset receipt")
    return {"status":"SEVEN_PE_ROUTES_VERIFIED_NOT_GRAPHICS_OR_GAMEPLAY","routes":routes,"routes_passed":len(routes)}

def finish(o,work,token):
    path=o/"manifest-receipt.json"; m=json.loads(path.read_text())
    core,inventory=inspect(o/"product"/BUILD)
    v.require(m["core"]==core and m["inventory_sha256"]==hashlib.sha256(json.dumps(inventory,sort_keys=True).encode()).hexdigest(),"archive key bytes changed")
    result=classify(work,token,o/"product"/BUILD)
    result.update({"source_run":RUN,"archive_sha512":m["archive_sha512"],"product_key_bytes_unchanged":True,"final_prefix_files_reverified":True})
    (o/"runtime-receipt.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    parser=argparse.ArgumentParser(); sub=parser.add_subparsers(dest="command",required=True)
    for name in ("validate","metadata","seal","finish"):
        p=sub.add_parser(name)
        if name!="finish": p.add_argument("pins",type=Path)
        if name in ("metadata","seal"): p.add_argument("download",type=Path)
        if name in ("seal","finish"): p.add_argument("output",type=Path)
        if name=="finish": p.add_argument("work",type=Path);p.add_argument("token")
    a=parser.parse_args()
    if a.command=="finish":finish(a.output,a.work,a.token)
    else:
        p=json.loads(a.pins.read_text())
        if a.command=="validate":validate(p)
        elif a.command=="metadata":metadata(p,json.loads((a.download/"run.json").read_text()),json.loads((a.download/"jobs.json").read_text()),
            json.loads((a.download/"merge.json").read_text()),{k:json.loads((a.download/(k+".json")).read_text()) for k in NAMES})
        else:seal(a.download,a.output,p)
