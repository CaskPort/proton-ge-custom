import importlib.util,json,pathlib,tempfile
from unittest.mock import patch
ci=pathlib.Path(__file__).resolve().parents[1]/"ci"
spec=importlib.util.spec_from_file_location("proof",ci/"proton18-redist-stage-proof.py");p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
def pe(bits,tag):
    b=bytearray(256);b[:2]=b'MZ';b[0x3c:0x40]=(0x80).to_bytes(4,"little");b[0x80:0x84]=b'PE\0\0';b[0x84:0x86]=(0x14c if bits==32 else 0x8664).to_bytes(2,"little");b[0x98:0x9a]=(0x10b if bits==32 else 0x20b).to_bytes(2,"little");b[-1]=tag
    return b
def reject(fn):
    try:fn()
    except ValueError:return
    raise AssertionError("negative accepted")
with tempfile.TemporaryDirectory() as d:
    root=pathlib.Path(d);f=root/"product/files";prefix=root/"prefix";base=prefix/"drive_c"
    def put(path,bits,tag):
        path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(pe(bits,tag))
    for arch,bits,name,tag in (("i386-windows",32,"vrclient.dll",1),("x86_64-windows",64,"vrclient_x64.dll",2)):
        put(f/"lib/wine"/arch/name,bits,tag);put(base/"vrclient/bin"/name,bits,tag)
    put(f/"share/default_pfx/drive_c/windows/syswow64/d3d8.dll",32,3)
    put(base/"windows/syswow64/d3d8.dll",32,3)
    assert len(p.prefix_copy(root/"product",prefix,"default")["rows"])==3
    for arch,bits,win,tag in (("i386-windows",32,"syswow64",4),("x86_64-windows",64,"system32",5)):
        put(f/"lib/wine/dxvk"/arch/"d3d8.dll",bits,tag);put(base/"windows"/win/"d3d8.dll",bits,tag)
    assert len(p.prefix_copy(root/"product",prefix,"dxvk")["rows"])==4
    reject(lambda:p.prefix_copy(root/"product",prefix,"default"))
    put(base/"windows/system32/d3d8.dll",32,5);reject(lambda:p.prefix_copy(root/"product",prefix,"dxvk"))
    put(base/"windows/system32/d3d8.dll",64,99);reject(lambda:p.prefix_copy(root/"product",prefix,"dxvk"))
    (base/"vrclient/bin/vrclient_x64.dll").unlink();reject(lambda:p.prefix_copy(root/"product",prefix,"dxvk"))
    (base/"vrclient/bin/vrclient_x64.dll").symlink_to(f/"lib/wine/x86_64-windows/vrclient_x64.dll")
    reject(lambda:p.prefix_copy(root/"product",prefix,"dxvk"))
    report={"status":"DEFAULT_AND_FEATURE_ASSETS_PRESENT_NOT_RUNTIME","missing_or_invalid_default":0,"missing_or_invalid_feature":0,"rows":[{"condition":"not-built","match":True}]}
    core={"launcher_sha256":"tested"}
    manifest=dict(core,run_id=p.v.RUN,head_sha=p.v.HEAD,status="VERIFIED_REDIST_BYTES_NOT_RUNTIME",manifest_sha256="synthetic")
    with patch.object(p.a,"inventory",side_effect=lambda _:dict(report)),patch.object(p.v,"inspect_product",return_value=core):
        assert p.reconcile(root,manifest,dict(report,core=core))["rows"]==1
        reject(lambda:p.reconcile(root,manifest,dict(report,core={"launcher_sha256":"other"})))
        reject(lambda:p.reconcile(root,dict(manifest,run_id=0),dict(report,core=core)))
        report["rows"][0]["match"]=False
        reject(lambda:p.reconcile(root,manifest,dict(report,core=core)))
print("11 synthetic stage and prefix-copy proof controls passed")
