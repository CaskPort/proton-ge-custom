#!/usr/bin/env python3

# usage: default_pfx.py path/to/default_pfx_dir path/to/dist

"Helper module for building the default prefix"

import os
import subprocess
import re
import selectors
import time

def file_is_wine_builtin_dll(path):
    if not os.path.exists(path):
        return False
    try:
        sfile = open(path, "rb")
        sfile.seek(0x40)
        tag = sfile.read(20)
        return tag.startswith((b"Wine placeholder DLL", b"Wine builtin DLL"))
    except IOError:
        return False

def little_endian_bytes_to_uint(b):
    result = 0
    multiplier = 1
    for i in b:
        result += i * multiplier
        multiplier <<= 8
    return result

def dll_bitness(path):
    if not os.path.exists(path):
        return 0
    try:
        sfile = open(path, "rb")
        sfile.seek(0x3c)
        ntheader_ofs = little_endian_bytes_to_uint(sfile.read(4))
        sfile.seek(0x18 + ntheader_ofs)
        magic = sfile.read(2)
        if magic == bytes((11, 1)):
            return 32
        if magic == bytes((11, 2)):
            return 64
        return 0
    except IOError:
        return 0

def make_relative_symlink(target, linkname):
    target = os.path.abspath(target)
    linkname = os.path.abspath(linkname)
    rel = os.path.relpath(target, os.path.dirname(linkname))
    os.symlink(rel, linkname)

def setup_dll_symlinks(default_pfx_dir, dist_dir, arm64):
    skip_dlls = [ 'amd_ags_x64.dll', 'comctl32.dll', 'comctl32_v6.dll' ]
    for walk_dir, dirs, files in os.walk(default_pfx_dir):
        for file_ in files:
            filename = os.path.join(walk_dir, file_)
            if file_ in skip_dlls:
                continue
            if os.path.isfile(filename) and file_is_wine_builtin_dll(filename):
                bitness = dll_bitness(filename)
                if bitness == 32:
                    libdir = os.path.join(dist_dir, 'lib/wine/i386-windows')
                elif bitness == 64:
                    libdir = os.path.join(dist_dir, f'lib/wine/{"aarch64" if arm64 else "x86_64"}-windows')
                else:
                    continue
                if os.path.exists(os.path.join(libdir, file_)):
                    target = os.path.join(libdir, file_)
                else:
                    continue
                os.unlink(filename)
                make_relative_symlink(target, filename)

KEY_RE = re.compile(r'\[(.+)\] ([0-9]+)')
VALUE_RE = re.compile(r'"(.*)"="(.+)"')

def filter_registry(filename):
    """Remove registry values that contain a fully qualified path
    inside some well-known registry keys. These paths are devised on
    the build machine and it makes no sense to distribute them. Plus,
    they are known to cause bugs. Also remove the template's SQM machine
    identifier so wineboot generates a separate one in each new prefix."""

    FILTER_KEYS = [
        r'Software\\Microsoft\\Windows\\CurrentVersion\\Fonts',
        r'Software\\Microsoft\\Windows NT\\CurrentVersion\\Fonts',
        r'Software\\Wine\\Fonts\\External Fonts',
    ]

    filtering = False
    filtering_sqm = False
    with open(filename) as fin:
        with open(filename + '.tmp', 'w') as fout:
            for line in fin:
                line = line.strip()

                match = KEY_RE.match(line)
                if match is not None:
                    fout.write(line + '\n')
                    filtering = match.group(1) in FILTER_KEYS
                    filtering_sqm = match.group(1) == r'Software\\Microsoft\\SQMClient'
                    continue

                match = VALUE_RE.match(line)
                if match is not None:
                    if filtering_sqm and match.group(1) == 'MachineId':
                        continue
                    if not filtering or match.group(2)[1:2] != ':':
                        fout.write(line + '\n')
                    continue

                fout.write(line + '\n')

    os.rename(filename + '.tmp', filename)

#steampipe can't handle filenames with colons, so we remove them here
#and restore them in the proton script
def fixup_drive_links(default_pfx_dir):
    for walk_dir, dirs, files in os.walk(os.path.join(default_pfx_dir, "dosdevices")):
        for dir_ in dirs:
            if ":" in dir_:
                os.remove(os.path.join(walk_dir, dir_))

# Diagnostic-only phase witnesses: no dynamic paths or exception text in markers.
# The regular redist code path below remains unchanged.
def diagnostic_phase(name, action, *args, **kwargs):
    print("PROTON_DEFAULT_PFX", name, "begin", flush=True)
    try:
        result = action(*args, **kwargs)
    except subprocess.CalledProcessError as exc:
        print("PROTON_DEFAULT_PFX", name, "failed child-exit", exc.returncode, flush=True)
        raise
    except OSError as exc:
        category = os.path.basename(os.fsdecode(exc.filename)) if exc.filename is not None else ""
        category = category if category in ("wine", "wineserver", "user.reg", "system.reg") else "other"
        print("PROTON_DEFAULT_PFX", name, "failed os-error",
              type(exc).__name__, exc.errno if exc.errno is not None else -1, category, flush=True)
        raise
    except Exception as exc:
        print("PROTON_DEFAULT_PFX", name, "failed python-error", type(exc).__name__, flush=True)
        raise
    print("PROTON_DEFAULT_PFX", name, "ok", flush=True)
    return result


