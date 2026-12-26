#!/usr/bin/env python3
"""Authenticate the separate clean product checkout and its protected build."""
import argparse,importlib.util,json,re,zipfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/("proton18-redist-"+name+".py"))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

v=load("verify")
proof=load("stage-proof")
RUN=51983033252
PRODUCT="db0423602c57f72b0f4543104abb45cd6e339310"
PRODUCT_TREE="4c931df443b352efd2ae9bc4b7fd92dab426a50d"
WORKFLOW="a9312f671cb2caf87ba7bb83613631e15cdd6f10"
WORKFLOW_TREE="327811acbfdac03a7e4273d3ef536281b1e0f637"
WINE="70b71981bd278d4c381f8ac3d8164d90e22bc3cb"
WINE_TREE="15583c1935fa81a89c5c08a2e1cabc30f1497528"
BUILD="clean-proton18-external-build"
KINDS=("archive","checksum","stage_assets","source_seal","build_evidence")

def validate(meta):
    require=v.require
    expected=dict(run_id=RUN,run_attempt=1,head_sha=PRODUCT,product_tree=PRODUCT_TREE,
                  workflow_head_sha=WORKFLOW,workflow_tree=WORKFLOW_TREE,wine_commit=WINE,
                  wine_tree=WINE_TREE,conclusion="success")
    require(all(meta.get(k)==value for k,value in expected.items()),"wrong clean build/source pins")
    ids=[]
    for kind in KINDS:
        row=meta.get(kind,{})
        require(type(row.get("id")) is int and row["id"]>0 and type(row.get("size")) is int and
                0<row["size"]<=(8*1024**3 if kind=="archive" else 1024*1024) and
                isinstance(row.get("sha256"),str) and re.fullmatch(r"[a-f0-9]{64}",row["sha256"]),
                "unfinalized or invalid artifact pin: "+kind)
        ids.append(row["id"])
    require(len(set(ids))==len(ids),"duplicate artifact IDs")
    inner=meta["archive"].get("inner_sha512")
    require(isinstance(inner,str) and re.fullmatch(r"[a-f0-9]{128}",inner),"missing inner SHA512")

def verify_source_seal(data):
    expected={"BUILD_NAME":BUILD,"PRODUCT_COMMIT":PRODUCT,"PRODUCT_TREE":PRODUCT_TREE,
              "WINE_COMMIT":WINE,"WINE_TREE":WINE_TREE,"GITHUB_SHA":WORKFLOW,
              "GITHUB_RUN_ID":str(RUN),"GITHUB_RUN_ATTEMPT":"1"}
    v.require(data==expected,"source seal differs from exact product/workflow identity")

def verify_security(engine,gate,prep):
    lines=engine.splitlines()
    valid_before=("DOCKER_SERVER_BEFORE 29.4.2","DOCKER_SERVER_BEFORE 29.10.2")
    v.require(len(lines)==4 and lines[0] in valid_before and lines[1:]==[
        "DOCKER_SERVER_AFTER 29.10.2","DOCKER_CLIENT_AFTER 29.10.2",
        "DOCKER_ENGINE_DEFAULT_SECURITY apparmor=yes seccomp=builtin"],"wrong protected Docker engine witness")
    lines=gate.splitlines()
    v.require(len(lines)==17 and lines[0]=="CONTAINER_APPARMOR docker-default enforce" and
              lines[-1]=="SECURE_BUILD_GATE PASS","wrong secure SDK witness shape")
    expected={(str(bits),route,family,kind) for bits,routes in ((64,("libc","direct")),(32,("libc","direct","socketcall")))
              for route in routes for family,kind in (("unix","plain"),("unix","cloexec"),("alg","plain"))}
    got=set()
    for line in lines[1:-1]:
        m=re.fullmatch(r"SOCKET_SECURITY_GATE bits=(32|64) route=(libc|direct|socketcall) family=(unix|alg) type=(plain|cloexec) errno=([0-9]+) result=pass",line)
        v.require(m is not None,"malformed or failed secure SDK row")
        key=m.groups()[:4];errno=int(m[5])
        v.require(key in expected and key not in got and (errno==0 if key[2]=="unix" else errno in (1,13)),
                  "wrong ABI/socket/security result")
        got.add(key)
    v.require(got==expected,"incomplete protected SDK rows")
    v.require(prep.splitlines()==["prep_exit=0; tee_exit=0; explicit_terminal_markers=0",
        "omitted_distinct_markers=0","copied_wineopenxr_loader_check_exit=0"],"wrong strict combined prep witness")
    return {"status":"PROTECTED_BUILD_AND_PREPARATION_VERIFIED","sdk_gate_rows":len(got),
            "docker_engine":"29.10.2","apparmor":"docker-default enforce","seccomp":"builtin"}

def evidence(bundle,meta):
    row=meta["build_evidence"]
    v.require(bundle.stat().st_size==row["size"] and v.hash_file(bundle,"sha256")==row["sha256"],"build evidence outer mismatch")
    names=("proton18-secure-engine.txt","proton18-secure-gate.txt","proton18-prep-summary.txt")
    with zipfile.ZipFile(bundle) as z:
        infos=z.infolist()
        v.require(len(infos)==len(names) and set(i.filename for i in infos)==set(names) and
                  all(not i.is_dir() and 0<i.file_size<65536 for i in infos),"unexpected build evidence members")
        return verify_security(*(z.read(name).decode("utf-8") for name in names))

def run(args):
    output=args.output
    meta=json.loads(args.metadata.read_text());validate(meta)
    # Authentication of the source and protected builder occurs before archive extraction.
    output.parent.mkdir(parents=True,exist_ok=True)
    sealfile=output.parent/"clean-source-seal.json"
    seal=meta["source_seal"]
    v.load_member(args.source_seal,"clean-source-seal.json",seal["sha256"],seal["size"],sealfile,4096)
    verify_source_seal(json.loads(sealfile.read_text()))
    security=evidence(args.build_evidence,meta)
    product,manifest=v.verify(args.archive,args.checksum,output,meta,top=BUILD,run=RUN,head=PRODUCT,
                              launcher_blob=v.LAUNCHER_BLOB)
    # Isolated module instance: retain original diagnostic verifier files unchanged.
    proof.v.RUN,proof.v.HEAD=RUN,PRODUCT
    stage=meta["stage_assets"];stagefile=output/"source-stage.json"
    v.load_member(args.stage_assets,"proton18-built-assets.json",stage["sha256"],stage["size"],stagefile,1024*1024)
    receipt=proof.reconcile(product,manifest,json.loads(stagefile.read_text()))
    v.require(receipt["rows"]==70,"unexpected staged asset contract size")
    (output/"stage-receipt.json").write_text(json.dumps(receipt,sort_keys=True,indent=2)+"\n")
    security.update({"workflow_head_sha":WORKFLOW,"product_head_sha":PRODUCT,"product_tree":PRODUCT_TREE,
                     "wine_commit":WINE,"wine_tree":WINE_TREE,"run_id":RUN,
                     "source_seal_outer_sha256":seal["sha256"],
                     "build_evidence_outer_sha256":meta["build_evidence"]["sha256"],
                     "manifest_sha256":manifest["manifest_sha256"]})
    (output/"clean-build-receipt.json").write_text(json.dumps(security,sort_keys=True,indent=2)+"\n")
    print(receipt["status"],security["status"])

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for arg in ("archive","checksum","stage_assets","source_seal","build_evidence","output","metadata"):
        p.add_argument(arg,type=Path)
    run(p.parse_args())
