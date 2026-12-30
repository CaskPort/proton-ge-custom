"""Fail closed on incomplete release listings; create only a verified tag once."""
import fnmatch
import json
import os
import re
import subprocess
from urllib.parse import urlsplit


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique_fields(pairs):
    item = dict(pairs)
    require(len(item) == len(pairs), "duplicate release JSON key")
    return item


def matching_releases(data, tag):
    decoder = json.JSONDecoder(object_pairs_hook=unique_fields)
    data = data.strip()
    require(data, "missing release listing")
    seen = set()
    matches = []
    while data:
        page, end = decoder.raw_decode(data)
        require(isinstance(page, list), "invalid release page")
        for item in page:
            require(isinstance(item, dict) and type(item.get("id")) is int
                    and item["id"] > 0 and isinstance(item.get("tag_name"), str)
                    and bool(item["tag_name"]) and type(item.get("draft")) is bool,
                    "incomplete release record")
            require(item["id"] not in seen, "duplicate release identity")
            seen.add(item["id"])
            if item["tag_name"] == tag:
                matches.append(item)
        data = data[end:].lstrip()
    require(len(matches) <= 1, "ambiguous release tag")
    return matches


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    tag = os.environ["GITHUB_REF_NAME"]
    event = os.environ["GITHUB_EVENT_NAME"]
    server = os.environ["GITHUB_SERVER_URL"]
    parsed = urlsplit(server)
    require(parsed.scheme == "https" and parsed.hostname and not parsed.username
            and not parsed.password and not parsed.port and not parsed.query
            and not parsed.fragment and parsed.path in ("", "/"),
            "unexpected GitHub server")
    require(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo),
            "invalid repository identity")
    require(os.environ["GITHUB_REF_TYPE"] == "tag" and event in ("push", "release"),
            "not a release or tag-push event")
    require(tag and subprocess.run(
        ["git", "check-ref-format", "refs/tags/" + tag], check=False).returncode == 0,
        "invalid release tag")
    if event == "push":
        require(fnmatch.fnmatchcase(tag, "GE-Proton*-*"), "non-release tag push")

    # A failed or partial paginated GET never means absence. Listing includes
    # accessible draft releases, which must not be recreated on a tag push.
    env = dict(os.environ, GH_HOST=parsed.hostname)
    listed = subprocess.run(["gh", "api", "--hostname", parsed.hostname, "--paginate",
                             f"repos/{repo}/releases?per_page=100"],
                            env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, timeout=120, check=False)
    require(listed.returncode == 0, "release listing failed; no create attempted")
    if matching_releases(listed.stdout, tag):
        print("Exact tag release already exists; skipping creation.")
        return
    require(event == "push", "published release is absent; no create attempted")
    # No write retry or tag creation. --verify-tag remains mandatory.
    subprocess.run(["gh", "release", "create", tag, "--latest",
                    "--title", tag + " Released", "--notes-from-tag", "--verify-tag",
                    "--repo", server.rstrip("/") + "/" + repo],
                   env=env, timeout=120, check=True)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, subprocess.SubprocessError) as error:
        raise SystemExit(f"Release admission stopped: {error}. Inspect release state; no automatic retry.")
