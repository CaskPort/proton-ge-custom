# Patch documentation

Before auditing, editing, applying, moving, removing, or retargeting a patch, read [the patch catalog](docs/patches/README.md), the matching directory README, and the individual patch page. Follow their references for application order, dependencies, caveats, and existing evidence. Check those notes against the actual source, upstream/submodule pin, and current tree before acting. Documentation does not prove successful verification or grant permission to act.

When adding, removing, moving, or retargeting any tracked `patches/**/*.patch`, or changing its application route, update the corresponding patch page and affected directory summaries and indexes under `docs/patches/` in the same PR. Include newly tracked patch directories and remove stale generated pages.

Distinguish source metadata, configured application, successful application, build, and runtime evidence. Cite the exact commit and relevant script or manifest for each verified claim. Record unknown subjects, provenance, and test results as unknown; do not infer activation from file presence or copy patch bodies into documentation.

Run `python3 docs/patches/generate_catalog.py --baseline <source-commit> --check` after regenerating the catalog. See `docs/patches/README.md` for the pinned source and regeneration instructions.
