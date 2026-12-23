"""Evidence for "How ZIP Files Work": a small ZIP maker written from the DEFLATE spec (RFC 1951) and run on made-up files.

deflate() below is my own encoder, not a library call: LZ77 copies (3-258 bytes, up to 32K back) found with hash chains
and lazy matching, then dynamic Huffman codes (package-merge, 15-bit limit), or a stored block when that is smaller.
make_zip() wraps the result in the .zip container. Every file is then opened with tools that are NOT mine (Python's
zipfile/zlib and, if present, `unzip` and Windows `tar`), extracted, and compared byte for byte with the original.

Files (all made here, nothing downloaded): song.txt (lyrics I wrote for this test: three verses-worth, one chorus sung
three times), my own past README files joined together, a made-up practice log (CSV), a synthesised tune as WAV and the
same tune as MP3 (ffmpeg), a computer-made picture as JPEG, and random bytes.

    python zipfiles.py            # writes evidence/measurements.json, evidence/run.log, evidence/song.txt, evidence/song.zip
"""
import heapq
import io
import json
import platform
import shutil
import struct
import subprocess
import sys
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EV = HERE / "evidence"
TMP = HERE / "_work"

VERSE1 = """I found an old guitar behind the kitchen door
Two strings were missing and the case was on the floor
My neighbour said she'd teach me if I came by after four
So I learned a single chord and then I wanted more
"""
CHORUS = """Play it slow, play it slow, let the morning come around
One more time from the beginning till we recognise the sound
Play it slow, play it slow, put your feet back on the ground
Every song you ever loved was a quiet thing they found
"""
VERSE2 = """By June I had a rhythm and a blister on my thumb
A tune about the weather and a tune about my mum
The bus was late on Thursday so I taught the queue to hum
And nobody was hurried and nobody was glum
"""
BRIDGE = """If your fingers lose the pattern, if the metronome runs dry
Leave a space inside the music, let the empty bar go by
"""
SONG = "\n".join([VERSE1, CHORUS, VERSE2, CHORUS, BRIDGE, CHORUS])

# ------------------------------------------------------------------ DEFLATE (RFC 1951)
LEN_BASE = [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131, 163, 195, 227, 258]
LEN_EXTRA = [0] * 8 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [5] * 4 + [0]
DIST_BASE = [1, 2, 3, 4, 5, 7, 9, 13, 17, 25, 33, 49, 65, 97, 129, 193, 257, 385, 513, 769, 1025, 1537, 2049, 3073, 4097, 6145,
             8193, 12289, 16385, 24577]
DIST_EXTRA = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13]
CL_ORDER = [16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15]
LEN_SYM = [0] * 259
for _i, _b in enumerate(LEN_BASE):
    for _l in range(_b, 259):
        LEN_SYM[_l] = _i
LEN_SYM[258] = 28


def dist_sym(d):
    lo, hi = 0, 29
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if DIST_BASE[mid] <= d:
            lo = mid
        else:
            hi = mid - 1
    return lo


def lz77(data, chain=64, window=32768):
    """Tokens: an int (a literal byte) or (length, distance). Hash chains on 3 bytes, one-step lazy matching."""
    n, out, head, prev = len(data), [], {}, [-1] * len(data)

    def best(i):
        if i + 3 > n:
            return 0, 0
        j, bl, bd, k = head.get(data[i:i + 3], -1), 0, 0, chain
        top = min(258, n - i)
        while j >= 0 and i - j <= window and k:
            if bl == 0 or data[j + bl:j + bl + 1] == data[i + bl:i + bl + 1]:
                l = 3
                while l + 16 <= top and data[j + l:j + l + 16] == data[i + l:i + l + 16]:
                    l += 16
                while l < top and data[j + l] == data[i + l]:
                    l += 1
                if l > bl:
                    bl, bd = l, i - j
                    if l == top:
                        break
            j = prev[j]
            k -= 1
        return bl, bd

    def put(i):
        if i + 3 <= n:
            key = data[i:i + 3]
            prev[i] = head.get(key, -1)
            head[key] = i

    i, cur = 0, None
    while i < n:
        bl, bd = cur if cur else best(i)
        cur = None
        put(i)
        if bl >= 3:
            nl, nd = best(i + 1) if bl < 64 else (0, 0)
            if nl > bl:
                out.append(data[i])
                i, cur = i + 1, (nl, nd)
                continue
            out.append((bl, bd))
            for k in range(i + 1, i + bl):
                put(k)
            i += bl
        else:
            out.append(data[i])
            i += 1
    return out


