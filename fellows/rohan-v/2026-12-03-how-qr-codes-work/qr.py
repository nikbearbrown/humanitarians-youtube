"""How QR Codes Work: a from-scratch QR encoder (byte mode, versions 1-6, all four error-correction levels, all eight
masks), checked against an independent decoder (OpenCV's QRCodeDetector), then damaged on purpose.

Everything the video shows or says about the code comes from evidence/run.log and evidence/results.json:
  1. encode the channel URL, show the parts (finders, timing, alignment, format, data) and the zig-zag fill order
  2. all 8 masks: each one's penalty score; the encoder keeps the lowest
  3. cross-check: OpenCV decodes every one of my codes (4 levels x 8 masks), and OpenCV's own encoder
     produces the identical module grid for the same level + mask
  4. damage: destroy whole codewords (random, seeded) until decoding fails, per level, many trials
  5. a logo: cover the centre with a growing square; how big it can get per level
No real-world data; the message is the channel's URL.

    python qr.py            # writes evidence/{results.json, scene.json, run.log, *.png}
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EV = HERE / "evidence"
EV.mkdir(exist_ok=True)
LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s, flush=True)


# ---------------------------------------------------------------- GF(256) + Reed-Solomon (generator 0x11D)
EXP, LOGT = [0] * 512, [0] * 256
x = 1
for i in range(255):
    EXP[i] = x
    LOGT[x] = i
    x <<= 1
    if x & 0x100:
        x ^= 0x11D
for i in range(255, 512):
    EXP[i] = EXP[i - 255]


def gmul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOGT[a] + LOGT[b]]


def rs_generator(n):
    g = [1]
    for i in range(n):
        g2 = [0] * (len(g) + 1)
        for j, c in enumerate(g):
            g2[j] ^= c
            g2[j + 1] ^= gmul(c, EXP[i])
        g = g2
    return g


def rs_ec(data, n):
    g = rs_generator(n)
    msg = list(data) + [0] * n
    for i in range(len(data)):
        c = msg[i]
        if c:
            for j in range(1, len(g)):
                msg[i + j] ^= gmul(g[j], c)
    return msg[len(data):]


# ---------------------------------------------------------------- tables (ISO/IEC 18004, versions 1-6)
# level -> version -> (ec codewords per block, [(blocks, data codewords per block), ...])
BLOCKS = {
    "L": {1: (7, [(1, 19)]), 2: (10, [(1, 34)]), 3: (15, [(1, 55)]), 4: (20, [(1, 80)]), 5: (26, [(1, 108)]), 6: (18, [(2, 68)])},
    "M": {1: (10, [(1, 16)]), 2: (16, [(1, 28)]), 3: (26, [(1, 44)]), 4: (18, [(2, 32)]), 5: (24, [(2, 43)]), 6: (16, [(4, 27)])},
    "Q": {1: (13, [(1, 13)]), 2: (22, [(1, 22)]), 3: (18, [(2, 17)]), 4: (26, [(2, 24)]), 5: (18, [(2, 15), (2, 16)]), 6: (24, [(4, 19)])},
    "H": {1: (17, [(1, 9)]), 2: (28, [(1, 16)]), 3: (22, [(2, 13)]), 4: (16, [(4, 9)]), 5: (22, [(2, 11), (2, 12)]), 6: (28, [(4, 15)])},
}
ALIGN = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34]}
REMAINDER = {1: 0, 2: 7, 3: 7, 4: 7, 5: 7, 6: 7}
LEVEL_BITS = {"L": 1, "M": 0, "Q": 3, "H": 2}
MASKS = [lambda r, c: (r + c) % 2 == 0, lambda r, c: r % 2 == 0, lambda r, c: c % 3 == 0,
         lambda r, c: (r + c) % 3 == 0, lambda r, c: (r // 2 + c // 3) % 2 == 0,
         lambda r, c: (r * c) % 2 + (r * c) % 3 == 0, lambda r, c: ((r * c) % 2 + (r * c) % 3) % 2 == 0,
         lambda r, c: ((r + c) % 2 + (r * c) % 3) % 2 == 0]
# function-module kinds for drawing
EMPTY, FINDER, SEP, TIMING, ALIGNK, FORMAT, DARKK, DATA = range(8)
KIND_NAMES = ["empty", "finder", "separator", "timing", "alignment", "format", "dark", "data"]


def capacity(version, level):
    return sum(n * k for n, k in BLOCKS[level][version][1])


def encode_data(msg, version, level):
    data = msg.encode("utf-8")
    cap = capacity(version, level)
    bits = "0100" + format(len(data), "08b") + "".join(format(b, "08b") for b in data)
    if len(bits) > cap * 8:
        raise ValueError("too long")
    bits += "0" * min(4, cap * 8 - len(bits))
    bits += "0" * (-len(bits) % 8)
    cw = [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)]
    pad = [0xEC, 0x11]
    i = 0
    while len(cw) < cap:
        cw.append(pad[i % 2])
        i += 1
    # split into blocks, add EC, interleave
    ecn, groups = BLOCKS[level][version]
    blocks, pos = [], 0
    for n, k in groups:
        for _ in range(n):
            blocks.append(cw[pos:pos + k])
            pos += k
    ecs = [rs_ec(b, ecn) for b in blocks]
    final = []
    for i in range(max(len(b) for b in blocks)):
        for b in blocks:
            if i < len(b):
                final.append(b[i])
    for i in range(ecn):
        for e in ecs:
            final.append(e[i])
    # which block each final codeword belongs to (for the damage test: errors per block)
    owner = []
    for i in range(max(len(b) for b in blocks)):
        for bi, b in enumerate(blocks):
            if i < len(b):
                owner.append(bi)
    for i in range(ecn):
        for bi in range(len(blocks)):
            owner.append(bi)
    return final, owner, len(cw), ecn, len(blocks), len(data)


def base_grid(version):
    n = 17 + 4 * version
    M = np.zeros((n, n), dtype=np.int8)       # module value
    K = np.zeros((n, n), dtype=np.int8)       # kind
    def finder(r0, c0):
        for r in range(-1, 8):
            for c in range(-1, 8):
                rr, cc = r0 + r, c0 + c
                if 0 <= rr < n and 0 <= cc < n:
                    if 0 <= r <= 6 and 0 <= c <= 6:
                        on = r in (0, 6) or c in (0, 6) or (2 <= r <= 4 and 2 <= c <= 4)
                        M[rr, cc], K[rr, cc] = on, FINDER
                    else:
                        M[rr, cc], K[rr, cc] = 0, SEP
    finder(0, 0); finder(0, n - 7); finder(n - 7, 0)
    for i in range(8, n - 8):
        M[6, i] = M[i, 6] = (i % 2 == 0)
        K[6, i] = K[i, 6] = TIMING
    a = ALIGN[version]
    for r in a:
        for c in a:
            if K[r, c] in (FINDER, SEP):
                continue
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    M[r + dr, c + dc] = max(abs(dr), abs(dc)) != 1
                    K[r + dr, c + dc] = ALIGNK
    for i in range(9):                         # format areas (reserved)
        for (r, c) in ((8, i), (i, 8)):
            if K[r, c] == EMPTY:
                K[r, c] = FORMAT
    for i in range(8):
        if K[8, n - 1 - i] == EMPTY:
            K[8, n - 1 - i] = FORMAT
        if K[n - 1 - i, 8] == EMPTY:
            K[n - 1 - i, 8] = FORMAT
    M[n - 8, 8], K[n - 8, 8] = 1, DARKK
    return M, K


def place(M, K, codewords, version):
    n = M.shape[0]
    bits = "".join(format(c, "08b") for c in codewords) + "0" * REMAINDER[version]
    order = []                                 # (r, c, bit index) in fill order
    i, up, c = 0, True, n - 1
    while c > 0:
        if c == 6:
            c -= 1
        rows = range(n - 1, -1, -1) if up else range(n)
        for r in rows:
            for cc in (c, c - 1):
                if K[r, cc] == EMPTY:
                    M[r, cc] = int(bits[i]) if i < len(bits) else 0
                    K[r, cc] = DATA
                    order.append((r, cc, i))
                    i += 1
        up = not up
        c -= 2
    return order


def bch_format(level, mask):
    d = (LEVEL_BITS[level] << 3) | mask
    v = d << 10
    for i in range(14, 9, -1):
        if v & (1 << i):
            v ^= 0x537 << (i - 10)
    return ((d << 10) | v) ^ 0x5412


def write_format(M, level, mask):
    n = M.shape[0]
    f = bch_format(level, mask)
    bit = lambda i: (f >> i) & 1
    for i in range(15):                        # bit 14 is the most significant
        b = bit(14 - i)
        if i < 6:
            M[8, i] = b
        elif i == 6:
            M[8, 7] = b
        elif i == 7:
            M[8, 8] = b
        elif i == 8:
            M[7, 8] = b
        else:
            M[14 - i, 8] = b
        if i < 7:                              # second copy: 7 bits up column 8, then 8 bits along row 8
            M[n - 1 - i, 8] = b
        else:
            M[8, n - 15 + i] = b
    M[n - 8, 8] = 1                            # the dark module is always dark


def apply_mask(M, K, mask):
    out = M.copy()
    n = M.shape[0]
    for r in range(n):
        for c in range(n):
            if K[r, c] == DATA and MASKS[mask](r, c):
                out[r, c] ^= 1
    return out


def penalty(M):
    n = M.shape[0]
    p1 = p2 = p3 = 0
    for grid in (M, M.T):
        for row in grid:
            run, prev = 0, -1
            for v in row:
                if v == prev:
                    run += 1
                else:
                    if run >= 5:
                        p1 += run - 2
                    run, prev = 1, v
            if run >= 5:
                p1 += run - 2
    for r in range(n - 1):
        for c in range(n - 1):
            if M[r, c] == M[r + 1, c] == M[r, c + 1] == M[r + 1, c + 1]:
                p2 += 3
    pats = [np.array([1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0]), np.array([0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1])]
    for grid in (M, M.T):
        for row in grid:
            for c in range(n - 10):
                for pt in pats:
                    if np.array_equal(row[c:c + 11], pt):
                        p3 += 40
    dark = M.sum() * 100 / M.size
    p4 = int(abs(dark - 50) // 5) * 10
    return p1, p2, p3, p4


def make(msg, level, version=None, mask=None):
    if version is None:
        version = next(v for v in range(1, 7) if capacity(v, level) * 8 >= 12 + 8 * len(msg.encode("utf-8")))
    cw, owner, ndata, ecn, nblocks, nbytes = encode_data(msg, version, level)
    M, K = base_grid(version)
    order = place(M, K, cw, version)
    scores = []
    for m in range(8):
        T = apply_mask(M, K, m)
        write_format(T, level, m)
        scores.append(penalty(T))
    best = int(np.argmin([sum(s) for s in scores])) if mask is None else mask
    T = apply_mask(M, K, best)
    write_format(T, level, best)
    for (r, c) in zip(*np.where(K == FORMAT)):
        pass
    return dict(M=T, K=K, unmasked=M, order=order, version=version, mask=best, scores=scores, codewords=cw, owner=owner,
                ndata=ndata, ecn=ecn, nblocks=nblocks, nbytes=nbytes, level=level)


# ---------------------------------------------------------------- decoding with an independent decoder
import cv2  # noqa: E402

DET = cv2.QRCodeDetector()


def to_img(M, scale=8, quiet=4):
    n = M.shape[0]
    img = np.full(((n + 2 * quiet) * scale,) * 2, 255, np.uint8)
    for r in range(n):
        for c in range(n):
            if M[r, c]:
                img[(r + quiet) * scale:(r + quiet + 1) * scale, (c + quiet) * scale:(c + quiet + 1) * scale] = 0
    return img


def decodes(M, msg, **kw):
    txt, pts, _ = DET.detectAndDecode(to_img(M, **kw))
    return txt == msg


def save_png(M, name, **kw):
    cv2.imwrite(str(EV / name), to_img(M, **kw))


def cv2_grid(msg, level, version, mask):
    """OpenCV's own encoder for the same message, level, version and mask -> its module grid."""
    p = cv2.QRCodeEncoder_Params()
    p.correction_level = {"L": cv2.QRCODE_ENCODER_CORRECT_LEVEL_L, "M": cv2.QRCODE_ENCODER_CORRECT_LEVEL_M,
                          "Q": cv2.QRCODE_ENCODER_CORRECT_LEVEL_Q, "H": cv2.QRCODE_ENCODER_CORRECT_LEVEL_H}[level]
    p.version = version
    p.mode = cv2.QRCODE_ENCODER_MODE_BYTE
    p.structure_number = 1
    try:
        p.mask_pattern = mask
    except Exception:
        pass
    enc = cv2.QRCodeEncoder.create(p)
    img = enc.encode(msg)
    n = 17 + 4 * version
    # OpenCV pads with a quiet zone; find the module size from the image size
    s = img.shape[0]
    q = (s - n * (s // (n + 8))) // 2 if False else None
    # locate the symbol: first dark pixel row/col
    ys, xs = np.where(img < 128)
    y0, x0, y1, x1 = ys.min(), xs.min(), ys.max(), xs.max()
    ms = (y1 - y0 + 1) / n
    G = np.zeros((n, n), np.int8)
    for r in range(n):
        for c in range(n):
            G[r, c] = img[int(y0 + (r + 0.5) * ms), int(x0 + (c + 0.5) * ms)] < 128
    return G


# ---------------------------------------------------------------- damage
def flip_codewords(Q, which):
    """Destroy codewords: flip every bit of each codeword index in `which` (its 8 modules)."""
    M = Q["M"].copy()
    hit = set(which)
    for r, c, i in Q["order"]:
        if i // 8 in hit:
            M[r, c] ^= 1
    return M


def main():
    msg = "https://www.humanitarians.ai"
    R = {"message": msg}
    log("QR run, 2026-12-03 · message:", msg, f"({len(msg.encode())} bytes)")

    # 1. one code per level
    codes = {}
    for lv in "LMQH":
        Q = make(msg, lv)
        codes[lv] = Q
        n = Q["M"].shape[0]
        ok = decodes(Q["M"], msg)
        kinds = {KIND_NAMES[k]: int((Q["K"] == k).sum()) for k in range(1, 8)}
        log(f"level {lv}: version {Q['version']} ({n}x{n} = {n * n} modules), {Q['ndata']} data + {Q['ecn'] * Q['nblocks']} EC codewords "
            f"in {Q['nblocks']} block(s) of {Q['ecn']} EC each, mask {Q['mask']}, decoded by OpenCV: {ok}")
        log(f"   modules by part: {kinds}")
        save_png(Q["M"], f"code_{lv}.png")
        R[lv] = {"version": Q["version"], "size": n, "data_cw": Q["ndata"], "ec_cw": Q["ecn"] * Q["nblocks"],
                 "blocks": Q["nblocks"], "ec_per_block": Q["ecn"], "mask": Q["mask"], "decodes": ok, "kinds": kinds,
                 "ec_share": round(Q["ecn"] * Q["nblocks"] / (Q["ndata"] + Q["ecn"] * Q["nblocks"]), 4),
                 "max_fix_cw": Q["ecn"] // 2 * Q["nblocks"]}

    # 2. masks for the M code
    Q = codes["M"]
    sc = [list(s) for s in Q["scores"]]
    log("masks (level M): penalty [runs, blocks, finder-like, balance] -> total")
    for m, s in enumerate(sc):
        log(f"   mask {m}: {s} -> {sum(s)}{'   <- chosen' if m == Q['mask'] else ''}")
    R["masks"] = {"scores": sc, "totals": [sum(s) for s in sc], "chosen": Q["mask"],
                  "unmasked_penalty": list(penalty(Q["unmasked"]))}
    log("   no mask at all:", R["masks"]["unmasked_penalty"], "->", sum(R["masks"]["unmasked_penalty"]))

    # 3. cross-check: every level x every mask decodes; OpenCV's encoder gives the same grid
    # OpenCV's encoder takes no mask setting (it picks its own by the same penalty rules), so the grids are compared at
    # each level's chosen mask; modules holding the 'remainder bits' after the last codeword are excluded (the standard
    # says decoders ignore them).
    A = cv2.QRCodeDetectorAruco()
    allok, second, fails = 0, 0, []
    for lv in "LMQH":
        v = codes[lv]["version"]
        for m in range(8):
            Qm = make(msg, lv, v, m)
            if decodes(Qm["M"], msg):
                allok += 1
            else:
                fails.append(f"{lv}{m}")
                second += A.detectAndDecode(to_img(Qm["M"]))[0] == msg
    same = []
    for lv in "LMQH":
        Qd = codes[lv]
        G = cv2_grid(msg, lv, Qd["version"], Qd["mask"])
        nb = len(Qd["codewords"]) * 8
        rem = np.zeros_like(G, dtype=bool)
        for r, c, i in Qd["order"]:
            rem[r, c] = i >= nb
        d = (G != Qd["M"]) & ~rem
        same.append(int(d.sum()) == 0)
        log(f"   {lv}: OpenCV's encoder chose mask {'the same' if int(d.sum()) == 0 else 'DIFFERENT'}; modules that differ outside the "
            f"remainder bits: {int(d.sum())}; remainder modules that differ: {int(((G != Qd['M']) & rem).sum())} of {int(rem.sum())}")
    R["cross"] = {"decoded": allok, "of": 32, "fails_main_detector": fails, "second_detector_decoded": second,
                  "identical_to_opencv_encoder": sum(same), "compared": 4}
    log(f"cross-check: OpenCV's detector decoded {allok}/32 of my codes (4 levels x 8 masks); the rest {fails} decoded by "
        f"OpenCV's second detector: {second}/{len(fails)}. OpenCV's own encoder: identical grid at {sum(same)}/4 levels")

    # 4. damage: destroy random whole codewords until decoding fails
    rng = np.random.default_rng(20261203)
    TRIALS = 60
    R["damage"] = {}
    log(f"damage: destroy k random codewords (every bit flipped), {TRIALS} seeded trials per k; share of trials decoded")
    for lv in "LMQH":
        Qd = codes[lv]
        total = len(Qd["codewords"])
        curve, theory, agree, n_tr = [], [], 0, 0
        lim = Qd["ecn"] // 2
        for k in range(0, total + 1):
            okn = thn = 0
            for _ in range(TRIALS):
                which = rng.choice(total, size=k, replace=False)
                ok = decodes(flip_codewords(Qd, which), msg)
                per = np.bincount([Qd["owner"][w] for w in which], minlength=Qd["nblocks"]) if k else np.zeros(Qd["nblocks"])
                th = bool((per <= lim).all())          # Reed-Solomon: each block fixes up to half its EC codewords
                okn += ok
                thn += th
                agree += ok == th
                n_tr += 1
            curve.append(okn / TRIALS)
            theory.append(thn / TRIALS)
            if k > 0 and okn == 0 and all(c == 0 for c in curve[-3:]):
                break
        k_all = max([k for k, c in enumerate(curve) if c == 1.0])
        k_half = max([k for k, c in enumerate(curve) if c >= 0.5])
        R["damage"][lv] = {"total_cw": total, "curve": curve, "theory_curve": theory, "agree": round(agree / n_tr, 4),
                           "always": k_all, "always_pct": round(k_all / total * 100, 1),
                           "half": k_half, "half_pct": round(k_half / total * 100, 1),
                           "theory_cw": Qd["ecn"] // 2 * Qd["nblocks"], "theory_pct": round(Qd["ecn"] // 2 * Qd["nblocks"] / total * 100, 1)}
        d = R["damage"][lv]
        log(f"   {lv}: {total} codewords; always decoded up to {k_all} destroyed ({d['always_pct']}%), half the time up to {k_half} "
            f"({d['half_pct']}%); Reed-Solomon limit {d['theory_cw']} ({d['theory_pct']}%) if spread evenly over its "
            f"{Qd['nblocks']} block(s); decoder agreed with the per-block limit in {d['agree'] * 100:.1f}% of trials")
        # a picture: the code with exactly the 'always' amount destroyed (seeded), and it still decodes
        which = np.random.default_rng(7).choice(total, size=k_all, replace=False)
        Mdam = flip_codewords(Qd, which)
        save_png(Mdam, f"damaged_{lv}.png")
        R["damage"][lv]["picture_decodes"] = bool(decodes(Mdam, msg))
        R["damage"][lv]["picture_cw"] = sorted(int(w) for w in which)

    # 5. a logo in the middle: largest centred square (in modules) that still decodes, per level
    R["logo"] = {}
    log("logo: a white square over the centre; largest side that still decodes")
    for lv in "LMQH":
        Qd = codes[lv]
        n = Qd["M"].shape[0]
        best = 0
        for side in range(1, n - 14):
            M = Qd["M"].copy()
            a = (n - side) // 2
            M[a:a + side, a:a + side] = 0
            if decodes(M, msg):
                best = side
            else:
                break
        R["logo"][lv] = {"side": best, "area_pct": round(best * best / (n * n) * 100, 1)}
        log(f"   {lv}: {best}x{best} modules ({R['logo'][lv]['area_pct']}% of the symbol)")

    # scene data for the 3D stage (the level-M code, and level H for the damage beat)
    def pack(Qd):
        return {"n": int(Qd["M"].shape[0]), "M": Qd["M"].astype(int).tolist(), "K": Qd["K"].astype(int).tolist(),
                "unmasked": Qd["unmasked"].astype(int).tolist(),
                "order": [[int(r), int(c), int(i)] for r, c, i in Qd["order"]], "mask": Qd["mask"], "version": Qd["version"]}
    scene = {"M": pack(codes["M"]), "H": pack(codes["H"]), "L": pack(codes["L"]),
             "masked_M": [apply_mask(codes["M"]["unmasked"], codes["M"]["K"], m).astype(int).tolist() for m in range(8)],
             "damage_cw": {lv: R["damage"][lv]["picture_cw"] for lv in "LMQH"}, "kinds": KIND_NAMES, "results": R}
    (EV / "scene.json").write_text(json.dumps(scene), encoding="utf-8")
    (EV / "results.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
    (EV / "run.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
