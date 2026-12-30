"""Offline. Run with python3 tests/test_upstream_sync.py (requires PyYAML and git)."""
import json
import os
import re
import shutil
import subprocess as sp
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
workflow = yaml.load((ROOT / ".github/workflows/upstream-sync.yml").read_text(), Loader=yaml.BaseLoader)
job = workflow["jobs"]["sync"]
repo = "Fixture/test"
source = job["env"]["UPSTREAM_REPO"]
real_git = shutil.which("git")
cases = []

# Inject failures at Git process boundaries. All successful pushes use the real
# Git protocol and a bare remote. The competing writer is not counted as our push.
GIT = r"""#!/bin/bash
set -eu
echo "$*" >> "$D/git.calls"
case " $* " in
  *" push "*)
    echo push >> "$D/writes"
    case "$FAULT" in
      reject) exit 1 ;;
      race-base) "$REAL" -C "$D/origin" update-ref "$TARGET" "$B" ;;
      race-same) "$REAL" -C "$D/origin" fetch -q "$PWD" "HEAD:$TARGET" ;;
      noop)
        "$REAL" -C "$D/origin" fetch -q "$PWD" "HEAD:$TARGET"
        printf '=\t%s:%s\t[up to date]\n' "$("$REAL" rev-parse HEAD)" "$TARGET"
        exit 0 ;;
      postpush-master) "$REAL" "$@"; "$REAL" -C "$D/origin" update-ref refs/heads/master "$U2"; exit 0 ;;
      postpush-ref|postpush-master-read-error) "$REAL" "$@"; touch "$D/after-push"; exit 0 ;;
      lost-push) "$REAL" "$@"; exit 1 ;;
    esac ;;
  *" ls-remote "*)
    if [[ "$FAULT" == ls ]]; then exit 128; fi
    if [[ -e "$D/after-push" && "$*" == *" refs/heads/master" ]]; then
      if [[ "$FAULT" == postpush-master-read-error ]]; then exit 128; fi
      if [[ "$FAULT" == postpush-ref ]]; then
        "$REAL" "$@"
        "$REAL" -C "$D/origin" update-ref "$TARGET" "$B"
        exit 0
      fi
    fi ;;

  *" merge --abort "*)
    "$REAL" "$@"
    "$REAL" update-ref refs/remotes/upstream/master "$U2"
    if [[ "$FAULT" == base ]]; then "$REAL" checkout -q --detach "$U2"; fi
    touch "$D/aborted"
    exit 0 ;;
  *" merge --no-commit "*)
    if [[ "$FAULT" == probe ]]; then exit 1; fi
    if [[ "$FAULT" == replay && -e "$D/aborted" ]]; then exit 1; fi ;;
  *" diff --name-only "*)
    if [[ "$FAULT" == paths && -e "$D/aborted" ]]; then printf 'other.md\0'; exit 0; fi ;;
  *" commit -m "*)
    "$REAL" "$@"
    if [[ "$FAULT" == parents ]]; then "$REAL" commit -q --allow-empty -m extra; fi
    exit 0 ;;
  *" log "*) if [[ "$FAULT" == log ]]; then exit 1; fi ;;
esac
exec "$REAL" "$@"
"""

# The receiver has already read the writer's zero-old-ID command here.
# A separate Git process uses the bare repo's regular object store, outside
# the incoming push's quarantine, then lets receive-pack try its transaction.
PRE_RECEIVE = r"""#!/bin/bash
set -eu
read -r old new ref
test "$old" = 0000000000000000000000000000000000000000
test "$ref" = "$TARGET"
other() {
    env -i PATH="$PATH" HOME="$D" GIT_ALLOW_PROTOCOL=file GIT_CONFIG_NOSYSTEM=1 \
        "$REAL" -C "$D/origin" "$@"
}
winner="$B"
if [[ "$FAULT" == late-same ]]; then
    other fetch -q --no-tags "$WRITER" HEAD
    winner="$new"
fi
other update-ref "$ref" "$winner" "$old"
echo "$old $new $ref $winner" > "$D/late"
"""


