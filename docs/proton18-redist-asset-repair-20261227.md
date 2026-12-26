# Proton 18 diagnostic redist: architecture-aware asset repair

The successful full redist run [51965667888](https://github.com/CaskPort/proton-ge-custom/actions/runs/51965667888)
(head 6d5871077d677d9693f0890bd2be4e2382a220aa) is not a runtime success.
The authenticated package was 9028 members / 1668934410 regular bytes, manifest
SHA256 `0416e2369c32807cd96971274bf7d19c40cb9ac695e233606df4d7de515e8dbb`.
Both PE32/64 launcher tests in [51970733164](https://github.com/CaskPort/proton-ge-custom/actions/runs/51970733164)
failed before PE execution at proton setup_prefix line 1404. Receipt 17920443605
outer ZIP SHA256 `945b61e5179b637a0e459f8d569ba440402479d3a64da88b92320e317edf9f8f`.
Both hives existed, exact cleanup live=0 unknown=0.

No-build inventory run [51971600007](https://github.com/CaskPort/proton-ge-custom/actions/runs/51971600007),
receipt 17920997394 outer ZIP SHA256
`ec791935e929cc6d3cdd2557b41db6cb77a81c47a7904d3f0437b77cfa3d8785`,
proved required x86_64-windows/vrclient_x64.dll absent, real PE64
x86_64-windows/vrclient.dll present (SHA256
`0b949a9b419e8488b59b7a33d8e0f3ab92f427fa1cc1532500e4cbae853de841`),
i386 vrclient.dll and native ELF64 aliases present. Wine's Valve makedep
already resolved per-arch module/spec/install selection but used the generic
basename for linked output. The new isolated Wine donor
`0207a72c5853a286b0f2ced8cd466ea8d5e888e5`
adds only 0005 architecture-aware output name, native generator regression
and documentation on top of c58; exact old/new real native makedep and native
install utility tests proved output/installed basename red→green with
architecture-specific specs/import paths and generic/i386 names unchanged.
No post-package rename or fabricated DLL. Donor still inherits separate
unresolved XI2 raw-input changes; not a merge-ready/product promotion.

The same inventory also found default-prefix system32/d3d8.dll absent,
syswow64 Wine d3d8 and both DXVK architecture modules present. The exact
Wine pin restricts builtin d3d8 to i386 (upstream Wine intentionally
disabled the x64 module). The launcher previously attempted both
Wine-architecture copies when DXVK D3D8 was not requested. The companion
launcher change copies the required real i386 Wine builtin only in that
mode, preserving DXVK opt-in both architectures. Switching back removes
only a tracked regular x64 file that still matches the current known
DXVK payload and its known tracked debug link; unknown, untracked,
user-replaced, or symlink files are preserved. Missing ownership evidence
never authorizes deletion, and missing i386 source fails before cleanup.
Known tracked entries are atomically forgotten before unlink, then revalidated;
a failed tracker update leaves files intact and errors propagate.
Local exact-AST synthetic transition tests passed; no product runtime
claim from these tests.

The inventory also reported i386 wineopenxr PE/ELF absent: not a default
launcher requirement or accidental missing feature, because Makefile.in
explicitly skips i386 OpenXR-SDK build and only x86_64/aarch64 Wine depend
on OpenXR; launcher installs 64-bit runtime JSON. Asset classification
now marks Wine x64 builtin d3d8 and i386 OpenXR as intentionally not built
and tests required default/advertised feature files independently.

The next isolated full redist attempt must retain the proven official
protected Docker 29.10.2 default security gate, exact SDK digest,
same-run secure socket witness, previous successful full-build cache
`ccache-proton-51965667888` (availability checked prospectively),
bounded Make budget and container quiescence. The actual applied Wine
0005 hunk is reverse-checked. After Make succeeds, the assembled staging
tree must pass both launcher core-byte and architecture-specific asset
gates. A missing asset leaves CI red; a Make-success package can still be
retained for diagnosis, not release. Only subsequent exact archive
verification and actual PE32/64 fresh-prefix launcher tests can establish
runtime success. No merge/release, physical controller, game, or X11
runtime correctness is asserted.
