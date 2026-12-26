import hashlib, os, pathlib, subprocess, sys, tempfile
here=pathlib.Path(__file__).resolve().parent
script=here.parents[1]/'default_pfx.py'; extractor=here.parent/'ci'/'proton-smoke-build-excerpt.py'
def run_case(case, diagnostic=True, arm=False):
    with tempfile.TemporaryDirectory() as d:
        root=pathlib.Path(d); dist=root/'files'; b=dist/('bin-arm64' if arm else 'bin'); b.mkdir(parents=True)
        pfx=root/'prefix'; order=root/'order'
        # Standalone fake child binaries verify exact arguments and env, not actual Wine.
        wine=b/'wine'; server=b/'wineserver'
        wine.write_text('''#!/bin/sh
set -eu
test "$#" = 1 && test "$1" = wineboot
test "$WINEDEBUG" = -all
test "$WINEDLLPATH" = "$FAKE_DIST/lib/vkd3d"
case "$LD_LIBRARY_PATH" in "$FAKE_DIST/lib/"*) ;; *) exit 90 ;; esac
printf 'wineboot\\n' >> "$FAKE_ORDER"
if [ "$CASE" = boot ]; then
  echo 'wine: could not load kernel32.dll, status c0000135' >&2
  echo 'Authorization: Bearer synthetic-secret-do-not-emit' >&2
  exit 53
fi
mkdir -p "$WINEPREFIX/dosdevices"
if [ "$CASE" = drive ]; then mkdir "$WINEPREFIX/dosdevices/c:"; fi
if [ "$CASE" != user ]; then printf 'WINE REGISTRY Version 2\\n' > "$WINEPREFIX/user.reg"; fi
if [ "$CASE" != system ]; then printf 'WINE REGISTRY Version 2\\n' > "$WINEPREFIX/system.reg"; fi
''')
        server.write_text('''#!/bin/sh
set -eu
test "$#" = 1 && test "$1" = -w
printf 'wineserver\\n' >> "$FAKE_ORDER"
if [ "$CASE" = server ]; then
  echo 'wineserver: access denied on synthetic path' >&2
  exit 7
fi
''')
        for p in [wine,server]:p.chmod(0o755)
        if case=='missing-bin': wine.unlink()
        env=os.environ.copy();env.update(FAKE_DIST=str(dist),FAKE_ORDER=str(order),CASE=case)
        if diagnostic:env['PROTON_DEFAULT_PFX_DIAGNOSTIC']='1'
        else:env.pop('PROTON_DEFAULT_PFX_DIAGNOSTIC',None)
        p=subprocess.run([sys.executable,str(script),str(pfx),str(dist),str(int(arm))],env=env,text=True,capture_output=True)
        both=p.stdout+p.stderr
        if case=='ok':
            assert p.returncode==0,both
            assert order.read_text()=='wineboot\nwineserver\n'
            assert ('PROTON_DEFAULT_PFX system-registry ok' in both)==diagnostic
            return tuple((pfx/x).read_bytes() for x in ('user.reg','system.reg'))
        assert p.returncode!=0,(case,both)
        if case=='boot':
            assert order.read_text()=='wineboot\n'
            expected='wineboot failed child-exit 53'
        elif case=='server':
            assert order.read_text()=='wineboot\nwineserver\n'
            expected='wineserver-wait failed child-exit 7'
        elif case=='missing-bin':
            assert not order.exists()
            expected='wineboot failed os-error FileNotFoundError 2 wine'
        elif case=='drive':
            expected='drive-links failed os-error IsADirectoryError 21 other'
        elif case=='user':
            expected='user-registry failed os-error FileNotFoundError 2 user.reg'
        elif case=='system':
            expected='system-registry failed os-error FileNotFoundError 2 system.reg'
        assert 'PROTON_DEFAULT_PFX '+expected in both,(case,both)
        # New extractor recognizes exact markers even beyond its global tail cap.
        # Preserve the true merged ordering from one subprocess stream in re-run.
        if case=='boot':
            order.unlink()
            merged=subprocess.run([sys.executable,str(script),str(pfx),str(dist),'0'],env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            both=merged.stdout
        log=root/'make.log';log.write_text('noise\n'*1000+both+'error: unrelated\n'*100)
        report=subprocess.check_output([sys.executable,str(extractor),str(log)],text=True)
        assert expected in report and 'synthetic-secret-do-not-emit' not in report and str(root) not in report,report
        if case=='boot': assert 'wine-loader-status c0000135' in report,report
assert run_case('ok',False)==run_case('ok')
assert run_case('ok',False,True)==run_case('ok',True,True)
for case in ('boot','server','missing-bin','drive','user','system'):run_case(case)
# Container invocation uses explicit override via recursive Make invocation.
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)/'Makefile';p.write_text('outer:\n\t$(MAKE) $(MFLAGS) $(MAKEOVERRIDES) inner\ninner:\n\t@test "$$PROTON_DEFAULT_PFX_DIAGNOSTIC" = 1\n')
    subprocess.run(['make','-f',str(p),'PROTON_DEFAULT_PFX_DIAGNOSTIC=1','outer'],check=True,capture_output=True,cwd=d)
print('10 controls passed: 4 success parity invocations and 6 failure phases; Make override propagation also passed')

# A child exits 1 while a descendant keeps its stderr pipe open. The direct
# status must remain observable, and the helper must not wait for EOF.
import importlib.util, time, signal
spec=importlib.util.spec_from_file_location("default_pfx",script)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
with tempfile.TemporaryDirectory() as directory:
    pidfile=pathlib.Path(directory)/"descendant.pid"
    child_code="""import os,sys,time
pid=os.fork()
if pid==0:
    open(sys.argv[1],'w').write(str(os.getpid()))
    time.sleep(30)
    os._exit(0)
while not os.path.exists(sys.argv[1]):
    time.sleep(.01)
print('direct child exit',file=sys.stderr,flush=True)
os._exit(1)
"""
    start=time.monotonic()
    try:
        try:
            mod.diagnostic_child("wineboot",[sys.executable,"-c",child_code,str(pidfile)],env=os.environ.copy(),check=True)
            raise AssertionError("expected direct exit failure")
        except subprocess.CalledProcessError as exc:
            assert exc.returncode==1
        assert time.monotonic()-start < 6
    finally:
        if pidfile.exists():
            os.kill(int(pidfile.read_text()),signal.SIGTERM)
print("retained stderr direct-exit control passed")
