#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C CC=gcc
[[ ${DIAGNOSTIC_HOST:-} == github-hosted && $(uname -m) == x86_64 ]]
here=$(cd "$(dirname "$0")" && pwd)
python3 -B "$here/test_check.py" > /dev/null
work=$(mktemp -d "$RUNNER_TEMP/dav1d.XXXXXXXX")
old=b546257f770768b2c88258c533da38b91a06f737
new=6c7bee685677fd997a431302be4fea8ea4017606
ff=9047fa1b084f76b1b4d065af2d743df1b40dfb56
cd "$GITHUB_WORKSPACE"
git ls-tree HEAD dav1d ffmpeg
[[ $(git rev-parse HEAD:dav1d) == "$old" && $(git rev-parse HEAD:ffmpeg) == "$ff" ]]
git rev-parse HEAD
cd "$work"
gcc --version
meson --version
nasm -v
dpkg-query -W gcc binutils libc6-dev meson ninja-build nasm pkg-config
for bits in 8 10; do
    base64 -d "$here/$bits.mkv.gz.b64" | gzip -dc > "$bits.mkv"
done
sha256sum --strict -c "$here/inputs.sha256"
cat "$here/inputs.sha256" "$here/sources.sha256"
for id in "$old" "$new" "$ff"; do
    repo=videolan/dav1d
    if [[ $id == "$ff" ]]; then repo=FFmpeg/FFmpeg; fi
    curl --fail --silent --show-error --retry 3 "https://codeload.github.com/$repo/tar.gz/$id" -o "$id.tar.gz"
done
sha256sum --strict -c "$here/sources.sha256"
for id in "$old" "$new" "$ff"; do
    mkdir "$id"
    tar -xzf "$id.tar.gz" -C "$id" --strip-components=1
done
for id in "$old" "$new"; do
    meson setup "build-$id" "$id" --prefix="$work/$id-out" --libdir=lib \
        --buildtype=release --default-library=shared -Denable_tools=false -Denable_tests=false
    ninja -C "build-$id" -j2 install
    PKG_CONFIG_LIBDIR="$work/$id-out/lib/pkgconfig" pkg-config --modversion dav1d
    sha256sum "$id-out/lib/libdav1d.so.7"
done
if cmp -s "$old-out/lib/libdav1d.so.7" "$new-out/lib/libdav1d.so.7"; then
    echo 'identical decoder binaries' >&2
    exit 1
fi

# Compile once against the baseline headers. Swap only the runtime decoder.
(
    cd "$ff"
    export PKG_CONFIG_LIBDIR="$work/$old-out/lib/pkgconfig"
    export LD_LIBRARY_PATH="$work/$old-out/lib"
    ./configure --prefix="$work/common" --disable-autodetect --disable-everything \
        --disable-doc --disable-debug --disable-network --disable-ffprobe --disable-ffplay \
        --disable-inline-asm --enable-shared --disable-static --enable-libdav1d \
        --enable-protocol=file --enable-demuxer=matroska --enable-parser=av1 \
        --enable-decoder=libdav1d,pcm_s16le --enable-encoder=rawvideo,pcm_s16le \
        --enable-muxer=framehash,pcm_s16le --enable-filter=aresample,scale
    make -s -j2 > "$work/build.log" || { tail -60 "$work/build.log"; exit 1; }
    make -s install > "$work/install.log"
)
sha256sum common/bin/ffmpeg common/lib/libavcodec.so.62 common/lib/libavformat.so.62
for id in "$old" "$new"; do
    for bits in 8 10; do
        sha256sum --strict -c "$here/inputs.sha256"
        fmt=yuv420p
        if [[ $bits == 10 ]]; then fmt=yuv420p10le; fi
        stem="$id-$bits"
        timeout 30s env LD_LIBRARY_PATH="$work/common/lib:$work/$id-out/lib" LD_DEBUG=libs,bindings \
            LD_DEBUG_OUTPUT="$work/$stem.loader" "$work/common/bin/ffmpeg" \
            -nostdin -hide_banner -loglevel verbose -xerror -err_detect explode \
            -c:v libdav1d -threads:v 1 -i "$bits.mkv" \
            -map 0:v:0 -fps_mode passthrough -enc_time_base:v 1:10 -c:v rawvideo \
            -threads:v 1 -pix_fmt "+$fmt" -f framehash -hash sha256 "$stem.frames" \
            -map 0:a:0 -c:a pcm_s16le -f s16le "$stem.pcm" 2>"$stem.log" ||
            { cat "$stem.log" >&2; exit 1; }
        cat "$stem.log" "$stem.frames"
        python3 "$here/check.py" "$id" "$bits"
    done
done
for bits in 8 10; do
    cmp "$old-$bits.frames" "$new-$bits.frames"
    cmp "$old-$bits.pcm" "$new-$bits.pcm"
done
echo 'PASS standalone Linux x86_64 AV1 8/10 + PCM only. Proton/Wine, H.264 and RTSP untested.'
