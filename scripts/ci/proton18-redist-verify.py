#!/usr/bin/env python3
"""Strict no-build verification of a successful, pinned Proton redist artifact."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import tarfile
import zipfile

BUILD="devel-base-20261209-24-g880f2519-diag-p9-winepulse-8cd755ee"
RUN=51973939368
HEAD="c1ed2438d9ce60cf9140e45dd0a19bffec97b50a"
LAUNCHER_BLOB="c03c7609e98db2f1c3af43f9e8a81f9d3e509a49"

def require(condition,message):
    if not condition:raise ValueError(message)

def hash_file(path,alg):
    with path.open("rb") as f:return hashlib.file_digest(f,alg).hexdigest()

def load_member(zip_path, name, digest, size, output, limit):
    require(zip_path.stat().st_size==size and hash_file(zip_path,"sha256")==digest,"outer artifact hash/size disagreement")
    with zipfile.ZipFile(zip_path) as z:
        infos=z.infolist()
        require(len(infos)==1 and infos[0].filename==name and not infos[0].is_dir(),"unexpected outer artifact members")
        require(0<infos[0].file_size<=limit,"outer member size limit")
        with z.open(infos[0]) as src,output.open("xb") as dst:shutil.copyfileobj(src,dst)
    return output

def member_name(raw,top):
    p=PurePosixPath(raw)
    require(not p.is_absolute() and raw==str(p) and p.parts and p.parts[0]==top and ".." not in p.parts,"unsafe or foreign tar member")
    require(not any(any(ord(c)<32 for c in part) for part in p.parts),"control character in member")
    return p

def extract(archive, destination, top):
    destination.mkdir(parents=True,exist_ok=False)
    entries={};links=[];dirs=[];total=0
    manifest=hashlib.sha256()
    with tarfile.open(archive,"r:gz") as tar:
        for item in tar:
            name=member_name(item.name,top); dest=destination.joinpath(*name.parts)
            require(name not in entries and len(entries)<250000,"duplicate or excessive tar entries")
            require(all(entries.get(parent)!="link" and not (isinstance(entries.get(parent),tuple) and entries[parent][0]=="file") for parent in name.parents),"member beneath link or file")
            require(item.mode&~0o777==0,"special permission bits refused")
            if item.isdir():
                dest.mkdir(parents=True,exist_ok=True);dirs.append((dest,item.mode,item.mtime));entries[name]=("dir",item.mode,item.mtime,"")
            elif item.isreg():
                total+=item.size;require(total<=30*1024**3,"expanded archive byte budget")
                dest.parent.mkdir(parents=True,exist_ok=True);digest=hashlib.sha256()
                with tar.extractfile(item) as src,dest.open("xb") as dst:
                    while data:=src.read(1024*1024):dst.write(data);digest.update(data)
                dest.chmod(item.mode);os.utime(dest,(item.mtime,item.mtime))
                entries[name]=("file",item.mode,item.mtime,digest.hexdigest())
            elif item.issym() or item.islnk():
                require(not PurePosixPath(item.linkname).is_absolute(),"absolute tar link refused")
                target=member_name(posixpath.normpath(str(name.parent/item.linkname)) if item.issym() else item.linkname,top)
                links.append((name,dest,target,item.linkname,item.issym(),item.mode,item.mtime))
                entries[name]="link"
            else:raise ValueError("unsupported tar member type")
    root=destination/top
    require(entries.get(PurePosixPath(top),("",))[0]=="dir" and root.is_dir(),"missing top-level directory")
    for name in entries:
        require(all(entries.get(parent)!="link" and not (isinstance(entries.get(parent),tuple) and entries[parent][0]=="file") for parent in name.parents),"archive member beneath path alias")
    for name,dest,target,raw,sym,mode,mtime in links:
        dest.parent.mkdir(parents=True,exist_ok=True)
        if sym:dest.symlink_to(raw)
        else:
            require(isinstance(entries.get(target),tuple) and entries[target][0]=="file","hardlink target not regular")
            require(entries[target][1]==mode,"hardlink mode mismatch")
            os.link(destination.joinpath(*target.parts),dest)
        entries[name]=("symlink" if sym else "hardlink",mode,mtime,raw)
    for _,dest,_,_,sym,_,mtime in links:
        if sym:
            require(dest.resolve(strict=False).is_relative_to(root.resolve()),"resolved symlink escapes product")
            os.utime(dest,(mtime,mtime),follow_symlinks=False)
    for dest,mode,mtime in sorted(dirs,key=lambda x:len(x[0].parts),reverse=True):
        dest.chmod(mode);os.utime(dest,(mtime,mtime))
    for name,entry in sorted(entries.items()):
        # Deterministic digest of canonical manifest (path, type, mode, mtime,
        # regular content digest or link target). No complete list is uploaded.
        manifest.update(json.dumps([str(name),entry],separators=(",",":"),ensure_ascii=True).encode()+b"\n")
    return root,{"members":len(entries),"regular_bytes":total,"manifest_sha256":manifest.hexdigest()}

def pe_class(path):
    with path.open("rb") as f:
        require(f.read(2)==b"MZ","invalid PE DOS header")
        f.seek(0x3c);ofs=int.from_bytes(f.read(4),"little")
        require(0x40<=ofs<=1024*1024,"invalid PE offset")
        f.seek(ofs);require(f.read(4)==b"PE\0\0","invalid PE NT header")
        machine=int.from_bytes(f.read(2),"little")
        f.seek(ofs+24);magic=int.from_bytes(f.read(2),"little")
    require((machine,magic) in [(0x14c,0x10b),(0x8664,0x20b)],"unexpected PE machine/magic")
    return 32 if machine==0x14c else 64

def inspect_product(root,launcher_blob):
    def regular(name):
        p=root/name
        require(p.is_file() and p.resolve().is_relative_to(root.resolve()),"required product file absent: "+name)
        return p
    launcher=regular("proton")
    require(launcher.stat().st_mode&0o111 and launcher.read_bytes()[:2]==b"#!","invalid assembled launcher")
    raw=launcher.read_bytes()
    require(hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==launcher_blob,"launcher differs from pinned source")
    for name in ("version","compatibilitytool.vdf","toolmanifest.vdf","files/share/default_pfx/system.reg","files/share/default_pfx/user.reg","files/bin/wine","files/bin/wineserver"):
        regular(name)
    for arch,bits in (("i386-windows",32),("x86_64-windows",64)):
        for dll in ("ntdll.dll","kernel32.dll"):
            require(pe_class(regular(f"files/lib/wine/{arch}/{dll}"))==bits,"wrong assembled PE ABI")
    for name in ("files/bin/wine","files/bin/wineserver"):
        p=regular(name)
        with p.open("rb") as f:magic=f.read(5)
        require(magic[:4]==b"\x7fELF" and magic[4]==2 and p.stat().st_mode&0o111,"wrong Wine launcher ABI")
    return {"launcher_sha256":hash_file(launcher,"sha256"),"default_system_sha256":hash_file(regular("files/share/default_pfx/system.reg"),"sha256"),"default_user_sha256":hash_file(regular("files/share/default_pfx/user.reg"),"sha256")}

def verify(bundle,checksum,output,meta,top=BUILD,run=RUN,head=HEAD,launcher_blob=LAUNCHER_BLOB):
    require(meta["run_id"]==run and meta["head_sha"]==head and meta["conclusion"]=="success" and meta["run_attempt"]==1,"wrong or non-green source run")
    output.mkdir(parents=True,exist_ok=False)
    tarname=top+".tar.gz";sumname=top+".sha512sum"
    archive=load_member(bundle,tarname,meta["archive"]["sha256"],meta["archive"]["size"],output/tarname,8*1024**3)
    sums=load_member(checksum,sumname,meta["checksum"]["sha256"],meta["checksum"]["size"],output/sumname,4096)
    match=re.fullmatch(r"([0-9a-f]{128})  "+re.escape(tarname)+r"\n",sums.read_text())
    require(match and match[1]==meta["archive"]["inner_sha512"] and hash_file(archive,"sha512")==match[1],"inner SHA-512 disagreement")
    product,manifest=extract(archive,output/"product",top)
    manifest.update(inspect_product(product,launcher_blob))
    manifest.update({"run_id":run,"head_sha":head,"archive_sha512":match[1],"archive_outer_sha256":meta["archive"]["sha256"],"checksum_outer_sha256":meta["checksum"]["sha256"],"build":top,"status":"VERIFIED_REDIST_BYTES_NOT_RUNTIME"})
    (output/"manifest-receipt.json").write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    print("REDIST_BYTES_VERIFIED",manifest["members"],manifest["regular_bytes"],manifest["manifest_sha256"])
    return product,manifest

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("bundle",type=Path);parser.add_argument("checksum",type=Path);parser.add_argument("output",type=Path);parser.add_argument("metadata",type=Path)
    args=parser.parse_args()
    verify(args.bundle,args.checksum,args.output,json.loads(args.metadata.read_text()))
