# External Wine build and packaged launcher repairs

This change is an incremental repair of the draft Proton #18 source
(`75e2e7034c24f4adb83a5dd49e279a46ee2e76c9`), stacked on #9
(`c1e5bfc901ed59b02cfdd6a39b3cd3558c6a85dd`). It retains the
existing Sony/controller patches in #18; it does not claim their
physical runtime correctness. The Wine submodule is a separate
clean build-overlay donor derived from #9's exact Wine source, not
the earlier donor carrying an unsafe raw-button dispatch restoration.

## Source repair

- `patches/proton-ds5-haptic/0211-*` fixes two duplicate definitions
  in the existing #18 mmdevapi series. Only the shadowed earlier
  definitions are removed. The retained later implementations and
  existing hardware-specific behavior are not expanded.
- `patches/protonprep-valve-staging.sh` treats WineOpenXR as a
  root-tracked directory, not an independent Git submodule, applies
  its patch files relative to the root, confirms reversible patch
  application and checks the resolved loader link. It also restores
  tracked generated JsonCpp sources before repeat application.
- `patches/vrclient/0002-*` removes inactive split-build include
  blocks from the actual amalgamation. Its active macro and includes
  are preserved; normalized preprocessor output and C++ compilation
  were tested in the prior diagnostic lane.
- The launcher defaults to the intentionally i386-only Wine D3D8
  builtin; it no longer requires a nonexistent x86_64 Wine builtin.
  DXVK D3D8 opt-in retains both architecture-specific DLL copies and
  the native override. Switching back removes only known tracked
  regular byte-identical x64 DXVK and matching tracked debug symlinks,
  with metadata updated atomically before unlink and revalidated.
  Unknown/untracked/user-replaced paths are preserved. Absence of the
  required i386 source remains an error.

The architecture-specific vrclient name, external import aliases and
global typelib scan are fixed at the Wine build producer, not via a
fake DLL, install-name alias workaround or skipped launcher copy.

## Verification boundaries

`python3 scripts/tests/test_d3d8_policy.py` executes the exact
launcher AST on PE-shaped synthetic fixtures; fresh/default/opt-in
and reverse transitions, missing source, user replacement/symlink,
and tracker-write failure are distinguished.

Prior diagnostic run 51973939368 successfully built the full redist,
and run 51979877129 verified the same authenticated archive:
stage/archive asset inventory 70/70; fresh PE32/PE64 normal launcher,
initialized-prefix direct PE32/PE64, fresh UMU32/64 and DXVK64
launcher/copy witnesses. The previous missing stdout result remained
red; the corrected witness used an exclusive flushed prefix-local
file written by the test PE with its ABI/nonce after a Win32 event
check. The Steam/UMU helper creates a new console and does not inherit
the parent's stdout for a console PE.

Those runs used a separate diagnostic donor, not this clean product
source. The exact clean product still requires strict combined patch
preparation, target compiler checks, a full secure hosted SDK build,
complete packaging, and a new independently authenticated archive
smoke. No graphics/game, controller, physical haptic or raw mouse
behavior is proven by those tests.

The prior runner Docker 29.4.2 blocked the 32-bit legacy socketcall
ABI with ENOSYS. Signed official Docker 29.10.2 and default
AppArmor/seccomp restored both AF_UNIX ABIs while retaining AF_ALG
denial in the exact SDK. The hosted verification must keep that
security gate independent of product source. No unconfined profile,
blanket legacy-syscall allowance, arbitrary profile edits or
production release workflow changes are justified.
