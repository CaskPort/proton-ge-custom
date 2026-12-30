"""Run from the checked-out base. Only Git and gh communicate with remotes."""
import json
import os
import re
import subprocess as sp
import tempfile
from fnmatch import fnmatchcase
from pathlib import Path

repo = os.environ["GITHUB_REPOSITORY"]
source = os.environ["UPSTREAM_REPO"]
ref = os.environ["UPSTREAM_REF"]
base = os.environ["BASE_SHA"]
upstream = os.environ["UPSTREAM_SHA"]
behind = int(os.environ["BEHIND"])
patterns = os.environ["TRIVIAL_PATTERNS"].split()
prefix = "sync/upstream-"
short = upstream[:7]  # Stable across clones, even if Git's auto-abbreviation grows.
branch = prefix + short
target = "refs/heads/" + branch
merge_title = "[upstream-sync] merge upstream/" + short
trivial_suffix = " (trivial auto-resolved)"
issue_title = "[upstream-sync] conflict with upstream/" + short
up_line = f"- upstream: {source}@{ref} (`{upstream}`)"
base_line = f"- base: `{base}` (behind {behind})"
legacy = f"upstream `{upstream}` との conflict は自明ファイルのみのため自動解決しました。"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def summary(message):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as out:
        print(message, file=out)


def git(*args):
    return sp.check_output(["git", *args]).decode().strip()


def verify_parents(head):
    require(git("rev-list", "--parents", "-n", "1", head) == f"{head} {base} {upstream}",
            "Expected exactly the pinned base and upstream parents, in order")


def unique_fields(pairs):
    item = dict(pairs)
    require(len(item) == len(pairs), "Duplicate JSON fields")
    return item


def listing(endpoint, state=""):
    # gh emits successive page arrays. A nonzero exit invalidates all pages.
    data = sp.check_output(["gh", "api", "--paginate",
                            f"repos/{repo}/{endpoint}?per_page=100{state}"]).decode().strip()
    require(data, f"Missing {endpoint} response")
    decoder = json.JSONDecoder(object_pairs_hook=unique_fields)
    seen = set()
    while data:
        page, end = decoder.raw_decode(data)
        require(isinstance(page, list), f"Invalid {endpoint} page")
        for item in page:
            require(isinstance(item, dict), f"Invalid {endpoint} record")
            key = item["name" if endpoint == "labels" else "html_url"]
            require(isinstance(key, str) and key.strip() and key not in seen,
                    f"Missing or duplicate {endpoint} identity")
            seen.add(key)
            yield item
        data = data[end:].lstrip()


def report_url(url, kind):
    require(re.fullmatch(re.escape(f"https://github.com/{repo}/{kind}/") + r"[1-9]\d*", url),
            "Missing or invalid report URL")
    return url


def remote_heads():
    result = sp.run(["git", "ls-remote", "--exit-code", "--heads", "origin",
                     "refs/heads/" + prefix + "*"], stdout=sp.PIPE, text=True)
    if result.returncode == 2 and not result.stdout:
        return {}
    result.check_returncode()
    require(result.stdout, "Empty remote response")
    heads = {}
    for line in result.stdout.splitlines():
        sha, name = line.split("\t")
        require(re.fullmatch("[0-9a-f]{40}", sha) and name.startswith("refs/heads/" + prefix),
                "Invalid remote head")
        suffix = name.removeprefix("refs/heads/" + prefix)
        if 4 <= len(suffix) <= 40 and upstream.startswith(suffix):
            heads[name] = sha
    return heads


def report_lines(item):
    require(isinstance(item["title"], str) and item["title"].strip() and
            (item["body"] is None or isinstance(item["body"], str)), "Invalid report")
    return (item["body"] or "").splitlines()


def mentions_target(lines):
    return any(line.startswith("- upstream: ") and line.endswith(f" (`{upstream}`)")
               for line in lines)


def existing_issues(open_pulls):
    for item in listing("issues", "&state=open"):
        lines = report_lines(item)
        require(item["state"] == "open", "Unexpected issue state")
        if "pull_request" in item:
            url = report_url(item["html_url"], "pull")
            require(item["pull_request"]["html_url"] == url, "Invalid PR link in issues")
            open_pulls[url] = (item["title"], lines)
            continue
        report_url(item["html_url"], "issues")
        match = re.fullmatch(r"\[upstream-sync\] conflict with upstream/([0-9a-f]{4,40})",
                             item["title"])
        if (match and upstream.startswith(match[1])) or mentions_target(lines):
            fields = [x for x in lines if x.startswith(("- upstream:", "- base:"))]
            require(match and upstream.startswith(match[1]) and fields == [up_line, base_line],
                    "Mismatched sync issue")
            yield item["html_url"]


