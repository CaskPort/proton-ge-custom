#!/usr/bin/env python3
"""Offline catalog regression tests using disposable Git repositories and text patches."""
import json
import os
from pathlib import Path
import subprocess
import shutil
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

    def generate(self, rev, *args, reason=None, generator=GENERATOR):
        result = subprocess.run([sys.executable, "-B", str(generator), "--repo", str(self.proton),
                                 "--baseline", rev, *args], text=True, capture_output=True)
        if reason:
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertIn(reason, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_generator_child_leaves_no_bytecode(self):
        with TemporaryDirectory() as d:
            d = Path(d)
            for name in ("generate_catalog.py", "port_evidence.py"):
                shutil.copyfile(GENERATOR.with_name(name), d / name)
            self.generate(self.p0, "--wine-repo", str(self.wine), generator=d / "generate_catalog.py")
            self.assertEqual(list(d.rglob("__pycache__")), [])

    def test_current_source_scope_rejects_stale_catalog(self):
        self.generate(self.p0, "--wine-repo", str(self.wine))
        put(self.proton, "README.md", "unrelated documentation\n")
        docs_only = self.commit(self.proton, "docs only")
        self.generate(self.p0, "--check", "--check-current-source", docs_only)
        for path, data in (
            ("patches/group/A.patch", patch("changed")),
            ("patches/new/B.patch", patch("added")),
            ("scripts/pp-check.sh", "# changed reference line\n"),
            ("Makefile.in", "# changed make route\n"),
            (".github/workflows/_job_build.yml", "# changed build step\n"),
            (".gitmodules", "# changed source configuration\n"),
        ):
            with self.subTest(path=path):
                git(self.proton, "checkout", "-q", "--detach", docs_only)
                put(self.proton, path, data)
                changed = self.commit(self.proton, "source scope change")
                # Historical catalog remains internally reproducible, but
                # must not certify this different current source tree.
                self.generate(self.p0, "--check")
                self.generate(self.p0, "--check", "--check-current-source", changed,
                              reason="catalog source scope differs")
        git(self.proton, "checkout", "-q", "--detach", docs_only)
        put(self.wine, "patches/series.conf", "set\n# changed pin\n")
        self.pin(self.commit(self.wine, "pin changed"))
        changed_pin = self.commit(self.proton, "gitlink changed")
        self.generate(self.p0, "--check", "--check-current-source", changed_pin,
                      reason="catalog source scope differs")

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
        full["schema"] = 3
        full["patch_inventory"].pop(next(iter(full["patch_inventory"])))
        self.evidence.write_text(json.dumps(full))
        self.generate(self.p0, "--check", reason="patch count does not match")
        self.generate(self.p0, "--wine-repo", str(self.wine))
        put(self.wine, "patches/series.conf", "set\n# another commit\n")
        self.pin(self.commit(self.wine, "different Wine pin"))
        p2 = self.commit(self.proton, "Proton changes the Wine pin")
        self.generate(p2, "--check", reason="does not match the pinned Wine submodule commit")

    def test_port_claims_separate_from_direct_route_and_equivalence(self):
        put(self.wine, "patches/series.conf", "set\nport-file\nport-dir\n")
        put(self.wine, "patches/port-file/definition", "Description: Ported from GE-Proton group/C.patch. Explicit claim.\n")
        put(self.wine, "patches/port-file/0001-rebased.patch", patch("C").replace("Fixture C", "Port C"))
        put(self.wine, "patches/port-dir/definition", "Description: Ported from GE-Proton patches/other/. Directory claim.\n")
        put(self.wine, "patches/port-dir/D.patch", patch("different"))
        put(self.wine, "patches/port-dir/wrong.patch", patch("other"))
        put(self.wine, "patches/disabled/definition", "Description: Ported from GE-Proton group/C.patch. Disabled.\n")
        put(self.wine, "patches/disabled/0001-disabled.patch", patch("C").replace("Fixture C", "Disabled C"))
        put(self.wine, "patches/false/definition", "Description: Unrelated text Ported from GE-Proton group/C.patch.\n")
        put(self.wine, "patches/false/0001.patch", patch("false"))
        self.pin(self.commit(self.wine, "explicit and directory port claims"))
        put(self.proton, "patches/group/C.patch", patch("C"))
        put(self.proton, "patches/other/D.patch", patch("D"))
        put(self.proton, "patches/other/E.patch", patch("E"))
        p1 = self.commit(self.proton, "old source files")
        self.generate(p1, "--wine-repo", str(self.wine))
        docs = self.proton / "docs/patches"
        rows = {x["source"]: x for x in json.loads((docs / "catalog.json").read_text())["patches"]}
        c = rows["patches/group/C.patch"]
        self.assertEqual(c["configuration"], "標準経路での指定を確認できず")
        routes = c["wine_port_routes"]
        self.assertEqual(len(routes), 2)
        enabled = next(x for x in routes if x["series_line"] is not None)
        disabled = next(x for x in routes if x["series_line"] is None)
        self.assertEqual(enabled["provenance_scope"], "file")
        self.assertEqual(enabled["comparison"]["status"], "identical_signed_edits")
        self.assertEqual(enabled["equivalence"], "unverified")
        self.assertEqual(disabled["equivalence"], "unverified")
        d = rows["patches/other/D.patch"]["wine_port_routes"][0]
        self.assertEqual(d["provenance_scope"], "directory")
        self.assertEqual(d["target_match"], "same_basename_candidate")
        self.assertEqual(d["comparison"]["status"], "different_signed_edits")
        e = rows["patches/other/E.patch"]["wine_port_routes"][0]
        self.assertEqual(e["target_match"], "directory_only")
        self.assertEqual(e["targets"], [])
        self.assertEqual(e["comparison"]["status"], "not_comparable")
        self.generate(p1, "--check")
        self.generate(p1, "--wine-repo", str(self.wine), "--check")
        broken = json.loads(self.evidence.read_text())
        del broken["port_definitions"]
        self.evidence.write_text(json.dumps(broken))
        self.generate(p1, "--check", reason="port definitions")

class PortParserTest(unittest.TestCase):
    def test_blank_context_counts_and_truncation(self):
        import port_evidence as p
        normal=b"--- a/f\n+++ b/f\n@@ -1,2 +1,2 @@\n-old\n+new\n \n"
        rebased=normal.replace(b" \n", b"\n")
        self.assertEqual(p.signatures([normal]),p.signatures([rebased]))
        self.assertIsNone(p.signatures([normal[:-2]]))
        self.assertIsNone(p.signatures([normal+b"+extra\n"]))
        self.assertEqual(p.signatures([normal]),p.signatures([normal+b"--\n2.53.0\n"]))
        self.assertIsNone(p.signatures([normal+b"--\n+extra\n"]))
        self.assertNotEqual(p.signatures([normal])["signed_sha256"],p.signatures([normal.replace(b"a/f",b"a/g")])["signed_sha256"])
        self.assertIsNone(p.signatures([b"GIT binary patch\n"]))

    def test_strict_claim_path(self):
        import port_evidence as p
        self.assertIsNone(p.source_claim("Description: Ported from GE-Proton patches/../a.patch. invalid"))
        self.assertIsNone(p.source_claim("Description: Mention Ported from GE-Proton a.patch. unrelated"))
        self.assertIsNone(p.source_claim("Description: Ported from GE-Proton a.patch.suffix fragment"))
        self.assertIsNotNone(p.source_claim("Description: Ported from GE-Proton group/a.patch. Exact"))

if __name__ == "__main__":
    unittest.main()
