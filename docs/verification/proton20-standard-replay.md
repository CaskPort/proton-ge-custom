# Proton #20 standard Make diagnostic — exact-cache gate

Run 51989186598, job 160743331586, failed in Make after about two hours.
Patch and Configure passed; cache Save passed, Smoke was skipped, no product
artifact was uploaded. The original Make excerpt was intentionally limited to
PR #9, so #20 produced no excerpt. A narrowly scoped authenticated log-only
attempt (52005111754) returned LOG_RETRIEVAL_FAILED; do not repeat it.

This one-off push workflow only runs on a separate diagnostic ref and attempt
1. It verifies the direct product parent and four add-only paths, then requests
only the exact postfailure cache key through normal GitHub Actions restore.
PR caches are normally restricted to their merge ref, so a cache miss is
expected and is an intentional stop with a receipt, **not** a cold build.
There is no prefix fallback, cache export, cache save, log permissions bypass,
or alteration to the original PR/workflows. Do not retry this workflow.

If legitimately restored, that cache is from *after* the original failure,
not proof of identical original input. The job retains original ubuntu-latest
label, cleanup, apt dependencies, recursive submodules, prep script, early
strip patch, exact synthetic merge/tree, git describe/build name, standard
Docker configure and parallel redist. Runner image, apt revisions and
time-varying SDK availability cannot be retroactively proved. The configured
SDK tag must resolve to the digest used by the earlier successful protected
build, else stop. The original failed standard run's image digest was not
available. Checkout credentials are deliberately not persisted. The Make
budget is at most 195 minutes within a 240-minute job; timeout is distinct
from natural Make failure. Filter captures bounded recognized errors and
fixed counters while consuming the whole stream; raw output is not retained
or uploaded. A zero Make exit alone is not a standard Smoke pass. No product
artifacts are published by this diagnostic. Prior protected build/replay
51983033252/51988043498 remain separate evidence.

A cache-scope miss or other input mismatch leaves the original failure
unresolved. Consider a different *explicitly authorized* test rather than
guessing the cause or automatically repeating a costly cold build.
