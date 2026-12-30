# Exact recursive dependency admission

The existing `git submodule update --init --filter=tree:0 --recursive`
can return zero while deliberately skipping a configured nested Gitlink.
A local, network-free Git fixture using `submodule.leaf.update=none`
reproduced this: update succeeded, but `git submodule status --recursive`
reported the leaf as uninitialized. An index staged with a different
Gitlink can also make the status look current although the checked-out
commit differs from the committed HEAD tree.

Before any production patch application, the build job now checks the
actual committed HEAD and each direct and nested Gitlink by exact object
ID, non-symlink canonical path and independent Git root. It reports every
verified path only on complete success. The scan is read-only, bounded and
fails closed on a missing, wrong, redirected, unreadable or non-pristine
checkout (tracked, untracked, and ignored files). It uses GIT_OPTIONAL_LOCKS=0
to avoid optional index refresh writes, disables fsmonitor and lazy fetch,
and fails if the required local Git objects are unavailable. It
never changes origins, downloads a skipped dependency, resets or deletes
anything. Normal `git submodule update` behavior is unchanged. If an
upstream deliberately excludes an optional nested module, review that
specific exclusion before changing the admission policy; do not silently
claim that a missing module was verified.

```sh
python3 -B scripts/verify-submodule-pins.py --expected-head "$(git rev-parse HEAD)"
python3 -B -m unittest discover -s tests -p test_submodule_pins.py
```

The nine tests use real disposable Git repositories and local submodule
paths only: successful old update with missing nested checkout, complete
explicit local checkout positive, direct and nested SHA drift, staged
Gitlink mismatch, missing/plain directory, symlink, wrong overall
HEAD, dirty/ignored input despite successful update, and spaces in Gitlink paths. They do not download a real dependency or prove build/runtime
compatibility. The check is a sequential admission, not a lock against
another process changing the checkout afterwards. The build already runs
in an isolated runner. All 43 direct Gitlinks on the current source remain
unchanged; no package/runtime or release is asserted here.