def existing_pr(heads, open_pulls):
    # No base/head API filter: it would hide wrong forks and wrong targets.
    candidates = []
    for pr in listing("pulls", "&state=all"):
        lines = report_lines(pr)
        url = report_url(pr["html_url"], "pull")
        require(pr["state"] in ("open", "closed"), "Unexpected PR state")
        if pr["state"] == "open":
            require(open_pulls.pop(url, None) == (pr["title"], lines),
                    "Open PR differs between issues and pulls")
        for side in (pr["base"], pr["head"]):
            require(isinstance(side["ref"], str) and side["ref"]
                    and re.fullmatch("[0-9a-f]{40}", side["sha"])
                    and isinstance(side["repo"]["full_name"], str) and side["repo"]["full_name"],
                    "Incomplete PR refs")
        name = pr["head"]["ref"]
        title = pr["title"]
        suffix = name.removeprefix(prefix)
        same_ref = name.startswith(prefix) and len(suffix) >= 4 and upstream.startswith(suffix)
        if same_ref or title.startswith(merge_title) or mentions_target(lines) or legacy in lines:
            candidates.append((pr, lines))
    require(not open_pulls, "Open PR missing from pulls")
    if not candidates:
        require(not heads, f"Orphan or ambiguous sync ref: {heads}")
        return None

    require(len(candidates) == 1, "Multiple sync PR candidates")
    pr, lines = candidates[0]
    head = pr["head"]
    sha = head["sha"]
    require(pr["state"] == "open" and pr["title"] in (merge_title, merge_title + trivial_suffix)
            and head["repo"]["full_name"] == repo and head["ref"] == branch
            and pr["base"]["repo"]["full_name"] == repo and pr["base"]["ref"] == "master"
            and pr["base"]["sha"] == base and heads == {target: sha},
            "Closed, stale or mismatched sync PR")
    fields = [line for line in lines if line.startswith(("- upstream:", "- base:"))]
    require(fields == [up_line, base_line] or
            (not fields and lines[:1] == [legacy] and pr["title"] == merge_title + trivial_suffix),
            "PR metadata does not match the pinned pair")
    git("fetch", "--no-tags", "origin", target)
    require(git("rev-parse", "FETCH_HEAD") == sha, "PR head moved")
    verify_parents(sha)
    return report_url(pr["html_url"], "pull")


def reported():
    # The issues endpoint includes PRs. Use those entries only to detect
    # incomplete or inconsistent reads, never to skip the PR checks.
    open_pulls = {}
    issues = list(existing_issues(open_pulls))
    pr = existing_pr(remote_heads(), open_pulls)
    require(len(issues) + bool(pr) <= 1, "Ambiguous sync reports")
    if pr or issues:
        summary("Existing sync report: " + (pr or issues[0]))
        return True
    return False


def merge():
    require(git("rev-parse", "HEAD") == base, "Base moved")
    result = sp.run(["git", "-c", "rerere.enabled=false", "merge", "--no-commit",
                     "--no-ff", upstream], stdout=sp.PIPE)
    require(result.returncode in (0, 1) and git("rev-parse", "--verify", "MERGE_HEAD") == upstream,
            "Merge did not establish the pinned state")
    data = sp.check_output(["git", "diff", "--name-only", "--diff-filter=U", "-z"])
    require(bool(data) == bool(result.returncode) and (not data or data.endswith(b"\0")),
            "Inconsistent merge exit status or conflict set")
    return [os.fsdecode(p) for p in data.split(b"\0")[:-1]]


def prepare():
    git("config", "user.name", "github-actions[bot]")
    git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    paths = merge()
    git("merge", "--abort")
    require(git("rev-parse", "HEAD") == base, "Base moved after probe")
    if any(not any(fnmatchcase(p, pat) for pat in patterns) for p in paths):
        return "issue", paths

    require(merge() == paths, "Replay changed the merge result or conflict set")
    for path in paths:
        git("rev-parse", "--verify", ":3:" + path)
    for path in paths:
        git("--literal-pathspecs", "checkout", "--theirs", "--", path)
        git("--literal-pathspecs", "add", "--", path)
    git("commit", "-m", f"chore(sync): merge {source}@{short}" + (trivial_suffix if paths else ""))
    verify_parents(git("rev-parse", "HEAD"))
    return "trivial" if paths else "clean", paths


