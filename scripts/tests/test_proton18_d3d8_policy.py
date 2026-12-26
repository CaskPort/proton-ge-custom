#!/usr/bin/env python3
"""Exercise exact patched launcher AST with disposable PE-shaped fixtures."""
import ast,errno,filecmp,os,pathlib,shutil,stat,tempfile,types
from pathlib import Path
tree=ast.parse((Path(__file__).resolve().parents[2]/"proton").read_text())
compat=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=="CompatData")
helper=next(n for n in compat.body if isinstance(n,ast.FunctionDef) and n.name=="prepare_wined3d_d3d8")
setup=next(n for n in compat.body if isinstance(n,ast.FunctionDef) and n.name=="setup_prefix")
# Exact backend selection branch (not independently rewritten in tests).
branch=next(n for n in ast.walk(setup) if isinstance(n,ast.If) and isinstance(n.test,ast.Name) and n.test.id=="use_dxvk_d3d8")
dxvk_loop=next(n for n in ast.walk(setup) if isinstance(n,ast.For) and isinstance(n.iter,ast.Name) and n.iter.id=="dxvkfiles")
def pe(bits,tag):
    b=bytearray(128);b[:2]=b"MZ";b[60:64]=(64).to_bytes(4,"little");b[64:68]=b"PE\0\0";b[68:70]=(0x14c if bits==32 else 0x8664).to_bytes(2,"little")
    return bytes(b)+tag.encode()
def try_copy(src,dst,prefix,track_file,link_debug):
    dst=Path(prefix)/dst/Path(src).name
    if not dst.exists():track_file.write(str(dst.relative_to(prefix))+"\n")
    shutil.copyfile(src,dst)
    if Path(str(src)+".debug").exists():
        debug=Path(str(dst)+".debug")
        if os.path.lexists(debug):debug.unlink()
        else:track_file.write(str(debug.relative_to(prefix))+"\n")
        debug.symlink_to(str(src)+".debug")
with tempfile.TemporaryDirectory() as directory:
    d=Path(directory);default=d/"default";dxvk=d/"dxvk";prefix=d/"pfx";track=d/"tracked_files"
    for path in (default/"drive_c/windows/syswow64",dxvk/"i386-windows",dxvk/"x86_64-windows",prefix/"drive_c/windows/syswow64",prefix/"drive_c/windows/system32"):path.mkdir(parents=True)
    wine=default/"drive_c/windows/syswow64/d3d8.dll";wine.write_bytes(pe(32,"wine32"))
    dx32=dxvk/"i386-windows/d3d8.dll";dx32.write_bytes(pe(32,"dxvk32"))
    dx64=dxvk/"x86_64-windows/d3d8.dll";dx64.write_bytes(pe(64,"dxvk64"))
    Path(str(dx64)+".debug").write_text("known debug")
    p32=prefix/"drive_c/windows/syswow64/d3d8.dll";p64=prefix/"drive_c/windows/system32/d3d8.dll";debug=Path(str(p64)+".debug")
    track.write_text("keep-entry\n")
    proton=types.SimpleNamespace(default_pfx_dir=str(default)+"/",arch_pe_dir=lambda folder,wow64:str(dxvk/("i386-windows" if wow64 else "x86_64-windows"))+"/")
    session=types.SimpleNamespace(dlloverrides={})
    env=dict(os=os,errno=errno,stat=stat,filecmp=filecmp,tempfile=tempfile,g_proton=proton,g_session=session,try_copy=try_copy)
    exec(compile(ast.Module(body=[helper],type_ignores=[]),"<exact helper>","exec"),env)
    self=types.SimpleNamespace(prefix_dir=str(prefix)+"/",tracked_files_file=str(track))
    def run(use_dxvk):
        session.dlloverrides={}
        if not use_dxvk:env["prepare_wined3d_d3d8"](self)
        with track.open("a") as f:
            scope=dict(env,self=self,use_dxvk_d3d8=use_dxvk,dxvkfiles=[],wined3dfiles=[],tracked_files=f)
            exec(compile(ast.Module(body=[branch,dxvk_loop],type_ignores=[]),"<exact backend branch>","exec"),scope)
    run(False)
    assert p32.read_bytes()==wine.read_bytes() and not p64.exists()
    run(True)
    assert p32.read_bytes()==dx32.read_bytes() and p64.read_bytes()==dx64.read_bytes() and debug.is_symlink()
    assert session.dlloverrides["d3d8"]=="n"
    run(False)
    assert p32.read_bytes()==wine.read_bytes() and not p64.exists() and not os.path.lexists(debug)
    assert "drive_c/windows/system32/d3d8.dll" not in track.read_text().splitlines()
    assert "keep-entry" in track.read_text()
    # Untracked but byte-identical user file must be retained.
    p64.write_bytes(dx64.read_bytes());run(False);assert p64.exists()
    # Tracked path containing a user replacement must also be retained.
    with track.open("a") as f:f.write("drive_c/windows/system32/d3d8.dll\n")
    p64.write_bytes(pe(64,"user replacement"));run(False);assert p64.read_bytes()==pe(64,"user replacement")
    # Even tracked identical bytes reached through a user symlink are not
    # Proton's regular copied file; preserve link and external target.
    external=d/"external.dll";external.write_bytes(dx64.read_bytes())
    p64.unlink();p64.symlink_to(external)
    run(False);assert p64.is_symlink() and external.read_bytes()==dx64.read_bytes()
    p64.unlink();p64.write_bytes(dx64.read_bytes())
    # Missing ownership file (normal copy_pfx creates it) is a conservative
    # no-delete path; the caller's append later creates a fresh tracker.
    track.unlink();run(False);assert p64.read_bytes()==dx64.read_bytes()
    with track.open("a") as f:f.write("drive_c/windows/system32/d3d8.dll\n")
    # A failed ownership rewrite must not delete anything or claim success.
    real_replace=os.replace
    def fail_replace(*args):
        raise OSError("synthetic tracker write failure")
    os.replace=fail_replace
    try:
        try:run(False);raise AssertionError("tracker failure swallowed")
        except OSError as e:assert str(e)=="synthetic tracker write failure"
    finally:os.replace=real_replace
    assert p64.read_bytes()==dx64.read_bytes() and "drive_c/windows/system32/d3d8.dll" in track.read_text()
    # Missing required i386 Wine source must fail before stale x64 deletion.
    wine.unlink()
    try:run(False);raise AssertionError("missing source accepted")
    except FileNotFoundError:pass
    assert p64.read_bytes()==dx64.read_bytes()
print("D3D8 exact AST controls: fresh default, DXVK both ABI, switch back cleanup, untracked/user replacement preserved, missing source red before cleanup")
