#!/usr/bin/env python3
"""Offline low-cost gate and bound tests; no Docker/sudo or product build."""
import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
GATE = ROOT / "scripts/ci/proton-smoke"

def load(name):
    spec = importlib.util.spec_from_file_location("helper", GATE / name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def receipt():
    lines = ["CONTAINER_APPARMOR docker-default enforce"]
    for bits in ("64", "32"):
        lines.extend((f"SOCKET_COMPILE bits={bits} exit=0", f"UNIX_SOCKET_CONTEXT bits={bits} libc=2.41 seccomp=2"))
        for flag in ("plain", "cloexec"):
            for phase in ("listener","bind","listen","client","connect","accept","write","read"):
                lines.append(f"UNIX_SOCKET bits={bits} route=libc flags={flag} phase={phase} errno=0 result=pass")
        lines.append(f"SOCKET_RUN bits={bits} exit=0")
    return lines + ["CONTAINER_EXIT 0"]

class SmokeGate(unittest.TestCase):
    def test_budget(self):
        b = load("budget.py").budget
        for elapsed, expected in ((0,19200),(1200,19200),(1201,19199),(20399,1)):
            with self.subTest(elapsed=elapsed):
                self.assertEqual(b(100, 100 + elapsed), expected)
        for elapsed in (-1,20400,99999):
            with self.subTest(elapsed=elapsed):
                with self.assertRaises(ValueError):
                    b(100, 100 + elapsed)
    def test_socket_receipt(self):
        classify = load("socket-result.py").classify
        positive = receipt()
        self.assertTrue(classify(positive, False))
        self.assertFalse(classify(positive, True))
        for bad in (positive[:-1], positive + [positive[1]], positive[:1]+positive[2:],
                    [line.replace("seccomp=2","seccomp=0") for line in positive],
                    [line.replace("docker-default enforce","unconfined") for line in positive],
                    [line.replace("bits=32","bits=64") for line in positive],
                    [line.replace("errno=0 result=pass","errno=38 result=fail") for line in positive],
                    positive[:-1]+["CONTAINER_EXIT 1"]):
            self.assertFalse(classify(bad, False))
    def test_engine_refuses_non_hosted_or_unapproved_context(self):
        with tempfile.TemporaryDirectory() as d:
            for changes in ({"RUNNER_ENVIRONMENT":"self-hosted"}, {"GITHUB_REPOSITORY":"other/project"}, {"GITHUB_EVENT_NAME":"push"}):
                env = dict(os.environ, RUNNER_ENVIRONMENT="github-hosted", GITHUB_REPOSITORY="CaskPort/proton-ge-custom", GITHUB_EVENT_NAME="pull_request")
                env.update(changes)
                path=Path(d)/"receipt"
                result = subprocess.run(["bash", str(GATE/"engine.sh"), str(path)], env=env, capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(path.exists())
    def test_shell_syntax(self):
        for path in GATE.glob("*.sh"):
            subprocess.run(["bash","-n",str(path)],check=True)

if __name__ == "__main__":
    unittest.main()