def code_lengths(freq, limit):
    """Optimal length-limited Huffman code lengths (package-merge)."""
    syms = [s for s, f in enumerate(freq) if f]
    L = [0] * len(freq)
    if len(syms) == 1:
        L[syms[0]] = 1
        return L
    base = sorted((freq[s], (s,)) for s in syms)
    pk = []
    for _ in range(limit):
        merged = list(heapq.merge(base, pk))
        pk = [(merged[i][0] + merged[i + 1][0], merged[i][1] + merged[i + 1][1]) for i in range(0, len(merged) - 1, 2)]
        last = merged
    for _, ss in last[:2 * len(syms) - 2]:
        for s in ss:
            L[s] += 1
    return L


def canonical(L):
    """RFC 1951 3.2.2: codes from lengths; bits reversed because Huffman codes are packed most significant bit first."""
    codes, code = {}, 0
    for ln in range(1, max(L) + 1 if max(L) else 1):
        for s, l in enumerate(L):
            if l == ln:
                codes[s] = (int(format(code, f"0{ln}b")[::-1], 2), ln)
                code += 1
        code <<= 1
    return codes


class Bits:
    def __init__(self):
        self.out, self.acc, self.n = bytearray(), 0, 0

    def put(self, v, n):
        self.acc |= v << self.n
        self.n += n
        while self.n >= 8:
            self.out.append(self.acc & 255)
            self.acc >>= 8
            self.n -= 8

    def align(self):
        if self.n:
            self.out.append(self.acc & 255)
            self.acc, self.n = 0, 0

    def bitlen(self):
        return len(self.out) * 8 + self.n


def rle_lengths(seq):
    out, i = [], 0
    while i < len(seq):
        v, j = seq[i], i
        while j < len(seq) and seq[j] == v:
            j += 1
        run = j - i
        if v == 0:
            while run >= 11:
                k = min(run, 138)
                out.append((18, k - 11, 7))
                run -= k
            if run >= 3:
                out.append((17, run - 3, 3))
                run = 0
        else:
            out.append((v, 0, 0))
            run -= 1
            while run >= 3:
                k = min(run, 6)
                out.append((16, k - 3, 2))
                run -= k
        out += [(v, 0, 0)] * run
        i = j
    return out


def dynamic_block(bw, toks, final):
    lf, df = [0] * 286, [0] * 30
    lf[256] = 1
    for t in toks:
        if isinstance(t, int):
            lf[t] += 1
        else:
            lf[257 + LEN_SYM[t[0]]] += 1
            df[dist_sym(t[1])] += 1
    if not any(df):
        df[0] = 1
    LL, DL = code_lengths(lf, 15), code_lengths(df, 15)
    nl = max(257, max(i for i, v in enumerate(LL) if v) + 1)
    nd = max(i for i, v in enumerate(DL) if v) + 1
    rl = rle_lengths(LL[:nl] + DL[:nd])
    cf = [0] * 19
    for s, _, _ in rl:
        cf[s] += 1
    CL = code_lengths(cf, 7)
    nc = max(4, max(i for i, s in enumerate(CL_ORDER) if CL[s]) + 1)
    start = bw.bitlen()
    bw.put(1 if final else 0, 1)
    bw.put(2, 2)
    bw.put(nl - 257, 5)
    bw.put(nd - 1, 5)
    bw.put(nc - 4, 4)
    for s in CL_ORDER[:nc]:
        bw.put(CL[s], 3)
    cc = canonical(CL)
    for s, ex, nb in rl:
        bw.put(*cc[s])
        if nb:
            bw.put(ex, nb)
    header = bw.bitlen() - start
    lc, dc = canonical(LL), canonical(DL)
    for t in toks:
        if isinstance(t, int):
            bw.put(*lc[t])
        else:
            i = LEN_SYM[t[0]]
            bw.put(*lc[257 + i])
            if LEN_EXTRA[i]:
                bw.put(t[0] - LEN_BASE[i], LEN_EXTRA[i])
            j = dist_sym(t[1])
            bw.put(*dc[j])
            if DIST_EXTRA[j]:
                bw.put(t[1] - DIST_BASE[j], DIST_EXTRA[j])
    bw.put(*lc[256])
    cost = lambda t: LL[257 + LEN_SYM[t[0]]] + LEN_EXTRA[LEN_SYM[t[0]]] + DL[dist_sym(t[1])] + DIST_EXTRA[dist_sym(t[1])]
    return dict(copy_bits={t: cost(t) for t in toks if not isinstance(t, int)}, literal_code_lengths={s: LL[s] for s in range(256) if LL[s]}, header_bits=header,
                codes={s: format(int(format(c, f"0{n}b")[::-1], 2), f"0{n}b") for s, (c, n) in lc.items() if s < 256},
                literal_counts={s: lf[s] for s in range(256) if lf[s]})


