"""Independent oracle for twelve lossless YUV frames and 1.2 seconds of PCM."""
from pathlib import Path
from struct import pack


def frames(bits):
    for t in range(12):
        values = []
        for plane, side in enumerate((64, 32, 32)):
            for y in range(side):
                for x in range(side):
                    level = 24 + (x // 8 * 13 + y // 8 * 19 + 7 * t + 31 * plane) % 200
                    values.append(level if bits == 8 else 4 * level + ((x // 8 + t) % 4))
        yield bytes(values) if bits == 8 else pack("<6144H", *values)


def pcm():
    return pack("<20h", *([6000] * 10 + [-6000] * 10)) * 480


if __name__ == "__main__":
    Path("tone.pcm").write_bytes(pcm())
    for depth in (8, 10):
        Path(f"{depth}.yuv").write_bytes(b"".join(frames(depth)))
