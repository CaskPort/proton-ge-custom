# Proton 18 diagnostic: SDK socketcall failure and protected replay

Scope: the isolated `dot/diag-proton18-registry-build` branch, not a release or
merge. The product Wine gitlink remains
`c58c5af3568aad567ba0c10b72c75976618e33e5`. All rows below are retained
hosted CI observations, not claims that a new full distribution build passed.
Artifact ZIP digests identify the receipts even after short-lived retention
expires.

| Run / artifact | SHA-256 of exact ZIP | Observation |
|---|---|---|
| [51955897061](https://github.com/CaskPort/proton-ge-custom/actions/runs/51955897061) / 17916542384 | `ac346d66725a9e6eaa30ca2fbba0cf9b92eb27f017821b5d3f74e0fb6de985cc` | Make redist failed: wineboot direct exit 1, pipe-drain deadline, `wine: socket : Function not implemented`. The job retained its failure and saved the cache. |
| Same failed run / 17916891501 | `1697b469bb49b49d33aaedc6a16ab779e7ba2a42eef5c64fbe3dd070f2ba19e2` | Sealed 628,210,887-byte public runtime ZIP, restricted to pre-prefix files; not a distribution or runnable archive claim. Its inner manifest and executable hashes were verified in replay. |
| [51961327133](https://github.com/CaskPort/proton-ge-custom/actions/runs/51961327133) / 17916853787 | `4b0a5935e154e78a67dc3196b19651003e377f3b53c4b4f45cc6160ad275be0a` | SDK wineboot direct exit 1; exact AF_UNIX/SOCK_STREAM/0 failed ENOSYS. Hosted helper completed, but cleanup unknown=3 prevented host trace, so gate failed. |
| [51962749079](https://github.com/CaskPort/proton-ge-custom/actions/runs/51962749079) / 17917219767 | `46b01854287f16d1dfd739ac7925f60e5265ef39736da5429c5240d8045b8f63` | SDK 64-bit native libc/direct passed; i386 libc and legacy socketcall number 102 failed ENOSYS while direct syscall 359 passed, with plain and runtime library environments. Actual Wine trace had syscall 102 ENOSYS; host trace wineboot succeeded. 64-bit interposition had no matching marker, so no origin is inferred from it. |
| [51964506367](https://github.com/CaskPort/proton-ge-custom/actions/runs/51964506367) / 17918007674 | `15f60ec2d6baf946779671954602e6d59443b52b66704131a502282c3a8eacd5` | Official signed Docker upgrade 29.4.2 → 29.10.2; builtin seccomp and enforced docker-default AppArmor; 30/30 socket controls passed. Same sealed SDK runtime completed all six default-prefix phases. |

## Measured secure replay

The exact Steam SDK digest was
`registry.gitlab.steamos.cloud/proton/steamrt4/sdk/x86_64@sha256:6c1789cad862fd8ed9d46d71bbf8752bb7cb2336ab5e9680c0f0e3e7c88d77f1`.
Both ELF64 launchers remained unchanged. The protected replay tested both
32-bit and 64-bit AF_UNIX libc/direct/legacy socketcall (where applicable),
plain and CLOEXEC, and benign unbound AF_ALG negative cases under ordinary
and runtime library environments; all 30 allowed/denied results matched.
On i386 the legacy AF_ALG socketcall was denied EACCES; direct AF_ALG was
denied EPERM. No algorithm was bound or used.

The same archived runtime executed wineboot and wineserver-wait with direct
exit 0 and EOF; user.reg and system.reg were regular files after each phase.
DLL symlinks, drive links and both registry filtering phases succeeded.
Cleanup reported kill=1, wait=0, live=0, unknown=0, preexisting_opaque=0;
the outer container quiescence gate also passed. A nonzero kill is not
silently relabeled as a successful kill.

The official explanation is Docker Engine 29.4.2's socketcall regression
during CVE-2026-31431 mitigation, corrected in 29.4.3 with targeted LSM
restrictions. The tested current version is 29.10.2. See
[Docker release notes](https://docs.docker.com/engine/release-notes/29/),
[upstream fix](https://github.com/moby/moby/pull/52537), and
[runner image Docker version](https://github.com/actions/runner-images/blob/ubuntu26/20261214.36/images/ubuntu/Ubuntu2604-Readme.md).
No legacy seccomp profile, unconfined mode or broad security relaxation is
part of this diagnostic.

## Next verification

The full redist retry must establish the same protected engine, use the
exact verified Steam SDK digest and run the native security gate inside
the actual configured Make container before restoring the exact prior
cache `ccache-proton-51955897061`. The previous save succeeded, but actual
cache availability and hit witness are checked prospectively; eviction
stops the retry rather than starting another long cold build. The existing
bounded Make budget and quiescence/diagnostic artifact policies remain.
A full distribution rebuild, installation, launch and release verification
are **not yet established** by the archive replay.
