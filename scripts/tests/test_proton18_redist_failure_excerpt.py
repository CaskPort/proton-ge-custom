import importlib.util,os,pathlib,shutil,subprocess,tempfile
ci=pathlib.Path(__file__).resolve().parents[1]/"ci"
spec=importlib.util.spec_from_file_location("filter",ci/"proton18-redist-failure-excerpt.py")
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
assert f.select("Traceback (most recent call last):")
assert f.select('  File "/home/private/secret-path/proton", line 19, in read')=="File <path>/proton, line 19, in read"
assert f.select("ModuleNotFoundError: No module named 'vdf'")=="ModuleNotFoundError: No module named 'vdf'"
assert f.select("xvfb-run: error: Xvfb failed to start")
assert f.select("wine: socket : Function not implemented")
assert f.select("PROTON18_PE_BITS=32 TOKEN=P18_123_1")
assert "private" not in f.select("Proton: error: '/home/private path/secret/file' failed")
assert "secret" not in f.select("FileNotFoundError: [Errno 2] '/home/secret/file'")
assert f.select("Proton: Authorization: Bearer secret")==None
assert f.select("Proton: github_pat_123456789abcdef")=="Proton: [redacted token]"
assert f.select('WINE REGISTRY Version 2') is None
assert f.select('arbitrary raw text') is None
with tempfile.TemporaryDirectory() as directory:
    d=pathlib.Path(directory);p=d/"log";p.write_text("xvfb-run: error: Xvfb failed to start\n"*1000)
    import io,contextlib
    out=io.StringIO()
    with contextlib.redirect_stdout(out):f.extract(p,"stderr")
    assert len(out.getvalue().splitlines())==51 and len(out.getvalue())<15000
print("runtime excerpt recognized errors, frame redaction, credential suppression and bounded tail controls passed")
# Test the shell loop with harmless fake launcher/Xvfb/server/quiescence only.
# Replace xvfb-run executable path only in a disposable copy of the script.
for case in ("red32","cleanup-red32","green"):
    with tempfile.TemporaryDirectory() as directory:
        d=pathlib.Path(directory);source=d/"source";c=source/"scripts/ci";c.mkdir(parents=True)
        for name in ("proton18-redist-failure-excerpt.py","proton-smoke-build-excerpt.py"):shutil.copyfile(ci/name,c/name)
        launcher=d/"product/proton";launcher.parent.mkdir()
        launcher.write_text("""#!/bin/bash
set -eu
if [[ "$2" == *probe-32.exe && "${STEAM_COMPAT_DATA_PATH}" == *red* ]]; then
  echo 'ModuleNotFoundError: No module named synthetic' >&2;exit 1
fi
if [[ "$STEAM_COMPAT_DATA_PATH" == */dxvk64/compat ]]; then
  [[ "${PROTON_DXVK_D3D8:-}" == 1 ]]
else
  [[ -z "${PROTON_DXVK_D3D8:-}" ]]
fi
mkdir -p "$STEAM_COMPAT_DATA_PATH/pfx"
touch "$STEAM_COMPAT_DATA_PATH/pfx/system.reg" "$STEAM_COMPAT_DATA_PATH/pfx/user.reg"
bits=64;[[ "$2" != *probe-32.exe ]] || bits=32
echo "PROTON18_PE_BITS=$bits TOKEN=$3"
""")
        launcher.chmod(0o755);server=launcher.parent/"files/bin/wineserver";server.parent.mkdir(parents=True)
        server.write_text('#!/bin/sh\n[ "$1" != "-k" ]\n');server.chmod(0o755)
        xvfb=c/"fake-xvfb";xvfb.write_text('#!/bin/sh\nshift\nexec "$@"\n');xvfb.chmod(0o755)
        checker=c/"proton18-replay-unpack.py"
        checker.write_text("""import pathlib,sys
if sys.argv[1]=="--snapshot-proc":pathlib.Path(sys.argv[2]).write_text("[]")
else:
    if "cleanup-red32/default32" in sys.argv[2]:
        print("PREFIX_PROC_QUIESCENCE live=1 unknown=0");sys.exit(1)
    print("PREFIX_PROC_QUIESCENCE live=0 unknown=0 preexisting_opaque=0")
""")
        (c/"proton18-redist-stage-proof.py").write_text("print('synthetic copy proof')\n")
        smoke=c/"proton18-redist-smoke.sh"
        smoke.write_text((ci/smoke.name).read_text().replace("xvfb-run -a",str(xvfb)+" -a"))
        work=d/case;work.mkdir()
        result=subprocess.run(["bash",str(smoke),str(launcher.parent),str(work),str(source),"P18_123_1"],capture_output=True,text=True)
        assert (result.returncode==0)==(case=="green"),(case,result)
        assert (work/"default64").exists()==(case!="cleanup-red32"),case
        assert (work/"dxvk64").exists()==(case=="green"),case
        receipt=(work/"default32/receipt.txt").read_text()
        if case=="green":assert "FRESH_PREFIX PASS" in receipt,receipt
        elif case=="red32":
            assert "FRESH_PREFIX FAIL" in receipt and "FRESH_PREFIX PASS" in (work/"default64/receipt.txt").read_text(),receipt
            assert "ModuleNotFoundError" in (work/"default32/failure-excerpt.txt").read_text()
        else:assert "live=1" in receipt
print("3 synthetic shell lane controls: red32 continues after quiescence, unknown/live stops, both defaults green enables isolated opt-in")
