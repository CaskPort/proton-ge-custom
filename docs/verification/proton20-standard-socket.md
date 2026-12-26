# Proton #20 standard-host ordinary AF_UNIX diagnostic

The original standard Make run 51989186598 failed without an excerpt or
product artifact. Read-only receipt attempt 52005111754 could not retrieve
its logs. Exact cache lookup 52006176995 reported CACHE_SCOPE_MISS_NO_BUILD.
Do not retry either or bypass cache scope.

The earlier #18 diagnostic actually observed SDK i386 libc AF_UNIX plain
socket ENOSYS, with a successful direct host trace (run 51962749079). Its
later protected Docker 29.10.2 replay passed and completed default-prefix
phases (51964506367). The exact clean #20 protected build and artifact replay
51983033252 / 51988043498 passed separately. The actual original standard
#20 failure's environment or cause is not established.

This isolated run checks only the **ordinary positive libc AF_UNIX routes**
from the existing native witness (blob 6d9ff0a28bec1f8d6a2372c2f8e97960a9a4fa78)
plus disposable pathname listener/client connect/accept and one-byte transfer.
Both ABI widths and both plain/CLOEXEC flags are independent. It never tests
a restricted address family, invokes direct/compat syscall, uses interposition,
changes daemon/security options, mounts host data, or performs a Proton build.
The Docker engine must retain built-in seccomp and enforced docker-default
AppArmor. The runner label and cleanup/apt steps match standard CI; actual
Docker client/server, kernel, runner image and digest match are recorded.
The SDK default tag from the pinned Makefile must resolve to the previously
verified digest before execution. Prior failed standard image digest/version
is unavailable; this cannot prove its precise environment.

A reproducible i386 libc failure would support a narrow ordinary protected
runner/Docker version correction, then re-test. A green witness would not
explain the original Make failure; only a separately approved bounded cold
standard reproduction (intentional cache mismatch) could collect new Make
evidence. No cache writes, full build, PR edits or production actions.
