import importlib.util, pathlib, tempfile, zipfile
root=pathlib.Path(__file__).resolve().parents[1]/"ci"
spec=importlib.util.spec_from_file_location("unpack",root/"proton18-replay-unpack.py")
u=importlib.util.module_from_spec(spec);spec.loader.exec_module(u)
for case in ("ok","bad-outer","bad-evidence","wrong-head","bad-archive","wrong-count"):
    with tempfile.TemporaryDirectory() as directory:
        d=pathlib.Path(directory);files=d/"files";(files/"bin").mkdir(parents=True);(files/"lib").mkdir()
        (files/"bin"/"wine").write_bytes(b"\x7fELFtest");(files/"bin"/"wine").chmod(0o755)
        (files/"bin"/"wineserver").symlink_to("wine")
        (files/"lib"/"test").write_text("runtime only")
        evidence=d/u.EVIDENCE
        evidence.write_text("\n".join("1: PROTON_DEFAULT_PFX "+m for m in ("wineboot begin","wineboot direct-exit 1","wineboot pipe-drain deadline","wineboot failed child-exit 1"))+"\n")
        prov=dict(u.EXPECTED,evidence_sha256=u.producer.sha256(evidence));out=d/"packed"
        u.producer.pack(files,out,prov)
        import json
        m=json.loads((out/u.MANIFEST).read_text())
        if case=="bad-evidence":evidence.write_text(evidence.read_text()+"changed")
        if case=="wrong-head":m["head"]="wrong"
        if case=="bad-archive":m["archive_sha256"]="0"*64
        if case=="wrong-count":m["members"]+=1
        (out/u.MANIFEST).write_text(json.dumps(m))
        bundle=d/"bundle.zip";receipt=d/"receipt.zip"
        with zipfile.ZipFile(bundle,"w") as z:
            for name in (u.ARCHIVE,u.MANIFEST):z.write(out/name,name)
        with zipfile.ZipFile(receipt,"w") as z:z.write(evidence,u.EVIDENCE)
        sha=u.producer.sha256(bundle) if case!="bad-outer" else "0"*64
        try:
            u.verify(bundle,receipt,d/"unpacked",u.EXPECTED,sha,u.producer.sha256(receipt))
            assert case=="ok"
            assert (d/"unpacked/files/bin/wineserver").is_symlink()
            assert (d/"unpacked/files/bin/wine").stat().st_mode&0o111
        except ValueError:
            assert case!="ok",case