GH = r"""#!/bin/bash
set -eu
echo "$*" >> "$D/gh.calls"
if [[ "$1" == api ]]; then
  test "$2" = --paginate
  endpoint=$(echo "$3" | cut -d/ -f4 | cut -d"?" -f1)
  if [[ "$FAULT" == "bad-$endpoint" ]]; then echo '[] {invalid'; exit 0; fi
  if [[ "$FAULT" == "fail-$endpoint" ]]; then echo '[]'; exit 1; fi
  if [[ "$FAULT" == "empty-$endpoint" ]]; then exit 0; fi
  cat "$D/$endpoint"
  exit 0
fi
echo "$1" >> "$D/writes"
test "$2" = create
kind="$1"
shift 2
while [[ $# -gt 0 ]]; do
  case "$1" in
    --body-file) cp "$2" "$D/body" ;;
    --title) echo "$2" > "$D/title" ;;
    --repo) test "$2" = "$GITHUB_REPOSITORY" ;;
    --label) echo "$2" >> "$D/applied" ;;
    --base) test "$2" = master ;;
    --head) test "refs/heads/$2" = "$TARGET" ;;
    *) exit 2 ;;
  esac
  shift 2
done
if [[ "$FAULT" == write ]]; then exit 1; fi
touch "$D/created"
if [[ "$FAULT" == lost ]]; then exit 1; fi
if [[ "$FAULT" == blank ]]; then exit 0; fi
if [[ "$kind" == issue ]]; then route=issues; else route=pull; fi
echo "https://github.com/$GITHUB_REPOSITORY/$route/42"
"""


