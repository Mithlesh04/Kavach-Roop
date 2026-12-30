# Copyright (c) 2026 Mithlesh and the Kavach contributors
# SPDX-License-Identifier: Apache-2.0 OR MIT
# https://kavachlang.com | https://github.com/Mithlesh04/kavach
#
# Writes tests/media/video/assets/two-seconds.mp4 by hand, so its bytes are
# the same on every machine: H.264 (Baseline, every macroblock raw, I_PCM),
# 64 x 64 at 5 pictures a second, the first second red and the second blue,
# and an AAC-LC track of silence (48,000 a second, mono). Needs no tools.
import struct
from pathlib import Path

W, H, FPS, FRAMES = 64, 64, 5, 10
SILENT_AAC = bytes([0x01, 0x40, 0x20, 0x07])  # one packet of silence (Kavach spec 14.27)
AAC_CONFIG = bytes([0x11, 0x88])               # AAC-LC, 48,000, mono
AAC_PACKETS = 94                               # 94 x 1,024 frames: just over 2 s


class Bits:
    def __init__(self):
        self.bits = []

    def u(self, n, v):
        self.bits += [(v >> (n - 1 - i)) & 1 for i in range(n)]

    def ue(self, v):
        v += 1
        n = v.bit_length()
        self.u(n - 1, 0)
        self.u(n, v)

    def se(self, v):
        self.ue(2 * v - 1 if v > 0 else -2 * v)

    def align(self):
        while len(self.bits) % 8:
            self.bits.append(0)

    def trailing(self):
        self.bits.append(1)
        self.align()

    def bytes(self):
        return bytes(int("".join(map(str, self.bits[i:i + 8])), 2) for i in range(0, len(self.bits), 8))


def nal(kind, payload):
    out, zeros = bytearray([kind]), 0
    for b in payload:
        if zeros >= 2 and b <= 3:
            out.append(3)
            zeros = 0
        out.append(b)
        zeros = zeros + 1 if b == 0 else 0
    return bytes(out)


