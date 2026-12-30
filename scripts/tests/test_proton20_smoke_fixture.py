#!/usr/bin/env python3
"""Execute the exact revised reusable job shell snippets with isolated fixtures."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]
JOB = ROOT / ".github/workflows/_job_smoke.yml"
STEPS = yaml.safe_load(JOB.read_text())["jobs"]["smoke"]["steps"]
BOOT = next(s["run"] for s in STEPS if s.get("id") == "run").replace("${{ steps.extract.outputs.proton_dir }}", "./p")
ASSERT = next(s["run"] for s in STEPS if s.get("name") == "Assert sentinel and prefix")

PROTON = """#!/bin/bash
set -eu
test "$#" -eq 4
test "$1" = run
test "$2" = cmd.exe
test "$3" = /c
test "$4" = 'echo %SENTINEL%>C:\\proton20-file.txt'
prefix="$STEAM_COMPAT_DATA_PATH/pfx"
mkdir -p "$prefix/drive_c"
touch "$prefix/system.reg" "$prefix/user.reg"
w="$prefix/drive_c/proton20-file.txt"
case "$CASE" in
 exact) printf '%s\\r\\n' "$SENTINEL" > "$w";;
 lf) printf '%s\\n' "$SENTINEL" > "$w";;
 wrong) printf 'wrong\\n' > "$w";;
 extra) printf '%s\\nextra\\n' "$SENTINEL" > "$w";;
 missing) :;;
 deferred) :;;
 symlink) printf '%s\\n' "$SENTINEL" > "$prefix/forged"; ln -s ../forged "$w";;
 dir) mkdir "$w";;
 hive_missing) printf '%s\\n' "$SENTINEL" > "$w"; rm "$prefix/user.reg";;
 hive_symlink) printf '%s\\n' "$SENTINEL" > "$w"; rm "$prefix/user.reg"; ln -s system.reg "$prefix/user.reg";;
 nonzero) printf '%s\\n' "$SENTINEL" > "$w"; exit 5;;
 timeout) printf '%s\\n' "$SENTINEL" > "$w"; exit 124;;
 *) exit 99;;
esac
"""

class FixtureTests(unittest.TestCase):
    def exercise(self, case, expected_boot=True, expected_pass=False, old_prefix=False, late=False):
        with tempfile.TemporaryDirectory() as td:
            t = Path(td)
            (t / "p").mkdir()
            (t / "bin").mkdir()
            for path, body in ((t / "p/proton", PROTON), (t / "bin/xvfb-run", '#!/bin/bash\nshift\nexec "$@"\n')):
                path.write_text(body)
                path.chmod(0o755)
            env = dict(os.environ, PATH=str(t / "bin") + ":" + os.environ["PATH"],
                       SENTINEL="PROTON_SMOKE_OK_123_1", GITHUB_OUTPUT=str(t / "out"), CASE=case)
            witness = t / "smoke-compat/pfx/drive_c/proton20-file.txt"
            if old_prefix:
                witness.parent.mkdir(parents=True)
                witness.write_text(env["SENTINEL"] + "\n")
            def run(script):
                return subprocess.run(["bash", "-e", "-o", "pipefail", "-c", script], cwd=td, env=env, capture_output=True)
            result = run(BOOT)
            self.assertEqual(result.returncode == 0, expected_boot, result.stderr)
            if not expected_boot:
                return
            if late:
                witness.write_text(env["SENTINEL"] + "\n")
            self.assertEqual((t / "smoke-stdout.log").stat().st_size, 0)
            result = run(ASSERT)
            self.assertEqual(result.returncode == 0, expected_pass, result.stderr)

    def test_good_crlf_and_lf(self):
        for case in ("exact", "lf"):
            with self.subTest(case=case):
                self.exercise(case, expected_pass=True)
    def test_no_execution_wrong_or_extra(self):
        for case in ("missing", "wrong", "extra", "dir", "symlink"):
            with self.subTest(case=case):
                self.exercise(case)
    def test_late_token_fails(self):
        self.exercise("deferred", late=True)
    def test_prefix_freshness(self):
        self.exercise("exact", expected_boot=False, old_prefix=True)
    def test_hive_failure(self):
        for case in ("hive_missing", "hive_symlink"):
            with self.subTest(case=case):
                self.exercise(case)
    def test_nonzero_and_timeout(self):
        for case in ("nonzero", "timeout"):
            with self.subTest(case=case):
                self.exercise(case, expected_boot=False)

if __name__ == "__main__":
    unittest.main()
