# Mandatory production preparation stages

This is an independent follow-up against #7, not a Wine/Proton re-port.
The ordinary build's `protonprep-valve-staging.sh` is a separate process:
removing `|| true` in the calling workflow does not stop internal Bash
commands whose failures are ignored. In particular, a failed `pushd dxvk`
could continue with `git reset --hard HEAD` and `git clean -xdf` in the
Proton root. A failed WineOpenXR copy, Staging installation, configure revert,
`autoreconf`, or protocol generation could also be followed by later work.

The preparation script must run at its actual repository root. Before any
existing reset/clean in a direct submodule, require the tracked gitlink,
canonical directory, independent Git root, and exact checked-out commit.
`wineopenxr` is a tracked Proton subtree, not a submodule: require its
tracked tree and the enclosing Proton Git root, rejecting a foreign nested
checkout. The existing destructive reset/clean operations themselves are
unchanged; this adds fail-closed admission, not permission to run the build
script on an unbacked-up or in-use checkout.

Mandatory stage failures now produce `FAILED stage=...` and exit 43.
Strict Wine patch failure retains exit 42. The existing `apply_patch` and
`apply_all_in_dir` functions, their GE fallback/fuzz, strict hunk policy,
Staging exclusions, patch list, source pins, and patch bodies are unchanged.
The legacy `--check` also stops if shadow allocation/export/setup fails;
`scripts/pp-check.sh --check` remains the canonical check-only gate.

## Verification

Baseline #7 `d5e7d578390142c97edefa1f45050c4b244e875b`, original script blob
`73b765a6a79528247d6d74d0cd8a4855e209bc39`. Run the offline fixture:

```sh
old=$(mktemp)
trap 'rm -f "$old"' EXIT
git show d5e7d578390142c97edefa1f45050c4b244e875b:patches/protonprep-valve-staging.sh > "$old"
python3 -B tests/test_production_stage_admission.py "$old" patches/protonprep-valve-staging.sh
```

The tests extract literal production stage lines from both revisions and
execute only those in disposable repositories. The destructive Git commands
are stubs recording the intended working directory; no real reset, clean,
network, build, or release takes place. The old missing-submodule case
records reset/clean in the root and reaches a sentinel; the corrected code
stops before either. Other controls include ordinary nested paths, wrong
SHA, symlink, wrong root, pinned submodule, tracked WineOpenXR subtree versus
foreign nested repo, copy, Staging, revert, and generator results; policy
functions remain byte-identical. Local 15 tests passed. The legacy shadow controls also replay a complete tar stream followed by an archive failure, reject allocation and pin drift, and verify cleanup. Ordinary `python3 -B -m unittest discover -s tests` resolves the same immutable baseline from Git (a shallow checkout without the baseline fails closed). This does not prove
that the full real production preparation/build or runtime is successful.
The full correct candidate and same-artifact CI remain necessary before any
integration.
