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
        put(self.proton, ".gitmodules", '[submodule "wine"]\n\tpath = wine\n\turl = https://github.com/ExampleOwner/wine-fork.git\n')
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

    def test_definition_provenance_distinct_from_blob_and_series(self):
        # Exact file provenance (potential one-to-many), explicit directory with exact
        # basename, disabled set, nested files excluded, and name-only false match.
        put(self.wine, "patches/series.conf", "set\n# comment\n\nfile-port\nfolder-port\n# disabled-port\n")
        for name, description in (
            ("file-port", "Ported from GE-Proton group/Port.patch."),
            ("folder-port", "Ported from GE-Proton patches/group/. Rebased."),
            ("disabled-port", "Ported from GE-Proton patches/group/Disabled.patch."),
            ("name-only", "Unrelated fixture with similar filename."),
            ("malformed", "Ported from GE-Proton ../group/Decoy.patch."),
        ):
            put(self.wine, f"patches/{name}/definition", f"Feature: {name}\nDescription: {description}\n")
        put(self.wine, "patches/file-port/0001-port.patch", patch("changed first"))
        put(self.wine, "patches/file-port/0002-port.patch", patch("changed second"))
        put(self.wine, "patches/file-port/disabled/Port.patch", patch("not in glob"))
        put(self.wine, "patches/folder-port/Group.patch", patch("changed group"))
        put(self.wine, "patches/folder-port/disabled/Missing.patch", patch("not in glob"))
        put(self.wine, "patches/disabled-port/Disabled.patch", patch("changed disabled"))
        put(self.wine, "patches/name-only/Decoy.patch", patch("false match"))
        put(self.wine, "patches/malformed/Decoy.patch", patch("malformed claim"))
        self.pin(self.commit(self.wine, "Wine declared ports"))
        for name in ("Port", "Group", "Missing", "Disabled", "Decoy"):
            put(self.proton, f"patches/group/{name}.patch", patch(name))
        put(self.proton, "patches/other/Group.patch", patch("unrelated group"))
        rev = self.commit(self.proton, "Proton declared ports")
        self.generate(rev, "--wine-repo", str(self.wine))
        data = json.loads((self.proton / "docs/patches/catalog.json").read_text())
        rows = {r["source"]: r for r in data["patches"]}
        row = rows["patches/group/Port.patch"]
        self.assertEqual(row["configuration"], "標準経路での指定を確認できず")
        self.assertEqual(row["wine_blob_matches"], [])
        candidate = next(c for c in row["wine_port_targets"] if c["provenance"]["scope"] == "file")
        self.assertEqual(candidate["provenance"]["definition_path"], "patches/file-port/definition")
        self.assertEqual(candidate["provenance"]["definition_line"], 2)
        self.assertEqual(candidate["provenance"]["definition_blob"],
                         git(self.wine, "rev-parse", "HEAD:patches/file-port/definition"))
        self.assertEqual(candidate["series_line"], 4)
        self.assertEqual(candidate["series_index"], 2)
        self.assertTrue(candidate["series_enabled"])
        self.assertEqual(candidate["equivalence"], "unverified")
        self.assertEqual([p["path"] for p in candidate["target_patches"]], [
            "patches/file-port/0001-port.patch", "patches/file-port/0002-port.patch"])
        self.assertEqual(row["wine_port_status"], "configured_candidate")
        group = rows["patches/group/Group.patch"]["wine_port_targets"][0]
        self.assertEqual(group["provenance"]["scope"], "directory")
        self.assertEqual(group["match"], "directory_exact_basename")
        self.assertEqual(group["series_index"], 3)
        self.assertEqual([p["path"] for p in group["target_patches"]], ["patches/folder-port/Group.patch"])
        missing = rows["patches/group/Missing.patch"]
        self.assertEqual(missing["wine_port_status"], "declared_only")
        self.assertTrue(missing["wine_port_targets"][0]["series_enabled"])
        self.assertEqual(missing["wine_port_targets"][0]["target_patches"], [])
        disabled = next(c for c in rows["patches/group/Disabled.patch"]["wine_port_targets"]
                        if c["provenance"]["scope"] == "file")
        self.assertFalse(disabled["series_enabled"])
        self.assertIsNone(disabled["series_line"])
        self.assertIsNone(disabled["series_index"])
        self.assertEqual(rows["patches/group/Disabled.patch"]["wine_port_status"], "declared_only")
        self.assertEqual(rows["patches/other/Group.patch"]["wine_port_targets"], [])
        self.assertEqual(rows["patches/other/Group.patch"]["wine_port_status"], "no_definition_match")
        self.assertFalse(any(c["provenance"]["scope"] == "file"
                             for c in rows["patches/group/Decoy.patch"]["wine_port_targets"]))
        self.assertNotIn("wine_port_targets", rows["patches/group/A.patch"])
        page = (self.proton / "docs/patches/group/Port.md").read_text()
        self.assertIn("同等性", page)
        self.assertIn("ExampleOwner/wine-fork/blob/", page)
        self.assertNotIn("CaskPort/wine/blob/", page)
        self.assertIn("definition", page)
        self.assertIn("series.conf#L4", page)
        self.assertIn("移植", (self.proton / "docs/patches/group/README.md").read_text())
        self.generate(rev, "--check")
        self.generate(rev, "--wine-repo", str(self.wine), "--check")

    def test_same_pin_port_claim_for_later_proton_source(self):
        put(self.wine, "patches/set/definition",
            "Description: Ported from GE-Proton patches/group/Future.patch.\n")
        self.pin(self.commit(self.wine, "future source claim"))
        rev = self.commit(self.proton, "new Wine pin")
        self.generate(rev, "--wine-repo", str(self.wine))
        cached = self.evidence.read_bytes()
        put(self.proton, "patches/group/Future.patch", patch("future source"))
        later = self.commit(self.proton, "source added without changing Wine pin")
        self.generate(later)
        rows = {r["source"]: r for r in json.loads(
            (self.proton / "docs/patches/catalog.json").read_text())["patches"]}
        row = rows["patches/group/Future.patch"]
        self.assertEqual(row["wine_port_status"], "configured_candidate")
        self.assertEqual(row["wine_port_targets"][0]["provenance"]["source"], row["source"])
        self.assertEqual(row["wine_blob_matches"], [])
        self.assertEqual(self.evidence.read_bytes(), cached)
        self.generate(later, "--check")

    def test_future_pin_links_follow_tracked_gitmodules_or_remain_unverified(self):
        put(self.wine, "patches/set/definition",
            "Description: Ported from GE-Proton group/Future.patch.\n")
        self.pin(self.commit(self.wine, "first future pin"))
        put(self.proton, "patches/group/Future.patch", patch("different source"))
        rev = self.commit(self.proton, "first configured source")
        self.generate(rev, "--wine-repo", str(self.wine))
        page = self.proton / "docs/patches/group/Future.md"
        first_pin = git(self.wine, "rev-parse", "HEAD")
        self.assertIn(f"https://github.com/ExampleOwner/wine-fork/blob/{first_pin}/", page.read_text())
        self.assertNotIn("CaskPort/wine/blob/", page.read_text())
        put(self.wine, "patches/series.conf", "# new pin\nset\n")
        self.pin(self.commit(self.wine, "second future pin"))
        put(self.proton, ".gitmodules", '[submodule "wine"]\n\tpath = wine\n\turl = git@github.com:AnotherOwner/another-wine.git\n')
        rev = self.commit(self.proton, "second configured source")
        self.generate(rev, "--wine-repo", str(self.wine))
        second_pin = git(self.wine, "rev-parse", "HEAD")
        self.assertIn(f"https://github.com/AnotherOwner/another-wine/blob/{second_pin}/", page.read_text())
        self.assertNotIn(first_pin, page.read_text())
        put(self.proton, ".gitmodules", '[submodule "wine"]\n\tpath = wine\n\turl = https://example.invalid/private/wine.git\n')
        rev = self.commit(self.proton, "non-GitHub source")
        self.generate(rev)
        self.assertNotIn("github.com/CaskPort/wine/", page.read_text())
        self.assertNotIn("github.com/AnotherOwner/another-wine/", page.read_text())
        self.assertIn("リンク未確認", page.read_text())
        self.assertIn(second_pin, page.read_text())
        self.generate(rev, "--check")

    def test_port_cache_rejects_invalid_series_and_duplicate_definition(self):
        self.generate(self.p0, "--wine-repo", str(self.wine))
        full = json.loads(self.evidence.read_text())
        self.assertEqual(full["schema"], 3)
        full["series"][0]["index"] = 2
        self.evidence.write_text(json.dumps(full))
        self.generate(self.p0, "--check", reason="invalid series")
        self.generate(self.p0, "--wine-repo", str(self.wine))
        put(self.wine, "patches/set/definition", "Description: Ported from GE-Proton group/A.patch.\n")
        self.pin(self.commit(self.wine, "new provenance"))
        rev = self.commit(self.proton, "pin provenance")
        self.generate(rev, "--wine-repo", str(self.wine))
        full = json.loads(self.evidence.read_text())
        full["port_definitions"].append(full["port_definitions"][0].copy())
        full["port_definition_count"] += 1
        self.evidence.write_text(json.dumps(full))
        self.generate(rev, "--check", reason="duplicate port definition")

    def test_rejects_wrong_pin_and_legacy_or_incomplete_inventory(self):
        self.generate(self.p0, "--wine-repo", str(self.wine))
        full = json.loads(self.evidence.read_text())
        del full["schema"]
        self.evidence.write_text(json.dumps(full))
        self.generate(self.p0, "--check", reason="not a complete inventory")
        full["schema"] = 2
        self.evidence.write_text(json.dumps(full))
        self.generate(self.p0, "--check", reason="not a complete inventory")
        full["schema"] = 3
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
