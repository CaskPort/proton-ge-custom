"""Exact gitlink and pristine shadow admission in disposable repositories."""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
SOURCE=(ROOT/"scripts/pp-check.sh").read_text()

def function(name):
    match=re.search(r"^"+re.escape(name)+r"\(\) \{\n.*?^\}",SOURCE,re.M|re.S)
    if not match:
        raise AssertionError("missing function "+name)
    return match.group()+"\n"

def exporter():
    return re.search(r"^    export_shadow\(\) \{\n.*?^    \}",SOURCE,re.M|re.S).group()+"\n"

def shell(body,cwd,env):
    return subprocess.run(["bash","-c",body],cwd=cwd,env=env,text=True,
                          capture_output=True,timeout=20)

class Test(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.d=Path(self.temp.name);self.repo=self.d/"proton";self.repo.mkdir()
        self.wine=self.repo/"wine";self.wine.mkdir()
        self.env=dict(PATH=os.environ["PATH"],HOME=str(self.d),LC_ALL="C.UTF-8",
                      REPO_ROOT=str(self.repo),GIT_ALLOW_PROTOCOL="file",GIT_CONFIG_NOSYSTEM="1",
                      GIT_AUTHOR_NAME="fixture",GIT_AUTHOR_EMAIL="fixture@example.invalid",
                      GIT_COMMITTER_NAME="fixture",GIT_COMMITTER_EMAIL="fixture@example.invalid")
        self.git(self.wine,"init","-q")
        (self.wine/"file.txt").write_text("pinned")
        self.git(self.wine,"add","file.txt");self.git(self.wine,"commit","-qm","pinned")
        self.pin=self.git(self.wine,"rev-parse","HEAD")
        (self.wine/"file.txt").write_text("other")
        self.git(self.wine,"add","file.txt");self.git(self.wine,"commit","-qm","other")
        self.other=self.git(self.wine,"rev-parse","HEAD")
        self.git(self.wine,"checkout","-q","--detach",self.pin)
        self.git(self.repo,"init","-q")
        self.git(self.repo,"update-index","--add","--cacheinfo",f"160000,{self.pin},wine")
        self.git(self.repo,"commit","-qm","gitlink")
        for name in ("patches","wineopenxr","wine-staging"):
            (self.repo/name).mkdir()
        self.parent=self.d/"shadow-parent";self.parent.mkdir()
        for name in ("patches","wineopenxr","wine-staging"):
            (self.parent/name).symlink_to(self.repo/name,target_is_directory=True)
        self.shadow=self.parent/"wine"
    def git(self,cwd,*args):
        return subprocess.run(["git","-C",str(cwd),*args],env=self.env,text=True,
                              capture_output=True,check=True,timeout=15).stdout.strip()
    def guard(self):
        return shell(function("read_wine_pin")+'read_wine_pin\n',self.repo,self.env)
    def export(self):
        return shell(function("read_wine_pin")+exporter()+
                     'read_wine_pin && export_shadow "$DEST"\n',
                     self.repo,dict(self.env,DEST=str(self.shadow)))
    def reuse(self):
        return shell(function("read_wine_pin")+function("validate_reused_shadow")+
                     'read_wine_pin && validate_reused_shadow "$DEST"\n',
                     self.repo,dict(self.env,DEST=str(self.shadow)))
    def test_correct_gitlink(self):
        self.assertEqual(self.guard().returncode,0)
    def test_wrong_checkout_rejected_before_export(self):
        self.git(self.wine,"checkout","-q","--detach",self.other)
        self.assertNotEqual(self.guard().returncode,0)
        self.assertNotEqual(self.export().returncode,0)
        self.assertFalse(self.shadow.exists())
    def test_archive_stays_pinned_after_checkout_moves(self):
        # Another local writer advances the checkout only after pin admission.
        # Export must still use the admitted immutable source.
        env=dict(self.env,DEST=str(self.shadow),OTHER=self.other)
        r=shell(function("read_wine_pin")+exporter()+
                'read_wine_pin && git -C wine checkout -q --detach "$OTHER" && export_shadow "$DEST"\n',
                self.repo,env)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((self.shadow/"file.txt").read_text(),"pinned")
        self.assertEqual(self.git(self.wine,"rev-parse","HEAD"),self.other)
    def test_missing_gitlink_rejected(self):
        self.git(self.repo,"update-index","--force-remove","wine")
        self.git(self.repo,"commit","-qm","removed")
        self.assertNotEqual(self.guard().returncode,0)
    def test_pristine_exact_shadow_can_be_reused(self):
        r=self.export();self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((self.shadow/"file.txt").read_text(),"pinned")
        self.assertEqual(self.reuse().returncode,0)
    def test_unmarked_existing_tree_not_deleted_or_reused(self):
        self.shadow.mkdir();self.git(self.shadow,"init","-q")
        f=self.shadow/"keep.txt";f.write_text("sentinel")
        self.assertNotEqual(self.reuse().returncode,0)
        self.assertNotEqual(self.export().returncode,0)
        self.assertEqual(f.read_text(),"sentinel")
    def test_modified_or_untracked_shadow_rejected(self):
        self.assertEqual(self.export().returncode,0)
        f=self.shadow/"file.txt";f.write_text("dirty")
        self.assertNotEqual(self.reuse().returncode,0)
        f.write_text("pinned");(self.shadow/"untracked").write_text("other")
        self.assertNotEqual(self.reuse().returncode,0)
    def test_clean_but_wrong_shadow_commit_rejected(self):
        self.assertEqual(self.export().returncode,0)
        (self.shadow/"file.txt").write_text("changed")
        self.git(self.shadow,"add","file.txt");self.git(self.shadow,"commit","-qm","wrong base")
        self.assertNotEqual(self.reuse().returncode,0)
    def test_wrong_sibling_patch_source_rejected(self):
        self.assertEqual(self.export().returncode,0)
        (self.parent/"patches").unlink();(self.parent/"patches").mkdir()
        self.assertNotEqual(self.reuse().returncode,0)

if __name__=="__main__":
    unittest.main()
