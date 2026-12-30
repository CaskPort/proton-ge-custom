# Patch documentation

Before auditing, editing, applying, moving, removing, or retargeting a patch, read [the patch catalog](docs/patches/README.md), the matching directory README, and the individual patch page. Follow their references for application order, dependencies, caveats, and existing evidence. Check those notes against the actual source, upstream/submodule pin, and current tree before acting. Documentation does not prove successful verification or grant permission to act.

When adding, removing, moving, or retargeting any tracked `patches/**/*.patch`, or changing its application route, update the corresponding patch page and affected directory summaries and indexes under `docs/patches/` in the same PR. Include newly tracked patch directories and remove stale generated pages.

Distinguish source metadata, configured application, successful application, build, and runtime evidence. Cite the exact commit and relevant script or manifest for each verified claim. Record unknown subjects, provenance, and test results as unknown; do not infer activation from file presence or copy patch bodies into documentation.

Run `python3 -B docs/patches/generate_catalog.py --baseline <source-commit> --check` after regenerating the catalog. See `docs/patches/README.md` for the pinned source and regeneration instructions.

## Integration branch rules and behavioral TDD

- For PRs targeting `develop` or `master`, deliver fork-specific changes to
  upstream-owned source as tracked `.patch` files in the owning patch series.
  Scratch/work branches may edit source to derive the patch, but those raw
  edits must not be included in the integration diff. Verify the resulting
  tree against the selected pristine upstream and last integrated baseline;
  distinguish genuine upstream sync commits from fork-specific edits.
- Before editing or retargeting a behavioral patch, state its expected
  behavior and record a failing regression or exact known-good comparison.
  Run the same test after the change. Patch application, compilation, static
  checks and mocks do not replace the runtime gate.
- For every affected keyboard, mouse, audio or video path, run hosted virtual
  end-to-end checks before integrating. Separate X11 and native Wayland when
  applicable. Drive input from the outside and observe it at the Wine app;
  for audio, play a deterministic signal and analyze captured PCM for timing,
  channel mapping, dropouts and sample content, allowing declared format
  conversion; for video, verify advancing decoded frames and their content.
  Use hardware only for behavior the virtual setup cannot substantiate
  (for example DualSense haptics). Record missing evidence as unverified;
  do not use a skipped or unrelated check to clear a required gate.

Put Wine-owned patches in the Wine series when that is the owning layer;
put Proton-specific overlays in this repository's patch series. Explicitly
reviewed submodule pin updates and fork-owned CI/docs/build orchestration
are permitted. They cannot be used to smuggle untracked source changes.

- Existing submodule pins are an explicit exception: `develop` and `master`
  may receive a reviewed gitlink-only update to a new exact commit from the
  configured upstream. Record old and new SHAs and run the affected build and
  regression gates. This does not permit changing the submodule source URL,
  adding or removing a submodule, or directly editing or vendoring its source.
