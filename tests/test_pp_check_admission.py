"""Unit witnesses for literal pp-check shell stages in disposable local roots.

Not a full Wine patch-stack or build test. No production checkout, network,
or real submodule is touched. The unrelated patch count is a fixed fixture.
"""
import io
import os
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=(ROOT/"scripts/pp-check.sh").read_text()
REAL_GIT=subprocess.check_output(["which","git"],text=True).strip()

def cut(start,end):
    return SCRIPT[SCRIPT.index(start):SCRIPT.index(end,SCRIPT.index(start))]

def helper():
    m=re.search(r'^require_stage\(\) \{\n.*?^\}',SCRIPT,re.M|re.S)
    return m.group()+"\n" if m else ""

def verdict():
    return SCRIPT[SCRIPT.rindex('    if [ "$CHECK_MODE" = "1" ]; then'):]

COPY=cut('    echo "WINE: -WINEOPENXR- copy files into wine"','    # REMOVED 2026-11-25')
STAGING=cut('    echo "WINE: -STAGING- applying staging patches"','    # Manual sets use')
ENTER=cut('### (2) WINE PATCHING ###', '### (2-0)')
EXPORT=re.search(r'^    export_shadow\(\) \{\n.*?^    \}',SCRIPT,re.M|re.S).group()
ALLOC=cut('        SHADOW_PARENT="$(mktemp -d ', '        trap ')

def run(parts, cwd, env):
    body=helper()+'\nCHECK_MODE=1; PASS_COUNT=17; FAIL_COUNT=0\n'+parts
    return subprocess.run(["bash","-c",body],cwd=cwd,env=env,capture_output=True,text=True,timeout=20)

class Gate(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.d=Path(self.t.name);self.work=self.d/"wine";self.work.mkdir()
        self.bin=self.d/"bin";self.bin.mkdir()
        self.env=dict(PATH=str(self.bin)+":"+os.environ["PATH"],HOME=str(self.d),
                      LC_ALL="C.UTF-8",REAL_GIT=REAL_GIT,FIXTURE=str(self.d),
                      GIT_ALLOW_PROTOCOL="file",GIT_CONFIG_NOSYSTEM="1",
                      GIT_AUTHOR_NAME="fixture",GIT_AUTHOR_EMAIL="fixture@example.invalid",
                      GIT_COMMITTER_NAME="fixture",GIT_COMMITTER_EMAIL="fixture@example.invalid")
    def fake(self,name,body):
        p=self.bin/name;p.write_text("#!/bin/bash\nset -eu\n"+body);p.chmod(0o700)
    def assert_red(self,r,witness):
        self.assertNotEqual(r.returncode,0,(r.stdout,r.stderr))
        self.assertIn(witness,r.stdout+r.stderr)
        self.assertNotIn("check passed",r.stdout)
        self.assertNotIn("UNEXPECTED_CONTINUATION",r.stdout)
    def test_staging_failure_not_green(self):
        p=self.d/"wine-staging/staging/patchinstall.py";p.parent.mkdir(parents=True)
        p.write_text("#!/bin/sh\nexit 42\n");p.chmod(0o700)
        r=run(STAGING+"\necho UNEXPECTED_CONTINUATION\n"+verdict(),self.work,self.env)
        self.assert_red(r,"wine-staging")
    def test_missing_wineopenxr_not_green(self):
        r=run(COPY+"\necho UNEXPECTED_CONTINUATION\n"+verdict(),self.work,self.env)
        self.assert_red(r,"wineopenxr")
    def test_failed_shadow_entry_stops(self):
        e=dict(self.env,SHADOW=str(self.d/"missing"))
        r=run(ENTER+"\necho UNEXPECTED_CONTINUATION\n"+verdict(),self.work,e)
        self.assert_red(r,"shadow")
    def test_allocation_failure_stops_before_shadow_path(self):
        self.fake("mktemp","exit 1\n")
        r=run(ALLOC+"\necho UNEXPECTED_CONTINUATION\n",self.work,self.env)
        self.assert_red(r,"shadow")
    def test_partial_archive_does_not_initialize_shadow(self):
        # A valid tar stream followed by git exit 128; tar succeeds anyway.
        tar=self.d/"partial.tar"
        with tarfile.open(tar,"w") as a:
            i=tarfile.TarInfo("partial.txt");i.size=7;a.addfile(i,io.BytesIO(b"partial"))
        self.fake("git",'''if [[ "$*" == "-C wine archive HEAD" || "$*" == "-C wine archive $WINE_SOURCE_PIN" ]]; then
cat "$FIXTURE/partial.tar"
exit 128
fi
exec "$REAL_GIT" "$@"\n''')
        dst=self.d/"shadow"
        r=run(EXPORT+"\nexport_shadow "+str(dst)+"\n",self.d,dict(self.env,WINE_SOURCE_PIN="a"*40))
        self.assertNotEqual(r.returncode,0,(r.stdout,r.stderr))
        self.assertFalse((dst/".git").exists(),"partial archive initialized")
    def test_valid_archive_creates_complete_shadow(self):
        (self.work/"source.txt").write_text("exact source")
        subprocess.run([REAL_GIT,"init","-q",str(self.work)],env=self.env,check=True)
        subprocess.run([REAL_GIT,"-C",str(self.work),"add","source.txt"],env=self.env,check=True)
        subprocess.run([REAL_GIT,"-C",str(self.work),"commit","-qm","source"],env=self.env,check=True)
        dst=self.d/"shadow"
        pin=subprocess.check_output([REAL_GIT,"-C",str(self.work),"rev-parse","HEAD"],text=True,env=self.env).strip()
        r=run(EXPORT+"\nexport_shadow "+str(dst)+"\n",self.d,dict(self.env,WINE_SOURCE_PIN=pin))
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((dst/"source.txt").read_text(),"exact source")
        self.assertTrue((dst/".git").is_dir())
        self.assertEqual((self.work/"source.txt").read_text(),"exact source")
    def test_successful_shadow_entry(self):
        p=self.d/"existing-shadow";p.mkdir()
        r=run(ENTER+"\npwd\n",self.work,dict(self.env,SHADOW=str(p)))
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(r.stdout.strip(),str(p))
    def test_successful_allocation(self):
        e=dict(self.env,TMPDIR=str(self.d))
        r=run(ALLOC+'\nprintf "%s\n" "$SHADOW"\n',self.work,e)
        self.assertEqual(r.returncode,0,r.stderr)
        shadow=Path(r.stdout.strip())
        self.assertEqual(shadow.parent.parent,self.d)
        self.assertTrue(shadow.parent.is_dir())
        self.assertEqual(shadow.name,"wine")

    def test_successful_staging_and_copy_keep_gate_green(self):
        p=self.d/"wine-staging/staging/patchinstall.py";p.parent.mkdir(parents=True)
        p.write_text("#!/bin/sh\nexit 0\n");p.chmod(0o700)
        p=self.d/"wineopenxr";p.mkdir();(p/"example.txt").write_text("source")
        r=run(COPY+STAGING+verdict(),self.work,self.env)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertIn("check passed",r.stdout)
        self.assertEqual((self.work/"dlls/wineopenxr/example.txt").read_text(),"source")

if __name__=="__main__":
    unittest.main()
