#!/usr/bin/env bash
# Maintainer only. Run in a scratch directory with vectors.py, never in CI.
set -eu -o pipefail
python3 vectors.py
for depth in 8 10; do
    fmt=yuv420p
    if [[ $depth == 10 ]]; then fmt=yuv420p10le; fi
    ffmpeg -v error -f rawvideo -pixel_format "$fmt" -video_size 64x64 -framerate 10 -i "$depth.yuv" \
        -f s16le -ar 8000 -ac 1 -i tone.pcm -map 0:v -map 1:a -c:a copy \
        -c:v libaom-av1 -threads 1 -cpu-used 6 -crf 0 -b:v 0 -aom-params lossless=1 \
        -fflags +bitexact -flags:v +bitexact -f matroska -y "$depth.mkv"
    gzip -nc "$depth.mkv" | base64 > "$depth.mkv.gz.b64"
done
sha256sum 8.mkv 10.mkv > inputs.sha256
