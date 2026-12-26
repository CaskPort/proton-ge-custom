# Paired standard-host ordinary Unix socket repair test

Prior standard-host diagnostic [52006664650](https://github.com/CaskPort/proton-ge-custom/actions/runs/52006664650),
job 160799127904, head 54c148a76070d768e12ea329ab747a6fb195396e,
artifact 17934238966 SHA256 d83c033e5cbc8d23211d19d019ba5b1a0a2eaf17744a857eea680b380f467304:
Docker client/server 29.4.2, ubuntu26 image 20261214.36.1, kernel
7.0.0-1024-azure, built-in seccomp and enforced docker-default AppArmor,
SDK tag exact known digest. Both ABI compilations succeeded; 64-bit ordinary
libc AF_UNIX socket/connect/read/write controls were 16/16, 32-bit ordinary
libc socket creation failed ENOSYS (38) for both plain and CLOEXEC.
No later 32-bit operation ran. This is consistent with the independently
observed earlier #18 regression, but does not identify the original #20
standard Make failure (its log and exact restored cache remain unavailable).

This separate run reuses the identical witness source byte-for-byte and the
same SDK/runner/host setup. It runs the ordinary AF_UNIX witness before any
upgrade and accepts only the exact retained baseline signature. If the
runner's engine has changed or an unexpected baseline outcome occurs, it
stops rather than upgrading. The verified official signed Docker 29.10.2
upgrade helper from #18 (blob d1ac6209e515f87f2516d457d5cc2b71226398e6)
has only its diagnostic branch guard changed. No daemon-security settings,
privileged mode, restricted-family probes, direct system calls, fallback
profile, production workflows, full builds, or cache operations are used.
After the official upgrade, the same pinned SDK and exact same ordinary
witness runs once, requiring all 32 operations across 32/64-bit flags.

A green paired result establishes this specific current standard-host
discrepancy and supports a narrow official protected Docker version
correction proposal before the next standard Make run; it would not prove
the original failure's cause or that a complete new distribution builds.