def deflate(data, block_tokens=20000):
    toks = lz77(data)
    bw, info, stored = Bits(), [], 0
    pos = 0
    chunks = [toks[i:i + block_tokens] for i in range(0, len(toks), block_tokens)] or [[]]
    for ci, ch in enumerate(chunks):
        size = sum(1 if isinstance(t, int) else t[0] for t in ch)
        final = ci == len(chunks) - 1
        trial = Bits()
        d = dynamic_block(trial, ch, final)
        if trial.bitlen() > size * 8 + 40:          # cheaper to store as it is
            stored += 1
            raw = data[pos:pos + size]
            parts = [raw[k:k + 65535] for k in range(0, len(raw), 65535)]
            for pi, p in enumerate(parts):
                bw.put(1 if final and pi == len(parts) - 1 else 0, 1)
                bw.put(0, 2)
                bw.align()
                bw.out += struct.pack("<HH", len(p), len(p) ^ 0xFFFF) + p
        else:
            info.append(dynamic_block(bw, ch, final))
        pos += size
    bw.align()
    return bytes(bw.out), toks, info, stored


def make_zip(entries):
    """entries: [(name, data, deflated)] -> bytes of a .zip (method 8), dated with a fixed DOS time."""
    out, cd = bytearray(), bytearray()
    t, d = 0, ((2026 - 1980) << 9) | (12 << 5) | 23
    for name, data, comp in entries:
        nm, crc, off = name.encode(), zlib.crc32(data), len(out)
        out += struct.pack("<IHHHHHIIIHH", 0x04034B50, 20, 0, 8, t, d, crc, len(comp), len(data), len(nm), 0) + nm + comp
        cd += struct.pack("<IHHHHHHIIIHHHHHII", 0x02014B50, 20, 20, 0, 8, t, d, crc, len(comp), len(data), len(nm), 0, 0, 0, 0, 0, off) + nm
    return bytes(out + cd + struct.pack("<IHHHHIIH", 0x06054B50, 0, 0, len(entries), len(entries), len(cd), len(out), 0))


# ------------------------------------------------------------------ test files
def tune(sr=44100, secs=6.0):
    """An original little tune: plucked melody over held chords, stereo, 16-bit."""
    n = int(sr * secs)
    L, R = np.zeros(n), np.zeros(n)
    mel = [64, 67, 69, 67, 72, 71, 67, 64, 65, 69, 72, 69]
    for i, m in enumerate(mel):
        a = int(i * 0.5 * sr)
        t = np.arange(min(int(1.2 * sr), n - a)) / sr
        f = 440 * 2 ** ((m - 69) / 12)
        s = sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (3 + 2 * h)) / h for h in range(1, 7)) * 0.25
        L[a:a + len(t)] += s * 0.8
        R[a:a + len(t)] += s * 0.55
    for i, ch in enumerate([(48, 55, 64), (45, 52, 60), (53, 57, 60)]):
        a = int(i * 2 * sr)
        t = np.arange(2 * sr) / sr
        env = np.minimum(1, t * 6) * np.minimum(1, (2 - t) * 6)
        for k, m in enumerate(ch):
            s = np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * t + k) * env * 0.09
            L[a:a + len(t)] += s
            R[a:a + len(t)] += s * 0.9
    rng = np.random.default_rng(17)
    x = np.stack([L, R], 1) + rng.normal(0, 0.0004, (n, 2))        # a quiet noise floor, as in a real recording
    return (np.clip(x, -1, 1) * 32767).astype("<i2").tobytes(), sr


