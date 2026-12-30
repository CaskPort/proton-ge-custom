#!/usr/bin/env python3
"""Diagnose the exact standard-red artifact without rebuilding or changing Proton."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import resource
import subprocess
import time
import zipfile

RUN = 52010056726
HEAD = "85ce54a2ff74503f4c6f60266374ddef585bd710"
MERGE = "ee00158e6a685e3430ee1f92ce0a4f80d970ee62"
BUILD = "devel-base-20261209-25-gee00158e-dot-fix-proton18-clean-external-build"
REPO_ID = 1389971584
ARCHIVE_SHA512 = "66c08faff328207ba2399748172d515681a3a469fc2dd2d80e5fff513fa30367eb10c35c182d6b5393134ca61cbe549098c4cb188d3826bd0de0c214d96a6e72"
ARCHIVE_BYTES = 590448914
ARTIFACTS = {
    "archive": (17938306599, BUILD + ".tar.gz", 587011420, "cd041a83eb6229a6c1bcc23b1f4644f2baba46126edbb6ad863d3c6b75795af1"),
    "checksum": (17937619820, BUILD + ".sha512sum", 428, "81127a8b4cd1e9525c50792a2c4850b3554903019468aca9f2d50019d821d5d1"),
    "smoke": (17938061932, "smoke-diag-" + BUILD, 489, "0277f776adc303c46c0e5cd2927526420790d7efa3d4cd3c99def163b87a12da"),
    "build_receipt": (17937729292, "proton20-protected-standard-make-1", 2523, "bd84420e56c93325c75f70e632b055aaea22d98470810d1790d20f95dc56c721"),
}
SENTINEL = "PROTON_SMOKE_OK_52010056726_1"
LANES = (
    ("bare-stdout", "cmd", False),
    ("suffix-stdout", "cmd.exe", False),
    ("bare-file", "cmd", True),
    ("suffix-file", "cmd.exe", True),
)


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(path, algorithm):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, algorithm).hexdigest()


def load_helper(name):
    path = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location("proton_helper_" + name.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def validate_metadata(run, jobs, artifacts):
    require(run["id"] == RUN and run["head_sha"] == HEAD and run["head_branch"] == "dot/diag-proton18-registry-build"
            and run["event"] == "push" and run["path"] == ".github/workflows/proton20-protected-standard-make.yml"
            and run["status"] == "completed" and run["conclusion"] == "failure" and run["run_attempt"] == 1
            and run["repository"]["id"] == run["head_repository"]["id"] == REPO_ID, "not exact aggregate-red source run")
    by_id = {job["id"]: job for job in jobs["jobs"]}
    producer, smoke = by_id[160810081996], by_id[160825429764]
    require(producer["conclusion"] == "success" and smoke["conclusion"] == "failure"
            and producer["run_id"] == smoke["run_id"] == RUN and producer["head_sha"] == smoke["head_sha"] == HEAD,
            "producer/smoke job identity")
    def steps(job):
        return {step["name"]: step["conclusion"] for step in job["steps"]}
    require(all(steps(producer).get(n) == "success" for n in (
        "Verify exact merge identity, tree, original version and build name",
        "Establish previously verified official protected Docker version",
        "Verify ordinary positive socket gate under exact SDK",
        "Reproduce standard Make with bounded filtered evidence (one attempt)",
        "Verify actual ordinary redist archive checksum",
        "Upload diagnostic redist archive for exact standard smoke",
        "Upload diagnostic redist checksum",
    )), "producer job steps not verified")
    require(steps(smoke).get("Boot prefix and run trivial PE") == "success"
            and steps(smoke).get("Assert sentinel and prefix") == "failure"
            and steps(smoke).get("Upload smoke diagnostics") == "success", "wrong standard red gate")
    for key, (aid, name, size, sha) in ARTIFACTS.items():
        data = artifacts[key]
        wf = data["workflow_run"]
        require(data["id"] == aid and data["name"] == name and data["size_in_bytes"] == size
                and data["digest"] == "sha256:" + sha and data["expired"] is False
                and wf["id"] == RUN and wf["head_sha"] == HEAD and wf["head_branch"] == run["head_branch"]
                and wf["repository_id"] == wf["head_repository_id"] == REPO_ID, f"wrong {key} artifact metadata")


def small_zip(path, key, allowed):
    _, _, size, sha = ARTIFACTS[key]
    require(path.stat().st_size == size and digest(path, "sha256") == sha, f"wrong {key} bytes")
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        require(len(infos) == len(allowed) and {i.filename for i in infos} == set(allowed)
                and all(not i.is_dir() and i.file_size <= 262144 for i in infos), f"wrong {key} paths")
        return {i.filename: z.read(i) for i in infos}


def product_key_bytes(product, verifier):
    manifest = verifier.inspect_product(product, verifier.LAUNCHER_BLOB)
    for filename in ("cmd.exe", "steam.exe"):
        p = product / "files/share/default_pfx/drive_c/windows/system32" / filename
        require(p.is_file() and p.resolve().is_relative_to(product.resolve()), f"missing {filename}")
        manifest[filename + "_sha256"] = digest(p, "sha256")
        manifest[filename + "_bits"] = verifier.pe_class(p)
        require(manifest[filename + "_bits"] == 64, f"wrong default system32 {filename} ABI")
    return manifest


def verify(downloads, output):
    verifier = load_helper("proton18-redist-verify.py")
    validate_metadata(json.loads((downloads / "run.json").read_text()), json.loads((downloads / "jobs.json").read_text()),
                      {key: json.loads((downloads / (key + ".json")).read_text()) for key in ARTIFACTS})
    old = small_zip(downloads / "smoke.zip", "smoke", ("smoke-stdout.log", "smoke-stderr.log"))
    require(not old["smoke-stdout.log"] and b"fsync: up and running." in old["smoke-stderr.log"],
            "historical original stdout red mismatch")
    receipts = small_zip(downloads / "build_receipt.zip", "build_receipt",
                         ("engine.txt", "environment.json", "archive.json", "make-filtered.json",
                          "quiescence.json", "socket.txt", "stages.json", "status.json"))
    require(json.loads(receipts["archive.json"]) == {"archive_sha512": ARCHIVE_SHA512, "bytes": ARCHIVE_BYTES},
            "historical archive receipt mismatch")
    require(json.loads(receipts["stages.json"]) == dict.fromkeys(("engine", "socket", "restore", "patch", "configure", "make"), "success")
            and json.loads(receipts["status.json"])["make_exit"] == 0
            and json.loads(receipts["status.json"])["collector_exit"] == 0, "historical producer not success")
    output.mkdir(exist_ok=False, parents=True)
    tarname, sumname = BUILD + ".tar.gz", BUILD + ".sha512sum"
    _, _, zsize, zsha = ARTIFACTS["archive"]
    _, _, csize, csha = ARTIFACTS["checksum"]
    archive = verifier.load_member(downloads / "archive.zip", tarname, zsha, zsize, output / tarname, ARCHIVE_BYTES)
    sums = verifier.load_member(downloads / "checksum.zip", sumname, csha, csize, output / sumname, 4096)
    require(sums.read_bytes() == f"{ARCHIVE_SHA512}  {tarname}\n".encode()
            and archive.stat().st_size == ARCHIVE_BYTES and digest(archive, "sha512") == ARCHIVE_SHA512,
            "exact archive inner seal disagreement")
    product, manifest = verifier.extract(archive, output / "product", BUILD)
    manifest.update(product_key_bytes(product, verifier))
    manifest.update({"source_run": RUN, "source_head": HEAD, "source_merge": MERGE,
                     "archive_sha512": ARCHIVE_SHA512, "archive_bytes": ARCHIVE_BYTES,
                     "status": "SEALED_BYTES_NOT_RUNTIME", "historical_stdout_bytes": 0})
    (output / "manifest-receipt.json").write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")


def state(path, root):
    # Don't follow a witness or registry symlink, including aliased parents.
    if not path.exists() and not path.is_symlink():
        return "absent"
    return "regular" if path.is_file() and not path.is_symlink() and path.resolve() == path and path.is_relative_to(root) else "other"


def hives(prefix):
    return {name: state(prefix / name, prefix) for name in ("system.reg", "user.reg")}


def log_receipt(path):
    n = path.stat().st_size
    require(n <= 64 * 1024 * 1024, "log cap exceeded")
    data = path.read_bytes()
    return {"bytes": n, "sha256": hashlib.sha256(data).hexdigest(),
            "token_found": SENTINEL.encode() in data,
            "token_exact_line": SENTINEL.encode() in data.splitlines()}


def marker(path, prefix, expected):
    typ = state(path, prefix)
    if typ != "regular":
        return typ
    if path.stat().st_size > 1024:
        return "wrong"
    return "exact" if path.read_bytes() in (expected + b"\n", expected + b"\r\n") else "wrong"


def classify(rows, direct):
    index = {r["name"]: r for r in rows}
    require(len(index) == len(rows) == len(LANES) and set(index) == {r[0] for r in LANES}, "incomplete matrix")
    original, suffix, bare_file, suffix_file = (index[name] for name, _, _ in LANES)
    ready = {"system.reg": "regular", "user.reg": "regular"}
    controls = all(r["cleanup_ok"] and r["rc"] == 0 and r["hives_after_cleanup"] == ready for r in rows)
    direct_ok = direct.get("ran") is True and direct["rc"] == 0 and direct["cleanup_ok"] and direct["file_before_cleanup"] == "exact" and direct["hives_after_cleanup"] == ready
    if not controls or not direct_ok:
        verdict = "INCOMPLETE_OR_CONTROL_FAILURE"
    elif original["stdout_at_return"]["token_found"]:
        verdict = "ORIGINAL_RED_NOT_REPRODUCED"
    elif suffix["stdout_at_return"]["token_exact_line"] and suffix_file["file_before_cleanup"] == "exact":
        verdict = "SUFFIX_STDOUT_DISCRIMINATED_BARE_FILE_EXACT" if bare_file["file_before_cleanup"] == "exact" else "SUFFIX_STDOUT_DISCRIMINATED_BARE_FILE_UNPROVEN"
    elif suffix_file["file_before_cleanup"] == "exact":
        verdict = "SUFFIX_FILE_EXECUTION_PROVEN_STDOUT_UNRESOLVED"
    else:
        verdict = "STDOUT_AND_SHELL_CHILD_EXECUTION_UNRESOLVED"
    return {"diagnostic_verdict": verdict, "original_standard_pass_claimed": False, "product_fix_claimed": False,
            "all_registry_and_cleanup_controls": controls, "direct_control_pass": direct_ok}


def execute(product, work, probe):
    require(os.getuid() != 0 and work.resolve() == work and product.resolve() == product, "unsafe runtime root")
    verifier = load_helper("proton18-redist-verify.py")
    quiescence = Path(__file__).with_name("proton18-replay-unpack.py")
    runtime = product / "files"
    work.mkdir(exist_ok=False, parents=True)
    outcomes = []
    direct = {"ran": False, "reason": "prefix unavailable"}

    def run_lane(lane, exe, file_mode, direct=False):
        prefix = lane / "compat/pfx"
        env = {"PATH": "/usr/bin:/bin", "HOME": str(lane / "home"), "USER": subprocess.check_output(["id", "-un"], text=True).strip(),
               "STEAM_COMPAT_DATA_PATH": str(lane / "compat"), "STEAM_COMPAT_CLIENT_INSTALL_PATH": str(lane / "steam"),
               "SENTINEL": SENTINEL, "PROTON_LOG": "1"}
        label = "direct" if direct else lane.name
        filename = "proton18-direct.txt" if direct else "proton20-file.txt"
        witness = prefix / "drive_c" / filename
        require(state(witness, prefix) == "absent", "preexisting file witness")
        snapshot = lane / (label + "-proc-before.json")
        subprocess.run(["python3", str(quiescence), "--snapshot-proc", str(snapshot)], check=True)
        expected = (f"PROTON18_PE_BITS=64 TOKEN={SENTINEL}" if direct else SENTINEL).encode()
        payload = [str(probe), SENTINEL, "C:\\" + filename] if direct else [exe, "/c", "echo %SENTINEL%" + (">C:\\" + filename if file_mode else "")]
        argv = ["timeout", "--kill-after=10s", "10m", "xvfb-run", "-a", str(product / "proton"), "runinprefix" if direct else "run", *payload]
        stdout, stderr = lane / (label + "-stdout.raw"), lane / (label + "-stderr.raw")
        row = {"name": label}
        def cap():
            resource.setrlimit(resource.RLIMIT_FSIZE, (64 * 1024 * 1024, 64 * 1024 * 1024))
        try:
            with stdout.open("xb") as out, stderr.open("xb") as err:
                row["rc"] = subprocess.run(argv, cwd=lane, env=env, stdout=out, stderr=err, preexec_fn=cap).returncode
            row["stdout_at_return"] = log_receipt(stdout)
            row["hives_at_return"] = hives(prefix)
            row["file_at_return"] = marker(witness, prefix, expected)
            if file_mode:
                until = time.monotonic() + 10
                while marker(witness, prefix, expected) == "absent" and time.monotonic() < until:
                    time.sleep(0.2)
            row["file_before_cleanup"] = marker(witness, prefix, expected)
        finally:
            clean_env = {"PATH": "/usr/bin:/bin", "HOME": env["HOME"], "WINEPREFIX": str(prefix), "WINEDEBUG": "-all",
                         "LD_LIBRARY_PATH": f"{runtime}/lib/x86_64-linux-gnu:{runtime}/lib/i386-linux-gnu"}
            commands = [("-k", "kill_rc"), ("-w", "wait_rc")]
            for option, key in commands:
                row[key] = subprocess.run(["timeout", "--kill-after=3s", "10s", str(runtime / "bin/wineserver"), option],
                                          env=clean_env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
            q = subprocess.run(["timeout", "--kill-after=3s", "20s", "python3", str(quiescence), "--check-quiescence",
                                str(prefix), str(runtime), str(snapshot)], capture_output=True, text=True)
            row["quiescence"] = q.stdout.strip()
            row["cleanup_ok"] = row["kill_rc"] == row["wait_rc"] == q.returncode == 0
            row["hives_after_cleanup"] = hives(prefix)
            row["file_after_cleanup"] = marker(witness, prefix, expected)
            if stdout.is_file(): row["stdout_after_cleanup"] = log_receipt(stdout)
            if stderr.is_file(): row["stderr_after_cleanup"] = log_receipt(stderr)
            (lane / (label + "-receipt.json")).write_text(json.dumps(row, sort_keys=True, indent=2) + "\n")
        return row

    before = product_key_bytes(product, verifier)
    for name, exe, file_mode in LANES:
        lane = work / name
        lane.mkdir()
        for sub in ("home", "compat", "steam"): (lane / sub).mkdir()
        require(not (lane / "compat/pfx").exists(), "prefix is not fresh")
        row = run_lane(lane, exe, file_mode)
        outcomes.append(row)
        if not row["cleanup_ok"]:
            break  # don't contaminate subsequent independent prefixes
        if name == "suffix-file" and row["hives_after_cleanup"] == {"system.reg": "regular", "user.reg": "regular"}:
            direct = run_lane(lane, "cmd.exe", True, direct=True)
            direct["ran"] = True
    after = product_key_bytes(product, verifier)
    require(before == after, "assembled product key bytes mutated")
    result = classify(outcomes, direct) if len(outcomes) == len(LANES) else {"diagnostic_verdict": "ABORTED_UNQUIESCED"}
    result.update({"rows": outcomes, "direct": direct, "product_key_bytes_unchanged": True,
                   "standard_pass_claimed": False, "source_run": RUN, "archive_sha512": ARCHIVE_SHA512})
    (work / "matrix.json").write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(result["diagnostic_verdict"])
    # This diagnostic never substitutes for the red standard Smoke workflow.
    # Keep its own verdict red until a separately reviewed standard fixture
    # change actually passes official CI.
    return 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(__doc__)
    sub = parser.add_subparsers(dest="verb", required=True)
    v = sub.add_parser("verify")
    v.add_argument("downloads", type=Path); v.add_argument("output", type=Path)
    m = sub.add_parser("matrix")
    m.add_argument("product", type=Path); m.add_argument("work", type=Path); m.add_argument("probe", type=Path)
    args = parser.parse_args()
    if args.verb == "verify": verify(args.downloads, args.output)
    else: raise SystemExit(execute(args.product, args.work, args.probe))
