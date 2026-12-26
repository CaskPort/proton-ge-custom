import importlib.util,pathlib,tempfile
ci=pathlib.Path(__file__).resolve().parents[1]/"ci"
spec=importlib.util.spec_from_file_location("assets",ci/"proton18-redist-assets.py");a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
def pe(bits):
    b=bytearray(256);b[:2]=b'MZ';b[0x3c:0x40]=(0x80).to_bytes(4,"little");b[0x80:0x84]=b'PE\0\0';b[0x84:0x86]=(0x14c if bits==32 else 0x8664).to_bytes(2,"little");b[0x98:0x9a]=(0x10b if bits==32 else 0x20b).to_bytes(2,"little")
    return b
with tempfile.TemporaryDirectory() as directory:
    d=pathlib.Path(directory)
    def put(row):
        p=d/row["path"];p.parent.mkdir(parents=True,exist_ok=True)
        kind=row["kind"]
        if kind=="directory":p.mkdir(exist_ok=True);return
        if kind.startswith("PE"):p.write_bytes(pe(32 if kind=="PE32" else 64))
        elif kind.startswith("ELF"):
            b=bytearray(20);b[:6]=b"\x7fELF"+bytes([1 if kind=="ELF32" else 2,1]);b[18:20]=(3 if kind=="ELF32" else 62).to_bytes(2,"little");p.write_bytes(b)
        elif kind=="OpenXR-json":p.write_text('{"runtime":{"library_path":"wineopenxr.dll"}}')
        else:p.write_text("synthetic only")
    for row in a.requirements():
        if row["condition"] in ("default-required","feature-required"):put(row)
    good=a.inventory(d);assert good["missing_or_invalid_default"]==0 and good["missing_or_invalid_feature"]==0
    assert all(r["match"] and r["observed"]["state"]=="absent" for r in good["rows"] if r["condition"]=="not-built")
    expected=d/"files/lib/wine/x86_64-windows/vrclient_x64.dll";alias=expected.with_name("vrclient.dll")
    expected.rename(alias)
    red=a.inventory(d)
    vr=next(r for r in red["rows"] if r["path"].endswith("x86_64-windows/vrclient_x64.dll"))
    assert red["missing_or_invalid_default"]==1 and vr["observed"]["state"]=="absent"
    assert any(x["path"].endswith("x86_64-windows/vrclient.dll") and x["actual_kind"]=="PE64" for x in vr["aliases"])
    expected.symlink_to("missing.dll")
    assert next(r for r in a.inventory(d)["rows"] if r["path"]==vr["path"])["observed"]["state"]=="dangling-link"
    expected.unlink();expected.write_bytes(pe(32))
    assert next(r for r in a.inventory(d)["rows"] if r["path"]==vr["path"])["observed"]["actual_kind"]=="PE32"
    expected.unlink();expected.symlink_to(alias.name)
    assert a.inventory(d)["missing_or_invalid_default"]==0
    # Optional d3d12core absent remains reported, not a default false positive.
    assert any(not r["match"] and r["condition"]=="optional" and r["path"].endswith("d3d12core.dll") for r in a.inventory(d)["rows"])
print("7 synthetic inventory controls passed: complete default/feature, intentional ABI absences, wrong filename/ABI, dangling/safe link, optional classification")
