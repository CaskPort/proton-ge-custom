#!/usr/bin/env python3
"""Diagnostic-only archive of generated public runtime files, NOT a release/prefix."""
import argparse
import hashlib
import json
import os
import posixpath
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import tarfile

TOP = {"bin", "bin-arm64", "lib"}
SHARE = {"wine", "fonts", "X11", "openxr", "media", "xalia", "espeak-ng-data",
         "libtashkeel_model.ort", "fex-emu", "locale", "vulkan", "alsa",
         "gstreamer-1.0", "glvnd", "libdrm", "fontconfig"}
EXCLUDED = {"default_pfx", "default_pfx_arm64", "drive_c", "dosdevices", "pfx",
            ".git", ".ssh", ".gnupg", ".config", ".cache", "home", "users",
            "credentials", "credential", "secrets", "auth.json", "config.json.tmp",
            "id_rsa", "id_ed25519", ".netrc", "user.reg", "system.reg", "userdef.reg"}
SENSITIVE = re.compile(r"(?:^|[._-])(?:credential|secret|password|passwd|token|private[-_]?key)(?:$|[._-])", re.I)


def allowed(rel):
    parts = rel.parts
    if not parts:
        return False
    if any(part.lower() in EXCLUDED or SENSITIVE.search(part) or
           part.lower().endswith((".reg", ".log", ".pem", ".key", ".p12", ".pfx")) or
           any(ord(c) < 32 for c in part) for part in parts):
        return False
    return parts[0] in TOP or (parts[0] == "share" and
                               (len(parts) == 1 or parts[1] in SHARE))


def discover(root):
    selected = []
    skipped = 0
    def walk(path):
        nonlocal skipped
        rel = path.relative_to(root)
        if not allowed(rel):
            skipped += 1
            return
        mode = path.lstat().st_mode
        if stat.S_ISLNK(mode):
            target = os.readlink(path)
            if os.path.isabs(target):
                raise ValueError("absolute runtime symlink refused")
            # Lexical archive-relative check as well as source resolution:
            # a relative link must not rely on a path outside the archived
            # files root, even if it happens to return into the source tree.
            lexical = PurePosixPath(posixpath.normpath(str(PurePosixPath(*rel.parts[:-1]) / target)))
            if not allowed(lexical) or lexical.parts[0] == "..":
                raise ValueError("runtime symlink has unsafe archive-relative target")
            # Resolve the final link WITHOUT following it for read or packing;
            # this additionally detects multi-hop escape and link loops.
            resolved = path.resolve(strict=False)
            try:
                target_rel = resolved.relative_to(root)
            except ValueError:
                raise ValueError("escaping runtime symlink refused") from None
            if not allowed(target_rel):
                raise ValueError("runtime symlink targets excluded path")
        elif not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)):
            raise ValueError("non-regular runtime entry refused")
        selected.append(path)
        if stat.S_ISDIR(mode):
            for child in sorted(path.iterdir()):
                walk(child)
    for path in sorted(root.iterdir()):
        walk(path)
    return selected, skipped


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def pack(root, output, provenance):
    root = root.resolve(strict=True)
    assert root.is_dir() and root.name == "files"
    selected, skipped = discover(root)
    # Capture actual launcher evidence even if a missing/malformed binary is
    # the cause: this artifact is explicitly NOT a runnable/full redist claim.
    witnesses = {}
    for name in ("wine", "wineserver"):
        p = root / "bin" / name
        if p not in selected or not p.is_file():
            witnesses[name] = {"state": "absent-or-not-file"}
            continue
        with p.open("rb") as f:
            magic = f.read(4)
        witnesses[name] = {"state": "file", "executable": bool(p.stat().st_mode & 0o111),
                           "format": "ELF" if magic == b"\x7fELF" else
                                     "script" if magic.startswith(b"#!") else "other",
                           "sha256": sha256(p)}
    if not selected or not (root / "bin").is_dir() or not (root / "lib").is_dir():
        raise ValueError("no generated executable/runtime tree")
    output.mkdir(parents=True, exist_ok=False)
    archive = output / "proton18-preprefix-runtime.tar.gz"
    partial = archive.with_suffix(".partial")
    bytes_regular = 0
    count_regular = 0
    count_symlink = 0
    try:
        with tarfile.open(partial, "w:gz", compresslevel=1, dereference=False) as tar:
            for path in selected:
                rel = path.relative_to(root)
                name = str(PurePosixPath("files", *rel.parts))
                info = tar.gettarinfo(str(path), arcname=name)
                # Reset hosted-runner uid/gid names, retaining actual modes.
                info.uid = info.gid = 0
                info.uname = info.gname = ""
                info.mode &= 0o777
                if info.isreg():
                    with path.open("rb") as f:
                        tar.addfile(info, f)
                    bytes_regular += info.size
                    count_regular += 1
                else:
                    if info.issym():
                        count_symlink += 1
                    if info.islnk() and not info.linkname.startswith("files/"):
                        raise ValueError("unexpected archive hardlink")
                    tar.addfile(info)
        # Independent archive member validation. No extraction or symlink
        # dereference occurs here. Every path must remain under files/.
        with tarfile.open(partial, "r:gz") as tar:
            members = set()
            for info in tar:
                name = PurePosixPath(info.name)
                if not name.parts or name.parts[0] != "files" or not allowed(PurePosixPath(*name.parts[1:])):
                    raise ValueError("unexpected archive member")
                if info.name in members:
                    raise ValueError("duplicate archive member")
                members.add(info.name)
                if not (info.isdir() or info.isreg() or info.issym() or info.islnk()):
                    raise ValueError("unsupported archive member")
            if len(members) != len(selected):
                raise ValueError("archive member count mismatch")
        digest = sha256(partial)
        partial.rename(archive)
        manifest = dict(provenance, status="UNVERIFIED_PRE_PREFIX_RUNTIME_ONLY",
                        excluded_prefix=True, not_a_release=True, wineboot_exit=1,
                        archive=archive.name, archive_sha256=digest, archive_size=archive.stat().st_size,
                        members=len(selected), regular_members=count_regular,
                        symlink_members=count_symlink, source_regular_bytes=bytes_regular,
                        skipped_path_roots=skipped, executables=witnesses)
        (output/"provenance.json").write_text(json.dumps(manifest, sort_keys=True, indent=2)+"\n")
    except BaseException:
        partial.unlink(missing_ok=True)
        archive.unlink(missing_ok=True)
        raise