def test_files():
    TMP.mkdir(exist_ok=True)
    files = {"song.txt": SONG.encode()}
    docs = sorted(p for p in HERE.parent.parent.glob("week-*/20*/README.md") if "2026-12-23" not in str(p))
    files["readmes.txt"] = "\n".join(p.read_text(encoding="utf-8") for p in docs).encode()
    rng = np.random.default_rng(17)
    inst = ["guitar", "piano", "drums", "voice", "violin"]
    rows = ["date,student,instrument,minutes,finished"]
    for i in range(9000):
        rows.append(f"2026-{1 + (i // 750):02d}-{1 + (i % 28):02d},student{rng.integers(1, 61):03d},{inst[rng.integers(5)]},"
                    f"{int(rng.integers(2, 13)) * 5},{'yes' if rng.random() < 0.8 else 'no'}")
    files["practice-log.csv"] = "\n".join(rows).encode()
    pcm, sr = tune()
    hdr = struct.pack("<4sI4s4sIHHIIHH4sI", b"RIFF", 36 + len(pcm), b"WAVE", b"fmt ", 16, 1, 2, sr, sr * 4, 4, 16, b"data", len(pcm))
    files["tune.wav"] = hdr + pcm
    (TMP / "tune.wav").write_bytes(files["tune.wav"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(TMP / "tune.wav"), "-b:a", "192k", "-map_metadata", "-1", str(TMP / "tune.mp3")],
                   check=True, stdin=subprocess.DEVNULL)
    files["tune.mp3"] = (TMP / "tune.mp3").read_bytes()
    from PIL import Image
    y, x = np.mgrid[0:900, 0:1600] / 900
    img = np.stack([0.5 + 0.5 * np.sin(3 * x + 2 * np.sin(4 * y) + k) * np.cos(2.2 * y - k) for k in (0, 0.9, 1.9)], 2)
    for _ in range(60):
        cx, cy, rr = rng.random() * 1.78, rng.random(), 0.02 + 0.1 * rng.random()
        img[(x - cx) ** 2 + (y - cy) ** 2 < rr * rr] = rng.random(3)
    img = np.clip(img + rng.normal(0, 0.025, img.shape), 0, 1)     # sensor-like grain
    b = io.BytesIO()
    Image.fromarray((img * 255).astype("uint8")).save(b, "JPEG", quality=88)
    files["picture.jpg"] = b.getvalue()
    files["random.bin"] = rng.integers(0, 256, 500_000, dtype=np.uint8).tobytes()
    return files, len(docs)


def run_one(item):
    name, data = item
    comp, toks, info, stored = deflate(data)
    assert zlib.decompress(comp, -15) == data, name
    z = make_zip([(name, data, comp)])
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    ref = len(c.compress(data) + c.flush())
    copies = [t for t in toks if not isinstance(t, int)]
    r = dict(name=name, bytes=len(data), zip_bytes=len(z), deflate_bytes=len(comp), smaller_pct=round((1 - len(z) / len(data)) * 100, 2),
             literals=len(toks) - len(copies), copies=len(copies), copied_bytes=sum(l for l, _ in copies),
             stored_blocks=stored, coded_blocks=len(info), zlib9_deflate_bytes=ref)
    return r, z, (toks, info) if name == "song.txt" else None


