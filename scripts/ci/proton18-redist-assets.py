#!/usr/bin/env python3
"""Read-only inventory of exact packaged launcher requirements and ABI aliases."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

spec=importlib.util.spec_from_file_location("verify",Path(__file__).with_name("proton18-redist-verify.py"))
v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
MANIFEST="0416e2369c32807cd96971274bf7d19c40cb9ac695e233606df4d7de515e8dbb"

def requirements():
    rows=[]
    def add(path,kind,condition="default-required",reason=""):
        rows.append(dict(path=path,kind=kind,condition=condition,source=reason))
    def pair(folder,names,condition,reason):
        for name in names:
            for arch,bits in (("i386-windows",32),("x86_64-windows",64)):
                add(f"files/lib/wine/{folder}{arch}/{name}",f"PE{bits}",condition,reason)
    def prefix_pair(names,condition,reason):
        for name in names:
            for arch,bits in (("syswow64",32),("system32",64)):
                add(f"files/share/default_pfx/drive_c/windows/{arch}/{name}",f"PE{bits}",condition,reason)
    # Exact unconditional setup_prefix copies at proton lines 1402-1415.
    add("files/lib/wine/i386-windows/vrclient.dll","PE32",reason="proton:1402")
    add("files/lib/wine/x86_64-windows/vrclient_x64.dll","PE64",reason="proton:1404")
    pair("dxvk/",["openvr_api_dxvk.dll"],"default-required","proton:1407-1410")
    add("files/share/openxr/wineopenxr64.json","OpenXR-json",reason="proton:1414")
    # Default graphics route and option-dependent alternatives; d3d12core
    # explicitly optional in the launcher, not silently relabeled required.
    pair("dxvk/",["d3d11.dll","d3d10core.dll","d3d9.dll","dxgi.dll"],"default-required","proton:1417-1449")
    pair("vkd3d-proton/",["d3d12.dll"],"default-required","proton:1451-1459")
    pair("vkd3d-proton/",["d3d12core.dll"],"optional","proton:1453 optional")
    add("files/share/default_pfx/drive_c/windows/syswow64/d3d8.dll","PE32",reason="Wine d3d8 ENABLE_ARCHS=i386; launcher copies required i386 builtin")
    add("files/share/default_pfx/drive_c/windows/system32/d3d8.dll","PE64","not-built","Wine builtin intentionally i386-only")
    pair("dxvk/",["d3d8.dll"],"conditional","DXVK D3D8 opt-in both ABI")
    prefix_pair(["nvcuda.dll"],"default-required","proton:1514-1526")
    prefix_pair(["d3d12.dll","d3d11.dll","d3d10.dll","d3d10core.dll","d3d10_1.dll","d3d9.dll","dxgi.dll"],"conditional","proton:1417-1442 wined3d")
    pair("icu/",["icuin68.dll","icuuc68.dll","icudt68.dll"],"default-required","proton:1436,1461-1470")
    add("files/lib/wine/nvapi/i386-windows/nvapi.dll","PE32",reason="proton:1274,1483-1489 default nvapi")
    for dll in ("nvapi64.dll","nvofapi64.dll"):add(f"files/lib/wine/nvapi/x86_64-windows/{dll}","PE64",reason="proton:1274,1483-1489 default nvapi")
    add("files/lib/wine/d7vk/i386-windows/ddraw.dll","PE32","conditional","proton:1169-1198 d7vk")
    add("files/lib/wine/igdext/x86_64-windows/igdext64.dll","PE64","optional","proton:1598 optional")
    add("files/lib/wine/discord-rpc-bridge/bridge.exe","PEany","optional","proton:1580 conditional existence")
    # Native+PE module pairs needed by advertised VR/Steam product features;
    # not conflated with unconditional launcher copy failure.
    pair("",["lsteamclient.dll","ddraw.dll"],"feature-required","module declaration and proton:1170-1171")
    add("files/lib/wine/i386-windows/wineopenxr.dll","PE32","not-built","Makefile skips i386 OpenXR-SDK build and Wine dependency")
    add("files/lib/wine/x86_64-windows/wineopenxr.dll","PE64","feature-required","64-bit OpenXR runtime")
    for arch,bits in (("i386-unix",32),("x86_64-unix",64)):
        for name in ("vrclient.so","lsteamclient.so"):
            add(f"files/lib/wine/{arch}/{name}",f"ELF{bits}","feature-required","vrclient/OpenXR/lsteamclient Makefile.in UNIXLIB")
    add("files/lib/wine/i386-unix/wineopenxr.so","ELF32","not-built","Makefile skips i386 OpenXR-SDK build and Wine dependency")
    add("files/lib/wine/x86_64-unix/wineopenxr.so","ELF64","feature-required","64-bit OpenXR runtime")
    add("files/lib/wine/x86_64-unix/vrclient_x64.so","ELF64","feature-required","vrclient_x64/Makefile.in x86_64_UNIXLIB")
    for path in ("files/share/fonts","files/share/wine/fonts","files/share/default_pfx"):
        add(path,"directory",reason="proton:725,1149-1159")
    add("files/share/wine/wine.inf","file",reason="proton:724")
    for path in ("proton","proton_3.7_tracked_files","files/share/default_pfx/system.reg","files/share/default_pfx/user.reg"):
        add(path,"file",reason="prefix initialization")
    return rows

def classify_file(path):
    if path.is_dir():return "directory"
    if not path.is_file():return "other"
    with path.open("rb") as f:head=f.read(20)
    if head[:2]==b"MZ":
        try:return f"PE{v.pe_class(path)}"
        except ValueError:return "PE-invalid"
    if head[:4]==b"\x7fELF":
        if len(head)>=20 and head[5]==1 and (head[4],int.from_bytes(head[18:20],"little")) in ((1,3),(2,62)):
            return f"ELF{32 if head[4]==1 else 64}"
        return "ELF-other"
    if path.name.endswith(".json"):
        try:
            data=json.loads(path.read_text())
            if isinstance(data.get("runtime",{}).get("library_path"),str):return "OpenXR-json"
        except (ValueError,UnicodeError,AttributeError):pass
        return "JSON-other"
    return "file"

def describe(root,path):
    relative=path.relative_to(root).as_posix()
    if not os.path.lexists(path):return {"path":relative,"state":"absent"}
    row={"path":relative,"state":"regular"}
    if path.is_symlink():
        row["state"]="symlink"
        try:
            target=path.resolve(strict=True)
            if not target.is_relative_to(root.resolve()):row["state"]="unsafe-link";return row
            row["resolved"]=target.relative_to(root.resolve()).as_posix()
        except (OSError,RuntimeError):row["state"]="dangling-link";return row
    elif path.is_dir():row["state"]="directory"
    elif not path.is_file():row["state"]="other";return row
    kind=classify_file(path);row["actual_kind"]=kind
    if path.is_file():row["sha256"]=v.hash_file(path,"sha256");row["bytes"]=path.stat().st_size
    return row

def matches(row,expected):
    kind=row.get("actual_kind")
    if expected=="file":return row.get("state") in ("regular","symlink") and kind not in ("directory","other")
    if expected=="PEany":return kind in ("PE32","PE64")
    return kind==expected

def inventory(root):
    root=root.resolve(strict=True)
    # Public product only. Build basename index once, never traverse link dirs.
    basenames={}
    for directory,dirs,files in os.walk(root,followlinks=False):
        dirs[:]=sorted(d for d in dirs if not (Path(directory)/d).is_symlink())
        for name in sorted(files):basenames.setdefault(name,[]).append(Path(directory)/name)
    report=[]
    for expected in requirements():
        path=root/expected["path"]; observed=describe(root,path)
        row=dict(expected,observed=observed,match=(observed["state"]=="absent" if expected["condition"]=="not-built" else matches(observed,expected["kind"])))
        if not row["match"] or "vrclient" in path.name:
            names={path.name}
            if "vrclient" in path.name:names.update(("vrclient.dll","vrclient_x64.dll","vrclient.so","vrclient_x64.so"))
            candidates=sorted({p for name in names for p in basenames.get(name,[]) if p!=path})
            row["aliases"]=[describe(root,p) for p in candidates[:30]]
            row["alias_count"]=len(candidates)
        report.append(row)
    count=sum(1 for row in report if not row["match"] and row["condition"]=="default-required")
    feature=sum(1 for row in report if not row["match"] and row["condition"]=="feature-required")
    return {"rows":report,"missing_or_invalid_default":count,"missing_or_invalid_feature":feature,"status":"PRODUCT_ASSET_GATE_FAIL" if count or feature else "DEFAULT_AND_FEATURE_ASSETS_PRESENT_NOT_RUNTIME"}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("product",type=Path);p.add_argument("manifest",type=Path);p.add_argument("receipt",type=Path)
    a=p.parse_args();m=json.loads(a.manifest.read_text())
    v.require(m["manifest_sha256"]==MANIFEST and m["run_id"]==v.RUN and m["head_sha"]==v.HEAD and m["status"]=="VERIFIED_REDIST_BYTES_NOT_RUNTIME","different product manifest")
    data=inventory(a.product);data.update({"run_id":v.RUN,"head_sha":v.HEAD,"manifest_sha256":MANIFEST})
    a.receipt.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    print(data["status"],"default missing/invalid",data["missing_or_invalid_default"],"all rows",len(data["rows"]))
    raise SystemExit(bool(data["missing_or_invalid_default"] or data["missing_or_invalid_feature"]))
