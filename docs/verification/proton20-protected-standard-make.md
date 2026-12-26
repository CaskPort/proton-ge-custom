# Proton #20 protected Docker correction, ordinary Make retry

This is a single diagnostic push on the existing isolated
dot/diag-proton18-registry-build ref; no product/PR workflow changes.
The failed original standard run 51989186598 remains failed and its log was
unavailable (52005111754), as was its exact cache in an independent ref
(52006176995). Neither is retried or bypassed.

An ordinary standard runner with Docker 29.4.2/SDK exact digest demonstrated
i386 libc AF_UNIX creation ENOSYS (52006664650). The paired protected official
29.4.2 → 29.10.2 correction (52008935111, artifact 17934813966 SHA256
1c0182fec63ef8ca49d5664ce1fc2e13f601a9ce87b5f0eb1a3402017355add4)
restored 32/32 positive ordinary socket operations under unchanged default
protections. This does not identify the original Make failure.

The prior full protected build 51983033252 successfully built the exact
product tree and its separate replay 51988043498 passed 7 routes, but used
a distinct build name, bare product head, protected extra configure flags
and preparation gates. This run keeps the ordinary standard synthetic merge
EE00158e… and exact standard build name, ubuntu-latest host cleanup/dependencies,
recursive submodules, prep and early strip patch, unmodified standard configure
and Make redist recipe. It adds only the verified official Docker correction,
ordinary positive socket gate and evidence controls. No daemon security
change, no alternate product source or injected source helper, no protected
workflow modifications.

The exact relevant *successful same-product* compiler cache
ccache-proton-51983033252 is requested through native same-ref restore; its
save step succeeded. It is not the failed run's original cache, and presence
does not prove an individual compiler hit. There is no restore prefix, cache
write, or cold fallback. If unavailable or any source/version/SDK gate
fails, stop. The same standard SDK tag must resolve to the known prior digest.
Job budget is 360 minutes, Make limited to at most 320 minutes, within 340
minutes from start, reserving transfer time. The collector drains Make
output, retains bounded filtered diagnostics and returns actual Make/collector
exit codes; no raw log retained. Container activity is checked before and
after Make; an unknown residual container is not modified and the disposable
runner is left to shut it down. Only an independently checksum-verified
diagnostic archive is uploaded, then the unmodified standard reusable Smoke
job is run against it. Neither an artifact nor a green Make exit alone
constitutes a standard Smoke pass.