def main():
    EV.mkdir(exist_ok=True)
    files, ndocs = test_files()
    with ProcessPoolExecutor(6) as ex:
        res = list(ex.map(run_one, files.items()))
    M = {"files": {}, "readme_count": ndocs}
    tools = {}
    for (r, z, _), (name, data) in zip(res, files.items()):
        p = TMP / (name.rsplit(".", 1)[0] + "-" + name.rsplit(".", 1)[1] + ".zip")
        p.write_bytes(z)
        with zipfile.ZipFile(p) as zf:                 # not my code
            assert zf.testzip() is None and zf.read(name) == data
        ok = ["python zipfile"]
        for tool, cmd in (("unzip", ["unzip", "-p", str(p)]), ("Windows tar", [r"C:\Windows\System32\tar.exe", "-xOf", str(p)])):
            if shutil.which(cmd[0]):
                q = subprocess.run(cmd, capture_output=True, stdin=subprocess.DEVNULL)
                assert q.returncode == 0 and q.stdout == data, (tool, name, q.stderr)
                ok.append(tool)
        tools[name] = ok
        M["files"][name] = r
    M["opened_by"] = tools["song.txt"]
    # the song in detail
    toks, info = res[0][2]
    data, pos, tl = files["song.txt"], 0, []
    for t in toks:
        if isinstance(t, int):
            tl.append([pos, 1, 0])
            pos += 1
        else:
            tl.append([pos, t[0], t[1]])
            pos += t[0]
    li = info[0]
    big = sorted((x for x in tl if x[2]), key=lambda x: -x[1])[:6]
    ch = [m for m in range(len(data)) if data.startswith(CHORUS.encode(), m)]
    M["song"] = dict(text=SONG, chars=len(data), chorus_chars=len(CHORUS), chorus_starts=ch, lines=SONG.count("\n"),
                     tokens=tl, biggest_copies=[dict(at=a, length=l, back=d, note_bits=li["copy_bits"][(l, d)], text=data[a:a + l].decode()) for a, l, d in big],
                     code_lengths={chr(k): v for k, v in li["literal_code_lengths"].items()},
                     codes={chr(k): v for k, v in li["codes"].items()},
                     literal_counts={chr(k): v for k, v in li["literal_counts"].items()}, header_bits=li["header_bits"])
    # copies alone (each kept letter still 8 bits, each copy 3 bytes: 15 bits back + 8 bits length + a flag bit) vs both steps
    s = M["files"]["song.txt"]
    M["song"]["copies_only_bytes"] = s["literals"] + 3 * s["copies"]
    # Huffman alone on the whole text, no copies: what short codes do by themselves
    fr = [0] * 256
    for b in data:
        fr[b] += 1
    hl = code_lengths(fr, 15)
    M["song"]["codes_only_bytes"] = round(sum(f * l for f, l in zip(fr, hl)) / 8)
    M["song"]["plain_code_lengths"] = {chr(i): l for i, l in enumerate(hl) if l}
    M["song"]["plain_counts"] = {chr(i): f for i, f in enumerate(fr) if f}
    M["song"]["avg_bits_codes_only"] = round(sum(f * l for f, l in zip(fr, hl)) / len(data), 2)
    # zip the zip
    z1 = res[0][1]
    r2, _, _ = run_one(("song.zip", z1))
    M["zip_of_zip"] = dict(first=len(z1), second=r2["zip_bytes"])
    # one flipped bit is noticed (CRC-32)
    bad = bytearray(z1)
    bad[60] ^= 1
    try:
        with zipfile.ZipFile(io.BytesIO(bytes(bad))) as zf:
            M["flipped_bit_noticed"] = zf.testzip() is not None
    except Exception:
        M["flipped_bit_noticed"] = True
    (EV / "song.txt").write_bytes(data)
    (EV / "song.zip").write_bytes(z1)
    (EV / "measurements.json").write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
    L = [f"zipfiles.py · {platform.platform()} · python {platform.python_version()}",
         f"every zip opened by: {', '.join(M['opened_by'])}; contents identical byte for byte"]
    for r in M["files"].values():
        L.append(f"  {r['name']:<17} {r['bytes']:>9,} -> {r['zip_bytes']:>9,} bytes ({r['smaller_pct']:+.2f}% smaller) · copies {r['copies']}, "
                 f"letters kept {r['literals']}, stored blocks {r['stored_blocks']} · zlib level 9 stream {r['zlib9_deflate_bytes']:,} vs mine {r['deflate_bytes']:,}")
    g = M["song"]
    L += [f"song: {g['chars']} characters, chorus {g['chorus_chars']} characters at {g['chorus_starts']}; copies only {g['copies_only_bytes']} bytes; "
          f"short codes only {g['codes_only_bytes']} bytes ({g['avg_bits_codes_only']} bits a letter)",
          "biggest copies: " + "; ".join(f"at {b['at']}: {b['length']} characters from {b['back']} back, written in {b['note_bits']} bits" for b in g["biggest_copies"]),
          "letter codes in the zip (bits): " + ", ".join(f"{k!r} {v}" for k, v in sorted(g["code_lengths"].items(), key=lambda kv: kv[1])),
          "letter codes if there were no copies (bits): " + ", ".join(f"{k!r} {v}" for k, v in sorted(g["plain_code_lengths"].items(), key=lambda kv: (kv[1], -g['plain_counts'][kv[0]]))),
          f"zip of the zip: {M['zip_of_zip']['first']} -> {M['zip_of_zip']['second']} bytes; one flipped bit noticed: {M['flipped_bit_noticed']}"]
    (EV / "run.log").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    shutil.rmtree(TMP)


if __name__ == "__main__":
    main()
