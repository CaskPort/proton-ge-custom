# Proton #20 standard Smoke transport discriminator

This is a no-build diagnostic, not a product fix or a replacement standard test.
The exact source run is [52010056726](https://github.com/CaskPort/proton-ge-custom/actions/runs/52010056726):
producer job 160810081996 succeeded (protected Docker, unchanged ordinary Make, same product tree),
while standard Smoke job 160825429764 was red at Assert sentinel and prefix. Its boot command
returned zero but stdout was empty; subsequent registry assertions did not execute. Preserve this red.
The exact package is artifact 17938306599, checksum 17937619820, old stdout/stderr receipt 17938061932
and producer receipt 17937729292. All IDs, outer hashes, sizes, run/head/repository identities and
inner SHA-512 are checked before unpacking. The same prior safe extractor and launcher/default-prefix
hash checks are retained. No Make, product mutation, privileged Wine, user Steam data or release.

## Hypothesis, not conclusion
In merge `ee00158e6a685e3430ee1f92ce0a4f80d970ee62`, the ordinary non-UMU Proton launcher
(`proton`, c03c7609e98db2f1c3af43f9e8a81f9d3e509a49) calls built-in steam.exe.
`steam_helper/steam.cpp` b318dab109219f45eef0cb2b746aa45f300a1d37 lines 1155–1180
distinguish literal .exe suffix and lines 1360–1418 show ShellExecuteW returns no process handle,
whereas CreateProcessW obtains one. The outer return code starts at 0 (1755), and only a valid child
handle updates it (1886–1892). Bare cmd can thus return zero without proof of child execution.
The ordinary test must still be measured; the source alone is not a measured cause.

## Matrix
All four ordinary rows get a fresh prefix and isolated HOME/Steam directory, identical
sentinel value and PROTON_LOG=1, no SteamGameId, same Xvfb/timeout wrapper and package.
The first two invoke the exact original echo expression, changing only cmd to cmd.exe.
The second pair writes a synthetic fixed marker to C:\proton20-file.txt, before cleanup,
and records absence/late appearance distinctly; never substitute the file rows for stdout proof.
After independently verifying system.reg/user.reg and quiescence in the suffix file lane,
invoke a separately compiled previously reviewed PE64 witness via runinprefix, writing a different
exact file token. Each lane records stdout bytes/hash and sentinel at launcher return and after
cleanup, registry presence independently of grep, file state, real exit status, and quiescence.
The diagnostic never declares standard CI green; it returns 2 with its classified outcome and
bounded synthetic JSON receipts only. A standard fixture change would require separate review
and official standard CI, not laundering the prior red. No repeated Make.