print("6 archive replay synthetic verification controls passed")
# Exact-prefix/actual runtime process witnesses and fixed trace output only.
with tempfile.TemporaryDirectory() as directory:
    d=pathlib.Path(directory);proc=d/"proc";proc.mkdir();runtime=d/"runtime";runtime.mkdir();prefix=d/"pfx"
    def process(pid,uid,state,exe,env,missing_env=False):
        p=proc/str(pid);p.mkdir()
        (p/"status").write_text(f"State:\t{state}\nUid:\t{uid}\t{uid}\t{uid}\t{uid}\n")
        if exe is not None:(p/"exe").symlink_to(exe)
        if not missing_env:(p/"environ").write_bytes(env)
        return p
    import os,shutil
    marker=b"WINEPREFIX="+os.fsencode(prefix)
    uid=os.getuid()
    process(1,uid+1,"S",runtime/"bin/wine",marker) # foreign UID untouched
    process(2,uid,"Z",None,b"") # dead process ignored
    process(3,uid,"S","/usr/bin/bash",b"WINEPREFIX=/different\0")
    assert u.scan_prefix_processes(proc,prefix,runtime,uid)==(0,0,0)
    process(4,uid,"S","/usr/bin/other",marker+b"\0SECRET=not-retained")
    assert u.scan_prefix_processes(proc,prefix,runtime,uid)==(1,0,0)
    process(5,uid,"S",runtime/"bin/wineserver",b"",True)
    assert u.scan_prefix_processes(proc,prefix,runtime,uid)==(2,0,0)
    process(6,uid,"S","/usr/bin/other",b"",True)
    assert u.scan_prefix_processes(proc,prefix,runtime,uid)==(2,1,0)
    # Same PID/starttime preexisting opaque is distinguishable from a new
    # opaque PID or PID reuse, and never overrides a positive exact match.
    def stat(pid,start):
        (proc/str(pid)/"stat").write_text(f"{pid} (opaque) S "+" ".join(["0"]*18+[str(start)])+"\n")
    stat(4,100);stat(5,101);stat(6,102)
    before=u.snapshot_identities(proc)
    assert u.scan_prefix_processes(proc,prefix,runtime,uid,before)==(2,0,1)
    stat(6,103)
    assert u.scan_prefix_processes(proc,prefix,runtime,uid,before)==(2,1,0)
    shutil.rmtree(proc/"4");shutil.rmtree(proc/"5");shutil.rmtree(proc/"6")
    assert u.scan_prefix_processes(proc,prefix,runtime,uid)==(0,0,0)
    (d/"raw.log").write_bytes(b"wine: socket : Function not implemented\nSECRET=no-log\n")
    (d/"syscall.42").write_text('[  41] [00007fabcdef] socket(AF_UNIX, SOCK_STREAM|SOCK_CLOEXEC, 0) = -1 ENOSYS (Function not implemented)\n > /path/libc.so.6(socket+0x10)[0xabc]\n > /path/ntdll.so(server_connect+0x11)[0xabc]\nconnect(5, {sun_path="/private-secret"}, 100) = -1 ECONNREFUSED\n')
    u.summarize_trace(d)
    summary=(d/"trace-summary.txt").read_text()
    assert 'TRACE_WINE_SOCKET_ENOSYS yes' in summary and 'socket AF_UNIX SOCK_STREAM|SOCK_CLOEXEC 0 ENOSYS' in summary
    assert 'connect ECONNREFUSED' in summary and 'secret' not in summary.lower() and '42' not in summary
    assert 'TRACE_ENOSYS_NR 41' in summary and 'STACK_MODULE libc.so.6' in summary and 'STACK_MODULE ntdll.so' in summary and '/path/' not in summary
    (d/"raw.log").write_bytes(b"noise wine: socket : Function not implemented\n")
    u.summarize_trace(d)
    assert "TRACE_WINE_SOCKET_ENOSYS no" in (d/"trace-summary.txt").read_text()
print("7 additional synthetic process absence/foreign UID/live/unknown and bounded trace marker controls passed")

# Compile the exact diagnostic interposer and inject an ENOSYS-returning
# next implementation. The original return/errno must remain unchanged even
# when the direct syscall produces a different result.
import subprocess, os
with tempfile.TemporaryDirectory() as directory:
    d=pathlib.Path(directory)
    native=d/"native";probe=d/"probe.so";fake=d/"fake.so"
    src=root/"proton18-socket-probe.c"
    subprocess.run(["cc","-Wall","-Wextra","-Werror",str(src),"-o",str(native)],check=True)
    subprocess.run(["cc","-Wall","-Wextra","-Werror","-DINTERPOSE","-shared","-fPIC",str(src),"-ldl","-o",str(probe)],check=True)
    (d/"fake.c").write_text("#include <errno.h>\nint socket(int a,int b,int c){(void)a;(void)b;(void)c;errno=ENOSYS;return -1;}\n")
    subprocess.run(["cc","-shared","-fPIC",str(d/"fake.c"),"-o",str(fake)],check=True)
    run=subprocess.run([str(native)],env=dict(os.environ,LD_PRELOAD=f"{probe}:{fake}"),capture_output=True,text=True,check=True)
    assert "NATIVE_SOCKET flags=plain route=libc errno=38" in run.stdout,run
    assert "NATIVE_SOCKET flags=cloexec route=libc errno=38" in run.stdout,run
    assert "SOCKET_INTERPOSE bits=" in run.stderr and "original=38" in run.stderr,run
print("Native interposer preserves injected ENOSYS; opaque PID reuse and syscall-number/stack filters passed")
