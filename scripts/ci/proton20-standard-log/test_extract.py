"""Synthetic metadata/stream controls and actual pinned filter integration."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
import extract as e

REPO=Path(__file__).resolve().parents[3]

def metadata():
    repo=dict(id=e.REPO_ID,full_name=e.REPO)
    head=dict(sha=e.HEAD,ref=e.BRANCH,repo=dict(id=e.REPO_ID))
    base=dict(sha=e.BASE,ref=e.BASE_BRANCH,repo=dict(id=e.REPO_ID))
    run=dict(id=e.RUN,workflow_id=446859951,run_number=19,event="pull_request",
        run_attempt=1,status="completed",conclusion="failure",head_sha=e.HEAD,
        head_branch=e.BRANCH,repository=repo,head_repository=repo,path=".github/workflows/smoke.yml",
        pull_requests=[dict(number=20,head=head,base=base)])
    rows=[dict(name=n,number=i,status="completed",conclusion=c,
        started_at="2026-12-26T18:30:10Z",completed_at="2026-12-26T20:25:10Z")
        for n,i,c in (("Patch",6,"success"),("Configure",7,"success"),(e.MAKE,8,"failure"),
                    ("Upload filtered Make failure evidence",9,"skipped"),("Save cache",10,"success"))]
    job=dict(id=e.JOB,run_id=e.RUN,run_attempt=1,head_sha=e.MERGE,status="completed",
        conclusion="failure",name=e.JOB_NAME,steps=rows,started_at="2026-12-26T18:20:00Z",
        completed_at="2026-12-26T20:25:59Z")
    return run,job

class TestExtract(unittest.TestCase):
    def test_exact(self):
        r,j=metadata()
        a,b=e.provenance(r,j)
        self.assertLess(a,b)
    def test_provenance_negatives(self):
        for updater in (
            lambda r,j:r.update(head_sha="wrong"),
            lambda r,j:r.update(run_attempt=2),
            lambda r,j:r.update(path=".github/workflows/other.yml"),
            lambda r,j:r["pull_requests"][0]["base"].update(sha="wrong"),
            lambda r,j:r["pull_requests"][0].update(number=21),
            lambda r,j:r["repository"].update(id=99),
            lambda r,j:j.update(run_id=123),
            lambda r,j:j.update(id=123),
            lambda r,j:j["steps"][2].update(conclusion="success"),
            lambda r,j:j["steps"][3].update(conclusion="success"),
            lambda r,j:j["steps"][2].update(started_at="2026-12-27T10:00:00Z"),
        ):
            with self.subTest(updater=updater):
                r,j=metadata()
                updater(r,j)
                with self.assertRaises(ValueError):e.provenance(r,j)
    def test_full_stream_redaction_and_bounds(self):
        a,b=e.provenance(*metadata())
        f=e.filter_module(REPO/"scripts/ci/proton-smoke-build-excerpt.py")
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"job.log"
            before=b"2026-12-26T18:29:00.0000000Z fatal error: before-step\n"
            start=b"2026-12-26T18:31:00.0000000Z source.c:21: error: No such file or directory\n"
            secret=b"2026-12-26T18:32:00.0000000Z error: password highly-private\n"
            other=b"2026-12-26T18:32:01.0000000Z error: https://example.test/private ghp_AAAAAAAAAAAAAAAAAAAAAAA\n"
            huge=b"2026-12-26T18:34:00.0000000Z "+b"X"*(e.MAX_LINE*2)+b"\n"
            exit_line=b"2026-12-26T20:25:09.1234567Z ##[error]Process completed with exit code 2.\n"
            after=b"2026-12-26T20:26:00.0000000Z fatal error: after-step\n"
            data=before+start+secret+other+huge+exit_line+after
            p.write_bytes(data)
            result=e.scan(p,a,b,f.safe_line)
            self.assertEqual(result["raw_bytes"],len(data))
            self.assertEqual(result["physical_lines"],7)
            self.assertEqual(result["overlong_rows_skipped"],1)
            self.assertEqual(result["make_exit_codes_observed"],[2])
            self.assertEqual(result["static_indicators"]["no_such_file"]["count"],1)
            self.assertEqual(result["status"],"FILTERED_DIAGNOSTICS_AVAILABLE")
            serialized=json.dumps(result)
            for word in ("before-step","after-step","highly-private","ghp_","example.test"):
                self.assertNotIn(word,serialized)
            self.assertIn("redacted",serialized)
    def test_no_evidence_and_no_window(self):
        a,b=e.provenance(*metadata())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"job.log"
            p.write_bytes(b"2026-12-26T18:30:09Z pre\n2026-12-26T18:31:00Z ordinary\n2026-12-26T20:26:00Z post\n")
            self.assertEqual(e.scan(p,a,b,lambda x:None)["status"],"NO_SUBSTANTIVE_SAFE_DIAGNOSTICS")
            p.write_bytes(b"2026-12-26T18:31:00Z ordinary\n")
            with self.assertRaises(ValueError):e.scan(p,a,b,lambda x:None)
if __name__=="__main__":unittest.main()
