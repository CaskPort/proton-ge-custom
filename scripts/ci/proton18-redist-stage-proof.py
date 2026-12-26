#!/usr/bin/env python3
"""Verify staging-to-archive asset receipts, then actual prefix copy evidence."""
import argparse
import importlib.util
import json
from pathlib import Path

spec=importlib.util.spec_from_file_location("assets",Path(__file__).with_name("proton18-redist-assets.py"))
a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
v=a.v

def reconcile(product, manifest, stage):
    v.require(manifest["run_id"]==v.RUN and manifest["head_sha"]==v.HEAD
              and manifest["status"]=="VERIFIED_REDIST_BYTES_NOT_RUNTIME","wrong archived source")
    actual=a.inventory(product)
    actual["core"]=v.inspect_product(product,v.LAUNCHER_BLOB)
    v.require(all(manifest[k]==value for k,value in actual["core"].items()),"archive core witness changed")
    v.require(actual==stage,"staging versus archived asset witness disagreement")
    v.require(actual["status"]=="DEFAULT_AND_FEATURE_ASSETS_PRESENT_NOT_RUNTIME"
              and actual["missing_or_invalid_default"]==0 and actual["missing_or_invalid_feature"]==0,"required assets absent")
    # Enforce intentional absences rather than interpreting not-built as a pass.
    v.require(all(r["match"] for r in actual["rows"] if r["condition"]=="not-built"),"unexpected unsupported ABI asset")
    return {"status":"STAGING_AND_ARCHIVE_ASSETS_MATCH_NOT_RUNTIME",
            "run_id":v.RUN,"head_sha":v.HEAD,"manifest_sha256":manifest["manifest_sha256"],
            "rows":len(actual["rows"])}

def prefix_copy(product,prefix,mode):
    p=prefix/"drive_c"
    f=product/"files"
    rows=[]
    def equal(rel,src,bits):
        dst=p/rel
        require=dst.is_file() and not dst.is_symlink() and dst.resolve().is_relative_to(prefix.resolve())
        v.require(require and v.pe_class(dst)==bits,"missing or wrong prefix PE: "+rel)
        v.require(v.hash_file(dst,"sha256")==v.hash_file(src,"sha256"),"prefix PE differs from packaged source: "+rel)
        rows.append({"path":rel,"abi":bits,"sha256":v.hash_file(dst,"sha256")})
    for arch,bits,name in (("i386-windows",32,"vrclient.dll"),("x86_64-windows",64,"vrclient_x64.dll")):
        equal("vrclient/bin/"+name,f/"lib/wine"/arch/name,bits)
    if mode=="default":
        equal("windows/syswow64/d3d8.dll",f/"share/default_pfx/drive_c/windows/syswow64/d3d8.dll",32)
        absent=p/"windows/system32/d3d8.dll"
        v.require(not absent.exists() and not absent.is_symlink(),"unexpected x64 D3D8 default file")
    elif mode=="dxvk":
        for arch,bits,win in (("i386-windows",32,"syswow64"),("x86_64-windows",64,"system32")):
            equal("windows/"+win+"/d3d8.dll",f/"lib/wine/dxvk"/arch/"d3d8.dll",bits)
    else:raise ValueError("unknown prefix mode")
    return {"status":"PREFIX_ASSET_COPY_MATCH_NOT_GRAPHICS_RUNTIME","mode":mode,"rows":rows}

if __name__=="__main__":
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="command",required=True)
    s=sub.add_parser("stage");s.add_argument("product",type=Path);s.add_argument("manifest",type=Path);s.add_argument("outer",type=Path);s.add_argument("metadata",type=Path);s.add_argument("receipt",type=Path)
    s=sub.add_parser("prefix");s.add_argument("product",type=Path);s.add_argument("prefix",type=Path);s.add_argument("mode",choices=("default","dxvk"));s.add_argument("receipt",type=Path)
    args=p.parse_args()
    if args.command=="stage":
        meta=json.loads(args.metadata.read_text())["stage_assets"]
        stagefile=args.receipt.with_name("source-stage.json")
        v.load_member(args.outer,"proton18-built-assets.json",meta["sha256"],meta["size"],stagefile,1024*1024)
        result=reconcile(args.product,json.loads(args.manifest.read_text()),json.loads(stagefile.read_text()))
    else:result=prefix_copy(args.product,args.prefix,args.mode)
    args.receipt.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(result["status"])
