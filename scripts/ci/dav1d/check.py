"""Fail closed on loader provenance, frame timing, pixels or audio mismatch."""
import hashlib
from pathlib import Path
import re
import sys

from vectors import frames, pcm


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verify_frames(text, bits, sound):
    lines = text.splitlines()
    for header in ("#tb 0: 1/10", "#dimensions 0: 64x64", "#codec_id 0: rawvideo",
                   "#hash: SHA256", "#media_type 0: video"):
        require(lines.count(header) == 1, header)
    rows = [line for line in lines if not line.startswith("#")]
    require(len(rows) == 12, "expected 12 frames")
    for t, (row, raw) in enumerate(zip(rows, frames(bits), strict=True)):
        fields = [s.strip() for s in row.split(",")]
        require(fields[:5] == ["0", str(t), str(t), "1", str(len(raw))], f"timing/size {t}")
        require(fields[5] == hashlib.sha256(raw).hexdigest(), f"pixels {t}")
    require(len(sound) == 19200 and sound == pcm(), "expected 9600 exact non-silent samples")
    print(f"depth={bits} frames=12 pts=0..11 tb=1/10 samples=9600",
          "pcm_sha256=" + hashlib.sha256(sound).hexdigest())


def verify_loader(trace, root, pin):
    codec = root / "common/lib/libavcodec.so.62"
    target = root / f"{pin}-out/lib/libdav1d.so.7"
    loaded = re.findall(r"calling init:\s*(\S+)", trace)
    for lib in (codec, root / "common/lib/libavformat.so.62", target):
        paths = [p for p in loaded if Path(p).name.startswith(lib.name.split(".so")[0] + ".so")]
        require(paths == [str(lib)], f"unexpected load for {lib}: {paths}")
        print("loaded", lib)
    for symbol in ("dav1d_open", "dav1d_get_picture"):
        hits = [line for line in trace.splitlines()
                if "binding file " in line and f"`{symbol}'" in line]
        require(hits and all(f"binding file {codec} [0] to {target} [0]" in line
                             for line in hits), f"missing or wrong binding: {symbol}")
        print(hits[0])


if __name__ == "__main__":
    pin, depth = sys.argv[1:]
    stem = f"{pin}-{depth}"
    root = Path.cwd()
    trace_file, = root.glob(stem + ".loader.*")
    verify_loader(trace_file.read_text(), root, pin)
    verify_frames(Path(stem + ".frames").read_text(), int(depth), Path(stem + ".pcm").read_bytes())