def sps():
    b = Bits()
    b.u(8, 66); b.u(8, 0xC0); b.u(8, 30)
    b.ue(0); b.ue(0); b.ue(2); b.ue(1); b.u(1, 0)
    b.ue(W // 16 - 1); b.ue(H // 16 - 1)
    b.u(1, 1); b.u(1, 1); b.u(1, 0); b.u(1, 1)
    # VUI: only bitstream_restriction, saying no picture waits for a later one,
    # so a decoder gives each picture at once.
    b.u(1, 0); b.u(1, 0); b.u(1, 0); b.u(1, 0); b.u(1, 0); b.u(1, 0); b.u(1, 0); b.u(1, 0)
    b.u(1, 1); b.u(1, 1); b.ue(0); b.ue(0); b.ue(16); b.ue(16); b.ue(0); b.ue(1)
    b.trailing()
    return nal(0x67, b.bytes())


def pps():
    b = Bits()
    b.ue(0); b.ue(0); b.u(1, 0); b.u(1, 0); b.ue(0); b.ue(0); b.ue(0)
    b.u(1, 0); b.u(2, 0); b.se(0); b.se(0); b.se(0)
    b.u(1, 1); b.u(1, 0); b.u(1, 0)
    b.trailing()
    return nal(0x68, b.bytes())


def ycbcr(r, g, b):
    """BT.709, limited range, from sRGB 0..255."""
    r, g, b = r / 255, g / 255, b / 255
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return round(16 + 219 * y), round(128 + 224 * (b - y) / 1.8556), round(128 + 224 * (r - y) / 1.5748)


def picture(i, colour):
    y, cb, cr = ycbcr(*colour)
    b = Bits()
    b.ue(0); b.ue(7); b.ue(0); b.u(4, 0); b.ue(i % 2)
    b.u(1, 0); b.u(1, 0); b.se(0); b.ue(1)
    for _ in range((W // 16) * (H // 16)):
        b.ue(25)
        b.align()
        for v in [y] * 256 + [cb] * 64 + [cr] * 64:
            b.u(8, v)
    b.trailing()
    return nal(0x65, b.bytes())


def box(kind, *parts):
    body = b"".join(parts)
    return struct.pack(">I", 8 + len(body)) + kind + body


def full(kind, version, flags, *parts):
    return box(kind, struct.pack(">I", (version << 24) | flags), *parts)


MATRIX = struct.pack(">9I", 0x10000, 0, 0, 0, 0x10000, 0, 0, 0, 0x40000000)


def descriptor(tag, body):
    return bytes([tag, len(body)]) + body


def track(tid, kind, scale, length_ms, entry, sizes, deltas, keys, offset, width=0, height=0):
    tkhd = full(b"tkhd", 0, 3, struct.pack(">IIIII", 0, 0, tid, 0, length_ms), bytes(8),
                struct.pack(">hhhH", 0, 0, 0x100 if kind == b"soun" else 0, 0), MATRIX,
                struct.pack(">II", width << 16, height << 16))
    head = b"vmhd" if kind == b"vide" else b"smhd"
    media_head = full(head, 0, 1, bytes(8)) if kind == b"vide" else full(head, 0, 0, bytes(4))
    stts = full(b"stts", 0, 0, struct.pack(">I", len(deltas)), b"".join(struct.pack(">II", n, d) for n, d in deltas))
    stsc = full(b"stsc", 0, 0, struct.pack(">IIII", 1, 1, len(sizes), 1))
    stsz = full(b"stsz", 0, 0, struct.pack(">II", 0, len(sizes)), b"".join(struct.pack(">I", s) for s in sizes))
    stco = full(b"stco", 0, 0, struct.pack(">II", 1, offset))
    tables = [full(b"stsd", 0, 0, struct.pack(">I", 1), entry), stts]
    if keys is not None:
        tables.append(full(b"stss", 0, 0, struct.pack(">I", len(keys)), b"".join(struct.pack(">I", k) for k in keys)))
    stbl = box(b"stbl", *tables, stsc, stsz, stco)
    dinf = box(b"dinf", full(b"dref", 0, 0, struct.pack(">I", 1), full(b"url ", 0, 1)))
    mdhd = full(b"mdhd", 0, 0, struct.pack(">IIII", 0, 0, scale, length_ms * scale // 1000), struct.pack(">HH", 0x55C4, 0))
    hdlr = full(b"hdlr", 0, 0, bytes(4), kind, bytes(12), b"Roop\x00")
    return box(b"trak", tkhd, box(b"mdia", mdhd, hdlr, box(b"minf", media_head, dinf, stbl)))


def mp4():
    s, p = sps(), pps()
    colours = [(255, 0, 0)] * (FRAMES // 2) + [(0, 0, 255)] * (FRAMES // 2)
    frames = [struct.pack(">I", len(n)) + n for n in (picture(i, c) for i, c in enumerate(colours))]
    sounds = [SILENT_AAC] * AAC_PACKETS
    avcc = box(b"avcC", bytes([1, 66, 0xC0, 30, 0xFF, 0xE1]), struct.pack(">H", len(s)), s, bytes([1]), struct.pack(">H", len(p)), p)
    avc1 = box(b"avc1", bytes(6), struct.pack(">H", 1), bytes(16), struct.pack(">HHII", W, H, 0x480000, 0x480000),
               bytes(4), struct.pack(">H", 1), bytes(32), struct.pack(">Hh", 24, -1), avcc)
    es = descriptor(3, struct.pack(">HB", 2, 0) + descriptor(4, bytes([0x40, 0x15]) + bytes(3) + struct.pack(">II", 0, 0) + descriptor(5, AAC_CONFIG)) + descriptor(6, bytes([2])))
    mp4a = box(b"mp4a", bytes(6), struct.pack(">H", 1), bytes(8), struct.pack(">HHHHI", 1, 16, 0, 0, 48000 << 16), full(b"esds", 0, 0, es))
    ftyp = box(b"ftyp", b"isom", struct.pack(">I", 0x200), b"isomiso2avc1mp41")
    length = 1000 * FRAMES // FPS

    def moov(video_at, sound_at):
        mvhd = full(b"mvhd", 0, 0, struct.pack(">IIII", 0, 0, 1000, length), struct.pack(">IH", 0x10000, 0x100), bytes(10), MATRIX, bytes(24), struct.pack(">I", 3))
        v = track(1, b"vide", 1000, length, avc1, [len(f) for f in frames], [(FRAMES, 1000 // FPS)], [1, 1 + FRAMES // 2], video_at, W, H)
        a = track(2, b"soun", 48000, length, mp4a, [len(x) for x in sounds], [(AAC_PACKETS, 1024)], None, sound_at)
        return box(b"moov", mvhd, v, a)

    # Each track's samples sit together in mdat, the pictures first.
    size = len(moov(0, 0))
    video_at = len(ftyp) + size + 8
    sound_at = video_at + sum(len(f) for f in frames)
    return ftyp + moov(video_at, sound_at) + box(b"mdat", *frames, *sounds)


def main():
    root = Path(__file__).resolve().parent.parent
    out = root / "tests" / "media" / "video" / "assets"
    out.mkdir(parents=True, exist_ok=True)
    (out / "two-seconds.mp4").write_bytes(mp4())


if __name__ == "__main__":
    main()
