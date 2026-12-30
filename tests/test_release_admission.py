"""Execute the Release job's exact shell step with local fake gh only."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
TAG = "GE-Proton11-20"
REPO = "Fixture/test"
FAKE_GH = '''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
root=Path(os.environ["FIXTURE_DIR"])
args=sys.argv[1:]
with (root/"calls").open("a") as f:print(json.dumps(args),file=f)
if args[:2] == ["release","view"]:
    sys.exit(int(os.environ["VIEW_RC"]))
if args == ["api", "--hostname", "github.com", "--paginate", "repos/Fixture/test/releases?per_page=100"]:
    sys.stdout.write((root/"pages").read_text())
    sys.exit(int(os.environ["LIST_RC"]))
if args[:2] == ["release","create"]:
    sys.exit(int(os.environ["CREATE_RC"]))
raise SystemExit(98)
'''

def response(tag=TAG, ident=1, draft=False):
    return dict(id=ident, tag_name=tag, draft=draft)

def execute(pages, *, event="push", tag=TAG, ref_type="tag", list_rc=0,
            create_rc=0, view_rc=1):
    workflow=yaml.load((ROOT/".github/workflows/release.yml").read_text(),Loader=yaml.BaseLoader)
    step=next(s for s in workflow["jobs"]["release"]["steps"] if s.get("id")=="create")
    # Resolve only the original checked-in workflow's known interpolation.
    run=step["run"].replace("${{ github.ref_name }}",tag).replace(
        "${{ github.server_url }}","https://github.com").replace("${{ github.repository }}",REPO)
    assert "${{" not in run
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        (d/"gh").write_text(FAKE_GH); (d/"gh").chmod(0o700)
        (d/"pages").write_text(pages);(d/"calls").touch()
        env=dict(PATH=f"{d}:"+os.environ["PATH"],HOME=tmp,LC_ALL="C.UTF-8",
                 FIXTURE_DIR=tmp,GIT_ALLOW_PROTOCOL="file",GIT_CONFIG_NOSYSTEM="1",
                 GITHUB_REPOSITORY=REPO,GITHUB_SERVER_URL="https://github.com",
                 GITHUB_REF_NAME=tag,GITHUB_REF_TYPE=ref_type,GITHUB_EVENT_NAME=event,
                 LIST_RC=str(list_rc),CREATE_RC=str(create_rc),VIEW_RC=str(view_rc),
                 PYTHONDONTWRITEBYTECODE="1")
        r=subprocess.run(["bash","-e","-o","pipefail","-c",run],cwd=ROOT,env=env,
                         capture_output=True,text=True,timeout=15)
        calls=[json.loads(line) for line in (d/"calls").read_text().splitlines()]
        return r,calls

class Gate(unittest.TestCase):
    def expect(self, pages, rc, writes, **kw):
        got,calls=execute(pages,**kw)
        creates=[x for x in calls if x[:2]==["release","create"]]
        self.assertEqual(bool(got.returncode), bool(rc),(got.stderr,calls))
        self.assertEqual(len(creates),writes,(got.stderr,calls))
        if writes:
            tag=kw.get("tag",TAG)
            self.assertEqual(creates[0],["release","create",tag,"--latest","--title",
                               tag+" Released","--notes-from-tag","--verify-tag","--repo",
                               "https://github.com/"+REPO])
    def test_error_is_not_absence(self):
        for pages,done in [("",1),("[]",1),("[]\n[]",1),("[]\n{broken",0),
                           ('[{"id":1,"tag_name":"x"}]',0)]:
            with self.subTest(pages=pages,done=done):
                self.expect(pages,1,0,list_rc=done)
    def test_exact_existing_second_page_and_draft(self):
        for draft in (False,True):
            self.expect(json.dumps([response("old",2)])+"\n"+json.dumps([response(draft=draft)]),0,0)
    def test_valid_empty_or_unrelated_creates_once(self):
        self.expect("[]",0,1)
        self.expect(json.dumps([response("old")]),0,1)
    def test_published_event_must_not_create(self):
        self.expect("[]",1,0,event="release")
        self.expect(json.dumps([response()]),0,0,event="release")
    def test_ambiguous_or_duplicate_rejected(self):
        self.expect(json.dumps([response(ident=1),response(ident=2)]),1,0)
        self.expect(json.dumps([response("old",ident=1),response("older",ident=1)]),1,0)
        self.expect('[{"id":1,"tag_name":"old","draft":true,"draft":false}]',1,0)
    def test_create_failure_no_retry(self):
        self.expect("[]",1,1,create_rc=1)
    def test_lost_create_response_followup_existing_no_write(self):
        self.expect("[]",1,1,create_rc=1)
        # The API may have actually performed that write before the response
        # was lost. A fresh invocation must recognize the confirmed record.
        self.expect(json.dumps([response()]),0,0)
    def test_failed_partial_listing_even_with_matching_record(self):
        self.expect(json.dumps([response()]),1,0,list_rc=1)

    def test_invalid_event_or_ref(self):
        for event,ref,tag in [("workflow_dispatch","tag",TAG),("push","branch",TAG),
                               ("push","tag","other"),("release","branch",TAG)]:
            self.expect("[]",1,0,event=event,ref_type=ref,tag=tag)

if __name__=="__main__":
    unittest.main()
