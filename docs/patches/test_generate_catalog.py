#!/usr/bin/env python3
"""Offline catalog regression tests using disposable Git repositories and text patches."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

GENERATOR = Path(os.environ.get("PROTON_CATALOG_GENERATOR", Path(__file__).with_name("generate_catalog.py"))).resolve()
EVIDENCE = "docs/patches/wine-pin-evidence.json"
PROTON_URL = "https://github.com/CaskPort/proton-ge-custom/blob"

def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=Catalog Tests",
                           "-c", "user.email=catalog-tests@example.invalid", *args],
                          check=True, text=True, capture_output=True).stdout.strip()

def put(repo, relative, content):
    path = repo / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)

def patch(label):
    return (f"Subject: [PATCH] Fixture {label}\n\n"
            "diff --git a/example.txt b/example.txt\n"
            "--- a/example.txt\n+++ b/example.txt\n@@ -1 +1 @@\n"
            f"-old\n+fixture {label}\n")

class WineInventoryTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.proton, self.wine = root / "proton", root / "wine"
        for repo in (self.proton, self.wine):
            repo.mkdir()
            git(repo, "init", "-q")
        put(self.wine, "scripts/apply-patches.sh", "# metadata only\n")
        put(self.wine, "patches/series.conf", "set\n")
        put(self.wine, "patches/set/definition", "# fixtures\n")
        put(self.wine, "patches/set/A.patch", patch("A"))
        put(self.wine, "patches/set/B.patch", patch("B"))
        put(self.wine, "patches/set/disabled/B-copy.patch", patch("B"))
        self.w = self.commit(self.wine, "Wine A+B")
        self.pin(self.w)
        put(self.proton, "patches/group/A.patch", patch("A"))
        put(self.proton, "patches/protonprep-valve-staging.sh",
            '# fixture only\nbash scripts/apply-patches.sh || exit 1\n')
        for p in ("Makefile.in", ".github/workflows/_job_build.yml", "scripts/pp-check.sh",
                  "patches/wine-mono/prepare.sh", "patches/em10debug.sh", "patches/video-rework.sh"):
            put(self.proton, p, "# fixture only\n")
        self.p0 = self.commit(self.proton, "Proton A")
        self.evidence = self.proton / EVIDENCE

    @staticmethod
    def commit(repo, message):
        git(repo, "add", "-A", "--", ".", ":!docs", ":!wine")
        git(repo, "commit", "-qm", message)
        return git(repo, "rev-parse", "HEAD")

    def pin(self, rev):
        git(self.proton, "update-index", "--add", "--cacheinfo", f"160000,{rev},wine")

    def generate(self, rev, *args, reason=None):
        result = subprocess.run([sys.executable, str(GENERATOR), "--repo", str(self.proton),
                                 "--baseline", rev, *args], text=True, capture_output=True)
        if reason:
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertIn(reason, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_same_pin_new_match_true_negative_and_pinned_script_lines(self):
        self.generate(self.p0, "--wine-repo", str(self.wine))
        initial_evidence = self.evidence.read_bytes()
        (self.proton / "patches/group/A.patch").unlink()
        put(self.proton, "patches/group/B.patch", patch("B"))
        put(self.proton, "patches/group/C.patch", patch("C"))
        put(self.proton, "patches/protonprep-valve-staging.sh",
            '# fixture only\n\nbash scripts/apply-patches.sh || exit 1\n'
            'apply_patch "../patches/group/B.patch"\n')
        p1 = self.commit(self.proton, "Proton B+C at the same Wine pin")
        self.generate(p1)
        docs = self.proton / "docs/patches"
        data = json.loads((docs / "catalog.json").read_text())
        rows = {entry["source"]: entry for entry in data["patches"]}
        self.assertEqual(rows["patches/group/B.patch"]["wine_blob_matches"], [
            {"path": "patches/set/B.patch", "series_line": 1},
            {"path": "patches/set/disabled/B-copy.patch", "series_line": None},
        ])
        self.assertEqual(rows["patches/group/C.patch"]["wine_blob_matches"], [])
        self.assertEqual(data["wine_pin"], self.w)
        self.assertEqual(self.evidence.read_bytes(), initial_evidence)
        self.assertEqual(json.loads(initial_evidence)["wine_patch_count"], 3)
        self.assertFalse((docs / "group/A.md").exists())
        self.assertIn(f"{PROTON_URL}/{p1}/patches/protonprep-valve-staging.sh#L4",
                      (docs / "group/B.md").read_text())
        self.assertIn(f"{PROTON_URL}/{p1}/patches/protonprep-valve-staging.sh#L3",
                      (docs / "README.md").read_text())
        self.assertIn("同一 blob はない", (docs / "group/C.md").read_text())
        self.generate(p1, "--check")

    def test_rejects_wrong_pin_and_legacy_or_incomplete_inventory(self):
        self.generate(self.p0, "--wine-repo", str(self.wine))
        full = json.loads(self.evidence.read_text())
        del full["schema"]
        self.evidence.write_text(json.dumps(full))
        self.generate(self.p0, "--check", reason="not a complete inventory")
        full["schema"] = 2
        full["patch_inventory"].pop(next(iter(full["patch_inventory"])))
        self.evidence.write_text(json.dumps(full))
        self.generate(self.p0, "--check", reason="patch count does not match")
        self.generate(self.p0, "--wine-repo", str(self.wine))
        put(self.wine, "patches/series.conf", "set\n# another commit\n")
        self.pin(self.commit(self.wine, "different Wine pin"))
        p2 = self.commit(self.proton, "Proton changes the Wine pin")
        self.generate(p2, "--check", reason="does not match the pinned Wine submodule commit")

if __name__ == "__main__":
    unittest.main()
