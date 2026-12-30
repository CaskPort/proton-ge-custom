"""Verify canonical and deliberately reduced DS5 check scope with exact shell blocks."""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

SOURCE=(Path(__file__).resolve().parents[1]/"scripts/pp-check.sh").read_text()
START='    echo "WINE: -HOTFIX- Add proton DS5 patches"'
END='    echo "WINE: expose mapped Switch Pro'
LOOP=SOURCE[SOURCE.index(START):SOURCE.index(END,SOURCE.index(START))]
VERDICT=SOURCE[SOURCE.rindex('    if [ "$CHECK_MODE" = "1" ]; then'):]

def function(name):
    m=re.search(r"^"+re.escape(name)+r"\(\) \{\n.*?^\}",SOURCE,re.M|re.S)
    return m.group()+"\n" if m else ""

class Test(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.wine=self.root/"wine";self.wine.mkdir()
        self.patches=self.root/"patches/proton-ds5-haptic";self.patches.mkdir(parents=True)
        for p in ("0209-test-a.patch","0210-test-b.patch"):
            (self.patches/p).write_text("original")
        self.alt=self.root/"alternate";self.alt.mkdir()
        (self.alt/"0209-test-a.patch").write_text("alternative")
    def run_scope(self, args=("--check",), **overrides):
        env=dict(PATH=os.environ["PATH"],HOME=str(self.root),LC_ALL="C.UTF-8",
                 GIT_ALLOW_PROTOCOL="file",GIT_CONFIG_NOSYSTEM="1",
                 CALLS=str(self.root/"calls"),**overrides)
        (self.root/"calls").write_text("")
        body='CHECK_MODE=1; PASS_COUNT=0; FAIL_COUNT=0\n'
        body+=function("require_stage")+function("admit_check_scope")
        if function("admit_check_scope"):
            body+='require_stage check-scope admit_check_scope "$@"\n'
        body+='apply_patch() { printf "%s\\n" "$1" >> "$CALLS"; PASS_COUNT=$((PASS_COUNT+1)); }\n'
        body+=LOOP+VERDICT
        r=subprocess.run(["bash","-c",body,"fixture",*args],cwd=self.wine,
                         env=env,capture_output=True,text=True,timeout=10)
        return r,(self.root/"calls").read_text().splitlines()
    def test_canonical_full_scope(self):
        r,calls=self.run_scope()
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(len(calls),2)
        self.assertIn("check passed",r.stdout)
    def test_canonical_rejects_truncation(self):
        r,calls=self.run_scope(DS5_MAX="0209")
        self.assertNotEqual(r.returncode,0,(r.stdout,calls))
        self.assertFalse(calls)
        self.assertNotIn("check passed",r.stdout)
    def test_canonical_rejects_alternate_patch(self):
        r,calls=self.run_scope(DS5_OVR=str(self.alt))
        self.assertNotEqual(r.returncode,0,(r.stdout,calls))
        self.assertFalse(calls)
    def test_explicit_diagnostic_prefix_not_full_gate(self):
        r,calls=self.run_scope(("--check","--diagnostic-overrides"),DS5_MAX="0209")
        self.assertEqual(r.returncode,2,r.stderr)
        self.assertEqual(len(calls),1)
        self.assertIn("NOT VERIFIED",r.stdout)
        self.assertNotIn("check passed",r.stdout)
    def test_explicit_diagnostic_override_not_full_gate(self):
        r,calls=self.run_scope(("--check","--diagnostic-overrides"),DS5_OVR=str(self.alt))
        self.assertEqual(r.returncode,2,r.stderr)
        self.assertEqual(len(calls),2)
        self.assertEqual(calls[0],str(self.alt/"0209-test-a.patch"))
        self.assertIn("NOT VERIFIED",r.stdout)
    def test_invalid_override_or_flag_stops(self):
        for args,env in [
            (("--check","--diagnostic-overrides"),{"DS5_MAX":"invalid"}),
            (("--check","--diagnostic-overrides"),{"DS5_MAX":"123456"}),
            (("--check","--diagnostic-overrides"),{"DS5_OVR":str(self.root/"missing")}),
            (("--check","--diagnostic-overrides"),{}),
            (("--check","--other-flag"),{}),
        ]:
            with self.subTest(args=args,env=env):
                r,calls=self.run_scope(args,**env)
                self.assertNotEqual(r.returncode,0,(r.stdout,calls))
                self.assertFalse(calls)

if __name__=="__main__":
    unittest.main()
