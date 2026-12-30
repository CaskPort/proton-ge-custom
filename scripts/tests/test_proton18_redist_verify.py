import hashlib,importlib.util,io,json,pathlib,tarfile,tempfile,zipfile
src=pathlib.Path(__file__).resolve().parents[1]/"ci"/"proton18-redist-verify.py"
spec=importlib.util.spec_from_file_location("verifier",src)
v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
top="test-proton";launcher=b"#!/bin/sh\nexit 0\n"
blob=hashlib.sha1(b"blob "+str(len(launcher)).encode()+b"\0"+launcher).hexdigest()
def pe(bits):
    b=bytearray(256);b[:2]=b'MZ';b[0x3c:0x40]=(0x80).to_bytes(4,"little");b[0x80:0x84]=b'PE\0\0';b[0x84:0x86]=(0x14c if bits==32 else 0x8664).to_bytes(2,"little");b[0x98:0x9a]=(0x10b if bits==32 else 0x20b).to_bytes(2,"little")
    return b
for case in ("ok","bad-outer","bad-checksum","wrong-run","wrong-inner-pin","escaping-link","alias-child","duplicate","wrong-launcher","wrong-ABI","absolute-link"):
    with tempfile.TemporaryDirectory() as directory:
        d=pathlib.Path(directory);tar=d/(top+".tar.gz");sums=d/(top+".sha512sum")
        with tarfile.open(tar,"w:gz") as t:
            def add(name,buf=None,mode=0o644,link=None):
                i=tarfile.TarInfo(top+"/"+name if name else top);i.mode=mode
                if link is not None:i.type=tarfile.SYMTYPE;i.linkname=link;t.addfile(i)
                elif buf is None:i.type=tarfile.DIRTYPE;t.addfile(i)
                else:i.size=len(buf);t.addfile(i,io.BytesIO(buf))
            add("",mode=0o755)
            add("proton",launcher if case!="wrong-launcher" else b"#!/bin/sh\nfalse\n",0o755)
            for name in ("version","compatibilitytool.vdf","toolmanifest.vdf","files/share/default_pfx/system.reg","files/share/default_pfx/user.reg"):add(name,b"synthetic")
            for name in ("files/bin/wine","files/bin/wineserver"):add(name,b"\x7fELF\x02",0o755)
            for arch,bits in (("i386-windows",32),("x86_64-windows",64)):
                for dll in ("ntdll.dll","kernel32.dll"):add(f"files/lib/wine/{arch}/{dll}",pe(64 if case=="wrong-ABI" else bits))
            add("files/relative",link="bin/wine")
            if case=="escaping-link":add("files/evil",link="../../outside")
            if case=="absolute-link":add("files/evil",link="/tmp/outside")
            if case=="alias-child":add("files/relative/payload",b"bad")
            if case=="duplicate":add("proton",launcher,0o755)
        sums.write_text(("0"*128 if case=="bad-checksum" else v.hash_file(tar,"sha512"))+"  "+tar.name+"\n")
        bundle=d/"archive.zip";checksum=d/"checksum.zip"
        with zipfile.ZipFile(bundle,"w") as z:z.write(tar,tar.name)
        with zipfile.ZipFile(checksum,"w") as z:z.write(sums,sums.name)
        meta={"run_id":2 if case=="wrong-run" else 1,"head_sha":"head","conclusion":"success","run_attempt":1,"archive":{"size":bundle.stat().st_size,"sha256":"0"*64 if case=="bad-outer" else v.hash_file(bundle,"sha256"),"inner_sha512":"0"*128 if case=="wrong-inner-pin" else v.hash_file(tar,"sha512")},"checksum":{"size":checksum.stat().st_size,"sha256":v.hash_file(checksum,"sha256")}}
        try:
            product,m=v.verify(bundle,checksum,d/"out",meta,top,1,"head",blob)
            assert case=="ok",case
            assert (product/"files/relative").is_symlink() and m["status"]=="VERIFIED_REDIST_BYTES_NOT_RUNTIME"
        except ValueError:
            assert case!="ok",case
print("11 synthetic redist verification controls passed (not actual artifact or runtime)")