def diagnostic_child(phase, args, *, env, check):
    # Tag merged child stdout/stderr for independent attribution in the
    # redacted excerpt. Preserve its real exit (including a signal).
    # A descendant can inherit the pipe even after the direct child exits.
    # Observe the direct status independently; drain only briefly after exit.
    with subprocess.Popen(args, env=env, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT) as child:
        fd = child.stdout.fileno()
        os.set_blocking(fd, False)
        pending = b""
        eof = False
        deadline = None
        with selectors.DefaultSelector() as selector:
            selector.register(fd, selectors.EVENT_READ)
            while True:
                rc = child.poll()
                if rc is not None and deadline is None:
                    print("PROTON_DEFAULT_PFX", phase, "direct-exit", rc, flush=True)
                    deadline = time.monotonic() + 2.0
                if deadline is not None and (eof or time.monotonic() >= deadline):
                    break
                if eof:
                    time.sleep(0.05)
                    continue
                for key, event in selector.select(timeout=0.05):
                    try:
                        chunk = os.read(fd, 4096)
                    except BlockingIOError:
                        continue
                    if not chunk:
                        eof = True
                        selector.unregister(fd)
                        continue
                    pending += chunk
                    while b"\n" in pending or len(pending) >= 4096:
                        end = pending.find(b"\n", 0, 4096)
                        end = end + 1 if end >= 0 else 4096
                        line, pending = pending[:end], pending[end:]
                        print("PROTON_DEFAULT_PFX_CHILD", phase,
                              line.decode("utf-8", errors="replace").rstrip("\r\n"), flush=True)
        if pending:
            print("PROTON_DEFAULT_PFX_CHILD", phase,
                  pending.decode("utf-8", errors="replace").rstrip("\r\n"), flush=True)
        print("PROTON_DEFAULT_PFX", phase, "pipe-drain",
              "eof" if eof else "deadline", flush=True)
        rc = child.wait()
    if check and rc:
        raise subprocess.CalledProcessError(rc, args)
    return subprocess.CompletedProcess(args, rc)


def diagnostic_registry_state(default_pfx_dir, name):
    # Expose only existence/type, never the contents or build-machine paths.
    for registry in ("user.reg", "system.reg"):
        path = os.path.join(default_pfx_dir, registry)
        state = "file" if os.path.isfile(path) else "other" if os.path.lexists(path) else "absent"
        print("PROTON_DEFAULT_PFX", name, registry, state, flush=True)


def make_default_pfx_diagnostic(default_pfx_dir, dist_dir, arm64, bin_dir, local_env, runtime_args):
    diagnostic_phase("wineboot", diagnostic_child, "wineboot",
                     runtime_args + [os.path.join(bin_dir, "wine"), "wineboot"],
                     env=local_env, check=True)
    diagnostic_registry_state(default_pfx_dir, "after-wineboot")
    diagnostic_phase("wineserver-wait", diagnostic_child, "wineserver-wait",
                     runtime_args + [os.path.join(bin_dir, "wineserver"), "-w"],
                     env=local_env, check=True)
    diagnostic_registry_state(default_pfx_dir, "after-wineserver")
    diagnostic_phase("dll-symlinks", setup_dll_symlinks, default_pfx_dir, dist_dir, arm64)
    diagnostic_phase("drive-links", fixup_drive_links, default_pfx_dir)
    diagnostic_phase("user-registry", filter_registry, os.path.join(default_pfx_dir, "user.reg"))
    diagnostic_phase("system-registry", filter_registry, os.path.join(default_pfx_dir, "system.reg"))


def make_default_pfx(default_pfx_dir, dist_dir, arm64):
    local_env = dict(os.environ)
    libdir = dist_dir + '/lib/'

    if arm64:
        system_libdir = ["/usr/aarch64-linux-gnu/lib"]
        libdirs = [libdir + "aarch64-linux-gnu", libdir + "x86_64-linux-gnu", libdir + "i386-linux-gnu"]
    else:
        system_libdir = []
        libdirs = [libdir + "x86_64-linux-gnu", libdir + "i386-linux-gnu"]
    ld_path = ':'.join(libdirs + system_libdir)
    local_env["LD_LIBRARY_PATH"] = ld_path
    local_env["WINEPREFIX"] = default_pfx_dir
    local_env["WINEDEBUG"] = "-all"
    local_env["WINEDLLPATH"] = libdir + "vkd3d"
    runtime_args = []


    bin_dir = os.path.join(dist_dir, 'bin-arm64' if arm64 else 'bin')
    if os.environ.get("PROTON_DEFAULT_PFX_DIAGNOSTIC") == "1":
        make_default_pfx_diagnostic(default_pfx_dir, dist_dir, arm64, bin_dir, local_env, runtime_args)
        return
    subprocess.run(runtime_args + ["/bin/bash", "-c",
        os.path.join(bin_dir, 'wine') + " wineboot && " +
        os.path.join(bin_dir, 'wineserver') + " -w"],

        env=local_env, check=True)
    setup_dll_symlinks(default_pfx_dir, dist_dir, arm64)
    fixup_drive_links(default_pfx_dir)

    filter_registry(os.path.join(default_pfx_dir, 'user.reg'))
    filter_registry(os.path.join(default_pfx_dir, 'system.reg'))

if __name__ == '__main__':
    import sys
    make_default_pfx(sys.argv[1], sys.argv[2], int(sys.argv[3]) == 1)
