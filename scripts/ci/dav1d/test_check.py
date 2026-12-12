"""Synthetic checker tests. No media decoder or loader is executed."""
import hashlib
from pathlib import Path
import unittest

from check import verify_frames, verify_loader
from vectors import frames, pcm


class Checks(unittest.TestCase):
    def test_frames(self):
        headers = ["#tb 0: 1/10", "#dimensions 0: 64x64", "#codec_id 0: rawvideo",
                   "#hash: SHA256", "#media_type 0: video"]
        for bits in (8, 10):
            rows = [f"0,{t},{t},1,{len(raw)}," + hashlib.sha256(raw).hexdigest()
                    for t, raw in enumerate(frames(bits))]
            data = "\n".join(headers + rows)
            verify_frames(data, bits, pcm())
            for bad in (data.replace(rows[0] + "\n", ""), data + "\n" + rows[-1],
                        data.replace("0,2,2,", "0,2,1,"), data[:-2] + "zz",
                        data.replace("1/10", "1/25"), ""):
                with self.assertRaises(ValueError):
                    verify_frames(bad, bits, pcm())
            for bad_audio in (bytes(19200), b"", pcm()[:-2], pcm()[::-1]):
                with self.assertRaises(ValueError):
                    verify_frames(data, bits, bad_audio)

    def test_loader(self):
        codec = "/w/common/lib/libavcodec.so.62"
        dav = "/w/old-out/lib/libdav1d.so.7"
        trace = f"calling init: {dav}\ncalling init: {codec}\ncalling init: /w/common/lib/libavformat.so.62\n"
        for name in ("dav1d_open", "dav1d_get_picture"):
            trace += f"binding file {codec} [0] to {dav} [0]: normal symbol `{name}'\n"
        verify_loader(trace, Path("/w"), "old")
        for bad in (trace.replace("old-out", "new-out"), trace.replace("dav1d_open", "missing"),
                    trace + "calling init: /usr/lib/libdav1d.so.7\n"):
            with self.assertRaises(ValueError):
                verify_loader(bad, Path("/w"), "old")


if __name__ == "__main__":
    unittest.main()