def body_for(mode, paths):
    issue = mode == "issue"
    text = "## Upstream Sync " + ("conflict" if issue else "PR") + "\n\n"
    text += f"{up_line}\n{base_line}\n\n"
    if mode == "trivial":
        text += legacy + "\n\n"
    if paths:
        text += ("### Conflict files" if issue else "### Auto-resolved files") + "\n"
        text += "".join("    " + json.dumps(path) + "\n" for path in paths)
    text += "\n### Upstream changes\n"
    log = git("log", "--oneline", "-n", "10" if issue else "20",
              upstream if issue else f"{base}..{upstream}")
    text += "".join("    " + line + "\n" for line in log.splitlines())
    if issue:
        text += f"""
### How to resolve
自動 merge に失敗しました。新しい clone で以下を実行し、競合を手動で解決してください。
取得できない SHA をブランチの先端で代用しないでください。

```bash
set -e
git fetch --no-tags origin {base}
git fetch --no-tags https://github.com/{source}.git {upstream}
git checkout -b {branch} {base}
if ! git merge --no-ff --no-commit {upstream}; then
  test "$(git rev-parse --verify MERGE_HEAD)" = "{upstream}"
fi
```

解決後に変更をステージし、両親を確認してから PR を作成してください。

```bash
set -e
git commit --no-edit
test "$(git rev-list --parents -n 1 HEAD)" = "$(git rev-parse HEAD) {base} {upstream}"
```
"""
    require(len(text.encode()) <= 65536, "Report too long")
    return text


def create_branch(directory, head):
    # docs/SYNC.md prohibits force/lease. Reject any nonzero advertised old ID.
    # Git's receive-pack then checks the zero old ID under its ref lock.
    hook = directory / "pre-push"
    hook.write_text(f"""#!/bin/sh
set -eu
read -r local_ref new remote_ref old
test "$new" = "{head}"
test "$remote_ref" = "{target}"
test "$old" = "{'0' * 40}"
if read -r extra; then exit 1; fi
""")
    hook.chmod(0o700)
    require(os.access(hook, os.X_OK), "Cannot run create-only hook")
    result = git("-c", f"core.hooksPath={directory}", "push", "--porcelain",
                 "--no-follow-tags", "origin", f"{head}:{target}")
    # An identical concurrent ref may be reported as up-to-date with exit 0.
    updates = [line for line in result.splitlines() if "\t" in line]
    require(len(updates) == 1 and updates[0].startswith(f"*\t{head}:{target}\t")
            and remote_heads() == {target: head}, "New branch creation not confirmed")


def verify_remote_master():
    require(git("ls-remote", "--exit-code", "--heads", "origin", "refs/heads/master")
            == f"{base}\trefs/heads/master", "Remote master moved")


def publish(mode, paths, directory):
    issue = mode == "issue"
    title = issue_title if issue else merge_title + (trivial_suffix if paths else "")
    body = directory / "report.md"
    body.write_text(body_for(mode, paths), encoding="utf8")
    wanted = ["upstream-sync"]
    if issue or paths:
        wanted.append("conflict" if issue else "automerge-trivial")
    labels = {label["name"] for label in listing("labels")}
    args = ["gh", "issue" if issue else "pr", "create", "--repo", repo,
            "--title", title, "--body-file", str(body)]
    for label in wanted:
        if label in labels:
            args.extend(["--label", label])

    if reported():
        return
    verify_remote_master()
    if not issue:
        head = git("rev-parse", "HEAD")
        verify_parents(head)
        args.extend(["--base", "master", "--head", branch])
        summary(f"Creating {branch} at {head}")
        create_branch(directory, head)
        # The receiver may accept our new ref while master advances separately.
        # Stop before PR creation and retain the new branch for human inspection.
        # The two reads cannot make the later API write atomic.
        verify_remote_master()
        require(remote_heads() == {target: head}, "Published branch moved before PR creation")
    url = sp.check_output(args, text=True).strip()
    summary("Created " + report_url(url, "issues" if issue else "pull"))


def main():
    require(all(re.fullmatch("[0-9a-f]{40}", sha) for sha in (base, upstream))
            and git("rev-parse", "HEAD") == base and behind > 0, "Invalid sync pins")
    summary(f"## Upstream Sync\n{up_line}\n{base_line}\n- target: {branch}")
    if not reported():
        mode, paths = prepare()
        with tempfile.TemporaryDirectory() as tmp:
            publish(mode, paths, Path(tmp))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        summary(f"Stopped ({error}). Check the ref and reports before any manual action. "
                "A write may have succeeded. No automatic retry or branch deletion.")
        raise