def git(workspace, *args):
    return subprocess.check_output(["git", "-C", str(workspace), *args], text=True).strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workspace", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("excerpt", type=Path)
    args = parser.parse_args()
    env = os.environ
    assert (env["GITHUB_REPOSITORY"], env["GITHUB_REF_NAME"], env["GITHUB_EVENT_NAME"],
            env["GITHUB_RUN_ATTEMPT"], env["RUNNER_ENVIRONMENT"]) == (
                 "CaskPort/proton-ge-custom", "dot/diag-proton18-registry-build",
                 "push", "1", "github-hosted")
    workspace = args.workspace.resolve(strict=True)
    assert workspace == Path(env["GITHUB_WORKSPACE"]).resolve(strict=True)
    head = git(workspace, "rev-parse", "HEAD")
    wine = git(workspace, "rev-parse", "HEAD:wine")
    assert head == env["GITHUB_SHA"] and wine == "c58c5af3568aad567ba0c10b72c75976618e33e5"
    # Exact first failure only; never publish arbitrary or incomplete builds.
    evidence = args.excerpt.read_text()
    assert re.search(r"(?m)^\d+: PROTON_DEFAULT_PFX wineboot begin$", evidence)
    assert re.search(r"(?m)^\d+: PROTON_DEFAULT_PFX wineboot failed child-exit 1$", evidence)
    assert "wineserver-wait begin" not in evidence
    root = workspace / "build" / "dist" / "files"
    assert root.resolve(strict=True) == root and root.is_dir()
    pack(root, args.output, dict(repository=env["GITHUB_REPOSITORY"],
         head=head, tree=git(workspace,"rev-parse","HEAD^{tree}"), wine_gitlink=wine,
         run_id=int(env["GITHUB_RUN_ID"]), run_attempt=1,
         run_job=env["GITHUB_JOB"], runner="github-hosted",
         evidence_sha256=sha256(args.excerpt)))


if __name__ == "__main__":
    main()
