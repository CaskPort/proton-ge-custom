#!/usr/bin/env python3
import copy
import importlib.util
from pathlib import Path
import tempfile
import unittest

path = Path(__file__).resolve().parents[1] / "ci/proton20-smoke-transport.py"
spec = importlib.util.spec_from_file_location("diag", path)
diag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(diag)


def rows():
    result = []
    for name, _, file_mode in diag.LANES:
        result.append({"name": name, "rc": 0, "cleanup_ok": True,
                       "hives_after_cleanup": {"system.reg": "regular", "user.reg": "regular"},
                       "stdout_at_return": {"token_found": name == "suffix-stdout",
                                            "token_exact_line": name == "suffix-stdout"},
                       "file_before_cleanup": "exact" if name == "suffix-file" else "absent"})
    return result


def direct():
    return {"ran": True, "rc": 0, "cleanup_ok": True, "file_before_cleanup": "exact", "hives_after_cleanup": {"system.reg": "regular", "user.reg": "regular"}}


class Tests(unittest.TestCase):
    def test_suffix(self):
        r = diag.classify(rows(), direct())
        self.assertEqual(r["diagnostic_verdict"], "SUFFIX_STDOUT_DISCRIMINATED_BARE_FILE_UNPROVEN")
        self.assertFalse(r["original_standard_pass_claimed"])
        self.assertFalse(r["product_fix_claimed"])
    def test_bare_file_success_is_distinct(self):
        r = rows()
        r[2]["file_before_cleanup"] = "exact"
        self.assertEqual(diag.classify(r, direct())["diagnostic_verdict"], "SUFFIX_STDOUT_DISCRIMINATED_BARE_FILE_EXACT")
    def test_suffix_file_stdout_unresolved(self):
        r = rows()
        r[1]["stdout_at_return"] = {"token_found": False, "token_exact_line": False}
        self.assertEqual(diag.classify(r, direct())["diagnostic_verdict"], "SUFFIX_FILE_EXECUTION_PROVEN_STDOUT_UNRESOLVED")
    def test_original_not_reproduced(self):
        r = rows()
        r[0]["stdout_at_return"]["token_found"] = True
        self.assertEqual(diag.classify(r, direct())["diagnostic_verdict"], "ORIGINAL_RED_NOT_REPRODUCED")
    def test_control_failure(self):
        for key, value in [("cleanup_ok", False), ("rc", 124), ("hives_after_cleanup", {"system.reg": "absent"})]:
            r = rows()
            r[1][key] = value
            self.assertEqual(diag.classify(r, direct())["diagnostic_verdict"], "INCOMPLETE_OR_CONTROL_FAILURE")
        self.assertEqual(diag.classify(rows(), {"ran": False})["diagnostic_verdict"], "INCOMPLETE_OR_CONTROL_FAILURE")
        with self.assertRaises(ValueError):
            diag.classify(rows()[:-1], direct())
    def test_strict_marker_identity(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            f = root / "file.txt"
            self.assertEqual(diag.marker(f, root, b"T"), "absent")
            f.write_bytes(b"T\r\n")
            self.assertEqual(diag.marker(f, root, b"T"), "exact")
            f.write_bytes(b"T \n")
            self.assertEqual(diag.marker(f, root, b"T"), "wrong")
            target = root / "target"
            target.write_bytes(b"T\n")
            f.unlink(); f.symlink_to(target)
            self.assertEqual(diag.marker(f, root, b"T"), "other")
    def test_exact_log_token(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "stdout.raw"
            f.write_bytes(("prefix " + diag.SENTINEL + "\n").encode())
            r = diag.log_receipt(f)
            self.assertTrue(r["token_found"])
            self.assertFalse(r["token_exact_line"])
            f.write_bytes((diag.SENTINEL + "\r\n").encode())
            self.assertTrue(diag.log_receipt(f)["token_exact_line"])

if __name__ == "__main__":
    unittest.main()
