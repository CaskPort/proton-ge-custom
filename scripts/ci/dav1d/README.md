# Standalone decoder comparison

GitHub-hosted Ubuntu 24.04 x86-64 job only. Before default-branch
registration, open or reopen a same-repo PR from test/dav1d-av1-ab
touching these diagnostic files. No push or synchronize trigger.
Manual dispatch is available once registered. Based on CaskPort
5fb10f6e657045ca5b59b74c395860d6f1b9098f. The checkout must retain its
dav1d 1.5.3 and FFmpeg n8.1 gitlinks. Both decoder trees and FFmpeg are
downloaded by exact commit and checked against sources.sha256 before use.
A changed archive fails closed and requires source review. Build tools are
shared within one job and logged. The hosted image can change between runs.

Build a minimal shared FFmpeg once using the old headers. For each input
and each decoder (1.5.3 then 1.5.5), log the library hashes and require
glibc loader evidence from the decoding process for the selected object
and libavcodec bindings. The job log contains all per-frame SHA-256 values,
DTS, PTS, durations and PCM digests. No system ffmpeg is used for decoding.

The two Matroska fixtures contain lossless AV1 YUV420, 64x64 at 10 fps,
and an 8 kHz mono signed 16-bit square wave. Base64 wraps gzip for a text
patch. The committed inputs are used verbatim even if encoders change.
To review their origin, copy regenerate.sh and vectors.py to an empty
directory and run bash regenerate.sh with Debian FFmpeg 7.1.5 and libaom.
The oracle generates original pixels and PCM directly, independently of
either decoder. Do not refresh checksums automatically.

Success covers 1.2 s through EOF in each fixture. No Wine or Proton build,
shipping configure flags, other CPUs, live playback, H.264, RTSP, seeking,
audio device output, or performance claims. No product submodule changes.
