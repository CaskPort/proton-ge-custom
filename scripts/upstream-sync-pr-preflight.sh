#!/bin/bash
# stdout: optional comma-delimited labels, or 'skip' for an existing exact PR.
set -euo pipefail
branch="$1"
sha="$2"
mode="$3"
repo="$GITHUB_REPOSITORY"
if ! [[ "$branch" =~ ^sync/upstream-[0-9a-f]{4,40}$ && "$sha" =~ ^[0-9a-f]{40}$ &&
        "$sha" == "${branch#sync/upstream-}"* ]]; then
  echo 'Invalid sync branch or upstream SHA.' >&2
  exit 1
fi
case "$mode" in
  clean) wanted=(upstream-sync) ;;
  trivial) wanted=(upstream-sync automerge-trivial) ;;
  *) echo 'Invalid sync preflight mode.' >&2; exit 1 ;;
esac

# Query both open and closed PRs; never reopen or recreate a closed report.
matches="$(gh api --paginate --method GET "repos/$repo/pulls" \
  -f state=all -f "head=${repo%%/*}:$branch" -f base=master -F per_page=100 |
  jq -rs --arg repo "$repo" --arg branch "$branch" --arg sha "$sha" '
    if length == 0 or any(.[]; type != "array") then error("unexpected pull request listing")
    else .[][] | select(.head.ref == $branch and .head.repo.full_name == $repo and .base.ref == "master")
      | if (.html_url | type == "string" and startswith("https://github.com/" + $repo + "/pull/")) then .
        else error("missing GitHub URL for existing sync pull request") end
      | [.state, ((.title | startswith("[upstream-sync] merge upstream/")) and
           ((.body // "") | contains("`" + $sha + "`"))), .html_url] | @tsv
    end')"
if [ -n "$matches" ]; then
  if [[ "$matches" != *$'\n'* ]]; then
    IFS=$'\t' read -r state exact url <<< "$matches"
    if [ "$state" = open ] && [ "$exact" = true ]; then
      printf 'Existing sync PR: %s\n' "$url" >> "$GITHUB_STEP_SUMMARY"
      printf 'skip\n'
      exit 0
    fi
  fi
  printf 'Existing closed, mismatched, or ambiguous sync PR; not creating another:\n%s\n' "$matches" >&2
  exit 1
fi

# An existing branch with no PR is a safe stop, not permission to reuse or replace it.
if git ls-remote --exit-code --heads origin "refs/heads/$branch" >/dev/null; then
  printf 'Sync branch already exists with no matching pull request: %s\n' "$branch" >&2
  exit 1
else
  rc=$?
  if [ "$rc" -ne 2 ]; then exit "$rc"; fi
fi

# Check repo labels without trying to create missing ones.
available="$(gh api --paginate "repos/$repo/labels?per_page=100" |
  jq -rs 'if length == 0 or any(.[]; type != "array") then error("unexpected label listing")
          else .[][] | .name end')"
labels=()
for label in "${wanted[@]}"; do
  if grep -Fqx -- "$label" <<< "$available"; then labels+=("$label"); fi
done
(IFS=,; printf '%s\n' "${labels[*]}")