class Fixture:
    def __init__(self, d, paths=(), delete=False, count=1):
        self.d = d
        self.work = d / "seed"
        self.origin = d / "origin"
        self.env = dict(PATH=os.environ["PATH"], HOME=str(d), LC_ALL="C.UTF-8",
                        GIT_CONFIG_NOSYSTEM="1", GIT_ALLOW_PROTOCOL="file",
                        GIT_AUTHOR_NAME="test", GIT_AUTHOR_EMAIL="test@example.invalid",
                        GIT_COMMITTER_NAME="test", GIT_COMMITTER_EMAIL="test@example.invalid",
                        GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0=f"url.{d}/up.insteadOf",
                        GIT_CONFIG_VALUE_0=f"https://github.com/{source}.git")
        self.work.mkdir()
        self.git("init", "-qb", "master")
        for p in paths:
            file = self.work / p
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("old\n")
        self.commit("common")
        self.git("branch", "up")
        for p in paths:
            (self.work / p).write_text("ours\n")
        self.b = self.commit("base")
        self.git("checkout", "-q", "up")
        for p in paths:
            if delete:
                (self.work / p).unlink()
            else:
                (self.work / p).write_text("theirs\n")
        (self.work / "clean").write_text("preserve\n")
        for i in range(count):
            self.u = self.commit(f"U1-{i}")
        self.u2 = self.commit("U2")
        self.git("checkout", "-q", "master")
        self.git("clone", "-q", "--bare", ".", self.origin)
        self.git("clone", "-q", "--bare", ".", d / "up")
        self.git("-C", d / "up", "update-ref", "refs/heads/master", self.u)
        self.short = self.u[:7]
        self.branch = "sync/upstream-" + self.short
        self.target = "refs/heads/" + self.branch
        for name, script in (("git", GIT), ("gh", GH)):
            (d / name).write_text(script)
            (d / name).chmod(0o755)
        for endpoint in ("pulls", "issues", "labels"):
            self.page(endpoint, [])

    def git(self, *args):
        return sp.check_output([real_git, *args], cwd=self.work, env=self.env, text=True).strip()

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD")

    def page(self, endpoint, rows):
        (self.d / endpoint).write_text("[]\n" + json.dumps(rows))
        if endpoint == "pulls":
            self.page("issues", [dict(p, pull_request={"html_url": p["html_url"]})
                                 for p in rows if p["state"] == "open"])

    def head(self):
        return self.git("-C", self.origin, "rev-parse", self.target)

    def record(self, issue=False):
        route = "issues" if issue else "pull"
        row = dict(state="open", body=(self.d / "body").read_text(),
                   title=(self.d / "title").read_text().strip(),
                   html_url=f"https://github.com/{repo}/{route}/42")
        if not issue:
            row.update(head=dict(ref=self.branch, repo=dict(full_name=repo), sha=self.head()),
                       base=dict(ref="master", repo=dict(full_name=repo), sha=self.b))
        return row

    def run(self, name, writes="000", fail=False, fault=""):
        d = self.d
        self.work = d / f"checkout-{len(cases)}"
        self.git_clone()
        before = self.git("-C", self.origin, "rev-parse", "master")
        self.git("checkout", "-q", "--detach", self.b)
        for f in ("env", "summary", "git.calls", "gh.calls", "writes", "applied"):
            (d / f).write_text("")
        for f in ("aborted", "created", "after-push"):
            (d / f).unlink(missing_ok=True)
        if fault.startswith("late-"):
            hook = self.origin / "hooks/pre-receive"
            hook.write_text(PRE_RECEIVE)
            hook.chmod(0o755)
        env = dict(self.env, **job["env"], D=str(d), REAL=real_git, B=self.b, U2=self.u2,
                   GITHUB_REPOSITORY=repo, GITHUB_SHA=self.b, GITHUB_ENV=str(d / "env"),
                   GITHUB_STEP_SUMMARY=str(d / "summary"), TARGET=self.target,
                   WRITER=str(self.work), FAULT=fault, GITHUB_TOKEN="fake")
        env.update(PATH=f"{d}:{env['PATH']}", UPSTREAM_REF="master")
        for step in job["steps"][1:]:
            if "if" in step:
                assert step["if"] in ("env.BEHIND == '0'", "env.BEHIND != '0'")
                if (env["BEHIND"] == "0") != ("==" in step["if"]):
                    continue
            result = sp.run(["bash", "-eo", "pipefail", "-c", step["run"]], env=env,
                            cwd=self.work, capture_output=True, text=True)
            if result.returncode:
                break
            env.update(line.split("=", 1) for line in (d / "env").read_text().splitlines())
        summary = (d / "summary").read_text()
        events = (d / "writes").read_text().splitlines()
        expected = [k for k, n in zip(("push", "pr", "issue"), writes) for _ in range(int(n))]
        assert events == expected and bool(result.returncode) == fail, (
            name, events, result.stderr, summary, (d / "git.calls").read_text())
        # The synthetic external writer is permitted to advance master; the sync
        # process itself must neither change nor roll back that ref.
        assert self.git("-C", self.origin, "rev-parse", "master") == (
            self.u2 if fault == "postpush-master" else before)
        if fail:
            assert "Stopped" in summary and "No automatic retry" in summary, summary
        if "push" in events:
            assert self.u in summary and self.b in summary and self.branch in summary
        if "pr" in events:
            head = self.head()
            parents = self.git("-C", self.origin, "rev-list", "--parents", "-n", "1", head)
            assert parents == f"{head} {self.b} {self.u}" and head in summary
            assert self.git("-C", self.origin, "show", head + ":clean") == "preserve"
        if "issue" in events or "pr" in events:
            body = (d / "body").read_text()
            assert f"- upstream: {source}@master (`{self.u}`)" in body
            assert f"- base: `{self.b}` (behind {env['BEHIND']})" in body
            assert "U2" not in body and "U1-" in body
        if fault.startswith("late-"):
            winner = self.b if fault == "late-base" else self.git("rev-parse", "HEAD")
            command = (d / "late").read_text().split()
            assert command == ["0" * 40, self.git("rev-parse", "HEAD"), self.target, winner]
            assert self.head() == winner and "already exists" in result.stderr, result.stderr
            print("receive-pack rejected contested create:", *command)
        cases.append(name)
        print(f"PASS {name:<39} exit={result.returncode} push/pr/issue={'/'.join(writes)}")
        return summary

    def git_clone(self):
        sp.check_call([real_git, "clone", "-q", self.origin, self.work], env=self.env)
        (self.work / "scripts").mkdir()
        shutil.copy(ROOT / "scripts/upstream-sync.py", self.work / "scripts")


