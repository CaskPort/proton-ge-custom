# Proton #20 standard Make failure receipt (diagnostic-only)

Standard Smoke run 51989186598, attempt 1, job 160743331586:
Patch and Configure succeeded; Make failed; the filtered excerpt was disabled
by the existing #9-only condition; cache save completed; Smoke was skipped.
The platform's decoded-log connector could not return this job's full log.
The separate protected clean build 51983033252 and exact archive replay
51988043498 succeeded, but are not proof of standard CI success. No cause
of the standard Make failure is inferred from either fact.

This isolated push workflow does **not** build Proton, restore a cache,
change the normal Smoke workflow, run production sync, or alter #20.
It uses the ordinary authenticated GitHub Actions API with a job token
scoped to contents:read and actions:read, to receive just the named completed
job's original log. Run and job IDs, repository identity, PR 20, head/base
commits, branch names, attempt, workflow, status and relevant step
conclusions are checked before any log retrieval. The job's head SHA can
be the exact PR head or expected synthetic merge commit; both are known
from the connector and no other value is admitted.

The API exposes Make's step timestamps at second resolution. The receipt
identifies strict-window lines and a separately labeled one-second boundary
allowance. The exact existing redaction/excerpt implementation is pinned
by blob hash; first 20 and final 18 safe diagnostics are retained, not an
arbitrary tail. Fixed-pattern signal counts and a raw SHA256/length attest
what was observed; they do not assert a root cause. The minimum evidence
gate requires timestamped rows in and outside the step interval. Overlong
lines are skipped from extraction, never printed. Missing, mismatched,
incomplete or uninformative evidence stops rather than claiming success.

Raw metadata, log and stderr are kept only in a temporary private runner
directory bounded to 1 GiB per file, with an exit trap. No raw logs, URLs,
tokens, arbitrary commands or original metadata are uploaded; output is
limited to the bounded receipt JSON or fixed failure marker. No cache is
accessed. A PR-run cache can be scoped to that PR's merge ref, so it is
not presumed available from a separate push branch. Do not bypass cache
scope restrictions or launch an expensive duplicate build solely to poll.

After this receipt, identify the first concrete actionable diagnostic and
repair only the demonstrated cause. If the Actions API denies or cannot
return the historical log, state that blocker separately and consider
one authorized isolated replay only after documenting its cache/host and
failure-evidence prerequisites.
