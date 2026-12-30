#!/usr/bin/env python3
import unittest
from unittest.mock import patch
import subprocess
from port_evidence import patch_events
from verify_declared_hunks import checked, counts_and_signature, git_stat

BASE=b"diff --git a/a.txt b/a.txt\nindex 1234567..7654321 100644\n--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-old\n+new\n"
NEW=b"diff --git a/new.txt b/new.txt\nnew file mode 100644\nindex 0000000..7654321\n--- /dev/null\n+++ b/new.txt\n@@ -0,0 +1 @@\n+new\n"
class DeclaredHunks(unittest.TestCase):
    def test_declared_context_only(self):
        overflow=BASE+b" extra context\n"
        self.assertIsNone(patch_events(overflow))  # existing strict red stays red
        old,new=checked(BASE),checked(overflow)
        self.assertEqual(old["signed"],new["signed"])
        self.assertEqual(new["counts"],{"a.txt":[1,1]})
        self.assertEqual(new["excess_context_lines"],[8])
        self.assertEqual(checked(overflow+b"--\n2.56.1\n")["signed"],old["signed"])
    def test_new_regular_file(self):
        self.assertEqual(checked(NEW)["counts"],{"new.txt":[1,0]})
        with self.assertRaises(ValueError): checked(NEW.replace(b"new file mode 100644",b"new file mode 120000"))
        with self.assertRaises(ValueError): checked(NEW.replace(b"new file mode 100644\n",b""))
    def test_reject_bad_structure(self):
        cases=[BASE+b"+extra\n",BASE+b"-extra\n",BASE+b"\n",BASE+b"unknown\n",
               BASE.replace(b"@@ -1 +1 @@",b"@@ -2,2 +1 @@"),
               BASE.replace(b"a/a.txt b/a.txt",b"a/a.txt b/b.txt"),
               BASE.replace(b"a/a.txt",b"a/../a.txt"),
               BASE.replace(b"index 1234567..7654321 100644",b"old mode 100644"),
               BASE.replace(b"index 1234567..7654321 100644",b"GIT binary patch"),
               BASE.replace(b"--- a/a.txt",b"--- a/another.txt"),
               BASE+BASE,BASE+b"--\nnot a version\n"]
        for raw in cases:
            with self.subTest(raw=raw[-45:]):
                with self.assertRaises(ValueError): counts_and_signature(raw)
    def test_numstat_must_match(self):
        with patch("verify_declared_hunks.git_stat",return_value={"a.txt":[2,1]}):
            with self.assertRaises(ValueError): checked(BASE)
    def test_reject_ambiguous_git_stats(self):
        for raw in (b"-\t-\ta.txt\0", b"1\t1\ta.txt", b"1\t1\ta.txt\0"*2,b"1\t1\t\0a\0b\0", b"1\t1\t../x\0"):
            with self.subTest(raw=raw):
                with patch("verify_declared_hunks.subprocess.run",return_value=subprocess.CompletedProcess([],0,raw,b"")):
                    with self.assertRaises(ValueError):git_stat(BASE)

if __name__=="__main__":unittest.main()