def exercise():
    with tempfile.TemporaryDirectory() as tmp:
        f = Fixture(Path(tmp), count=23)
        f.run("T03 clean pinned U1", "110")
        assert f.git("rev-parse", "upstream/master") == f.u2
        assert (f.d / "body").read_text().count("U1-") == 20
        assert f.git("rev-parse", "HEAD^2") == f.u
        f.git("checkout", "-q", "--detach", f.b)
        f.git("merge", "--no-ff", "upstream/master", "-m", "old")
        assert f.git("rev-parse", "HEAD^2") == f.u2
        print("PASS T01 old mutable ref -> U2, candidate -> U1", f.b, f.u, f.u2)
        pr = f.record()
        f.page("pulls", [pr])
        assert pr["html_url"] in f.run("T11 second-page PR on rerun")
        for field, value in [
            ("base.ref", "other"), ("base.sha", f.u2), ("head.repo.full_name", "fork/test"),
            ("head.ref", "other"), ("head.sha", f.u2), ("title", pr["title"] + " extra"),
            ("body", f"old note `{f.u}`"), ("body", pr["body"].replace(f.u, f.u2)),
            ("body", pr["body"].replace(f.b, f.u2)), ("state", "closed"),
        ]:
            bad = f.record()
            node = bad
            *keys, key = field.split(".")
            for k in keys:
                node = node[k]
            node[key] = value
            f.page("pulls", [bad])
            f.run(("T14 " if field == "state" else "T13 ") + field + " mismatch", fail=True)
        bad = f.record()
        bad["title"] = "Not a sync PR"
        bad["head"]["ref"] = "other"
        f.page("pulls", [bad])
        assert "mismatched" in f.run("T13 body only", fail=True)
        f.page("pulls", [pr, dict(pr, html_url=pr["html_url"] + "1")])
        f.run("T14 multiple PRs", fail=True)
        reversed_head = f.git("commit-tree", "HEAD^{tree}", "-p", f.u, "-p", f.b, "-m", "reversed")
        f.git("-C", f.origin, "fetch", "-q", f.work, f"+{reversed_head}:{f.target}")
        f.page("pulls", [f.record()])
        assert "parents" in f.run("T13 reversed actual parents", fail=True)
        f.git("-C", f.origin, "update-ref", f.target, f.b)
        f.page("pulls", [f.record()])
        assert "parents" in f.run("T13 wrong actual parents", fail=True)

    with tempfile.TemporaryDirectory() as tmp:
        paths = ["VERSION", "dir/あ\n*.md", "dir/あ\nx.md", ":(glob)x.md", "-test.md",
                 "space and\ttab.vdf.template", "user_settings.sample.py"]
        f = Fixture(Path(tmp), paths)
        f.page("labels", [{"name": "upstream-sync"}, {"name": "conflict"}])
        f.run("T04 T09 T17 literal trivial paths", "110")
        for path in paths:
            assert f.git("show", "HEAD:" + path) == "theirs"
            assert json.dumps(path) in (f.d / "body").read_text()
        assert (f.d / "applied").read_text().splitlines() == ["upstream-sync"]
        pr = f.record()
        f.page("pulls", [pr])
        assert pr["html_url"] in f.run("T11 trivial PR rerun")
        pr["body"] = pr["body"].split("\n\n")[2]
        f.page("pulls", [pr])
        assert pr["html_url"] in f.run("T11 legacy trivial PR")

    with tempfile.TemporaryDirectory() as tmp:
        f = Fixture(Path(tmp), ["source.c"])
        f.run("T05 nontrivial, no labels", "001")
        assert not (f.d / "applied").read_text()
        assert f.git("rev-parse", "HEAD") == f.b
        # Run the generated instructions after BOTH branches have advanced.
        f.git("-C", f.d / "up", "update-ref", "refs/heads/master", f.u2)
        f.git("checkout", "-q", "-B", "master", f.u2)
        first, second = re.findall(r"```bash\n(.*?)```", (f.d / "body").read_text(), re.S)
        for script in (first, "git checkout --theirs -- source.c && git add -- source.c", second):
            sp.run(["bash", "-c", script], cwd=f.work, env=f.env, check=True, capture_output=True)
        assert f.git("show", "-s", "--format=%P") == f"{f.b} {f.u}"
        print("PASS T05 manual resolution", f.b, f.u)
        manual = f.work
        f.git("-C", f.d / "up", "update-ref", "refs/heads/master", f.u)
        issue = f.record(issue=True)
        f.page("issues", [issue])
        assert issue["html_url"] in f.run("T10 second-page issue")
        for value in (None, issue["body"].replace(f.b, f.u2), issue["body"].replace(f.u, f.short)):
            f.page("issues", [dict(issue, body=value)])
            f.run("T18 incomplete sync issue", fail=True)
        f.page("issues", [dict(issue, title=f"other issue {f.short}", body=f"only {f.short}")])
        f.page("labels", [{"name": "conflict"}])
        f.run("T12 T17 short only, one label", "001")
        assert (f.d / "applied").read_text().splitlines() == ["conflict"]
        f.git("-C", f.origin, "fetch", "-q", manual, f"{f.target}:{f.target}")
        pr = f.record()
        pr["title"] = f"[upstream-sync] merge upstream/{f.short}"
        f.page("pulls", [pr])
        assert pr["html_url"] in f.run("T16 PR for nontrivial target")
        assert " merge --no-commit" not in (f.d / "git.calls").read_text()

    with tempfile.TemporaryDirectory() as tmp:
        f = Fixture(Path(tmp), ["README.md", "path\nnot-trivial.c"])
        f.page("labels", [{"name": name} for name in ("conflict", "upstream-sync")])
        f.run("T06 mixed conflict", "001")
        assert (f.d / "applied").read_text().splitlines() == ["upstream-sync", "conflict"]
        assert "path\\nnot-trivial.c" in (f.d / "body").read_text()
        for fault in ("log", "write", "lost", "blank"):
            f.run("T06 issue " + fault, "000" if fault == "log" else "001", True, fault)
        f.page("issues", [f.record(issue=True)])
        f.run("T10 lost issue response rerun")

    with tempfile.TemporaryDirectory() as tmp:
        f = Fixture(Path(tmp), ["VERSION"], delete=True)
        f.run("T07 missing stage 3", fail=True)

    for paths in ([], ["README.md"]):
        with tempfile.TemporaryDirectory() as tmp:
            f = Fixture(Path(tmp), paths)
            for code, fault in [("T07", "parents"), ("T08", "probe"), ("T08", "replay"),
                                ("T08", "base"), ("T20", "log")]:
                f.run(f"{code} {fault} {paths}", fail=True, fault=fault)
            if paths:
                f.run("T08 changed paths", fail=True, fault="paths")

    with tempfile.TemporaryDirectory() as tmp:
        f = Fixture(Path(tmp))
        for endpoint in ("issues", "pulls", "labels"):
            for kind in ("bad", "empty", "fail"):
                f.run(f"T18 {kind} {endpoint}", fail=True, fault=f"{kind}-{endpoint}")
        url = f"https://github.com/{repo}/pull/45"
        item = dict(state="open", html_url=url, title="unrelated", body=None)
        side = dict(repo=dict(full_name=repo), ref="other", sha=f.b)
        pr = dict(item, base=side, head=side)
        f.page("pulls", [pr])
        f.page("issues", [])
        f.run("T18 PR missing from issues", fail=True)
        f.page("issues", [dict(item, title="changed", pull_request={"html_url": url})])
        f.run("T18 conflicting PR metadata", fail=True)
        f.page("pulls", [])
        f.page("issues", [dict(item, pull_request={"html_url": url})])
        f.run("T18 PR missing from pulls", fail=True)
        for field in ("title", "ref", "repo", "sha", "state"):
            bad = dict(pr, head=side.copy())
            del (bad if field in ("title", "state") else bad["head"])[field]
            (f.d / "pulls").write_text(json.dumps([bad]))
            f.run(f"T18 missing {field}", fail=True)
        f.page("pulls", [])
        for endpoint, data in [("issues", '[{"title":"partial","body":null}]'),
                               ("pulls", '[{"state":"open","state":"closed"}]'),
                               ("labels", '[{"name":"conflict"},{"name":"conflict"}]')]:
            (f.d / endpoint).write_text(data)
            f.run(f"T18 ambiguous {endpoint}", fail=True)
            f.page(endpoint, [])
        f.page("pulls", [pr])
        f.run("T19 ls-remote 128", fail=True, fault="ls")
        f.run("T21 rejected push", "100", True, "reject")
        f.page("pulls", [])
        f.git("-C", f.origin, "update-ref", "refs/heads/master", f.u2)
        assert "master moved" in f.run("T08 stale remote master", fail=True)
        f.git("-C", f.origin, "update-ref", "refs/heads/master", f.b)
        f.git("-C", f.origin, "update-ref", f.target, f.b)
        f.run("T15 orphan", fail=True)
        assert f.head() == f.b
        f.git("-C", f.d / "up", "update-ref", "refs/heads/master", f.b)
        assert "up to date" in f.run("T25 behind zero")
        assert not (f.d / "gh.calls").read_text()

    for paths in ([], ["README.md"]):
        with tempfile.TemporaryDirectory() as tmp:
            f = Fixture(Path(tmp), paths)
            assert "Remote master moved" in f.run(
                f"postpush master changed {paths}", "100", True, "postpush-master")
            assert f.head() == f.git("rev-parse", "HEAD")
            assert "Orphan" in f.run("postpush master changed: rerun", fail=True)

    for fault, message in [
        ("postpush-ref", "Published branch moved before PR creation"),
        ("postpush-master-read-error", "Stopped"),
    ]:
        with tempfile.TemporaryDirectory() as tmp:
            f = Fixture(Path(tmp))
            assert message in f.run(fault, "100", True, fault)
            assert f.head() == (f.b if fault == "postpush-ref" else f.git("rev-parse", "HEAD"))
            assert "Orphan" in f.run(fault + ": rerun", fail=True)
    for fault in ("race-base", "race-same", "late-base", "late-same", "noop", "lost-push", "write", "lost", "blank"):
        with tempfile.TemporaryDirectory() as tmp:
            f = Fixture(Path(tmp))
            if fault in ("race-base", "race-same", "late-base", "late-same", "noop", "lost-push"):
                f.run("T02 T21 " + fault, "100", True, fault)
                assert f.head() == (f.b if fault in ("race-base", "late-base") else f.git("rev-parse", "HEAD"))
            else:
                f.run(("T22 " if fault == "write" else "T23 ") + fault, "110", True, fault)
            before = f.head()
            if (f.d / "created").exists():
                f.page("pulls", [f.record()])
                assert "/pull/42" in f.run("T23 rerun after " + fault)
            else:
                assert "Orphan" in f.run("T24 rerun after " + fault, fail=True)
            assert f.head() == before


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not run this test with -O")
    assert workflow["on"]["schedule"] == [{"cron": "0 18 * * *"}]
    assert workflow["concurrency"] == {"group": "upstream-sync", "cancel-in-progress": "false"}
    exercise()
    print(f"PASS {len(cases)} workflow runs")
