#!/usr/bin/env python3
"""Scene renderer for 'The Token That Verified Nothing'.

Out-of-tree renderer: builds unique state PNGs, hard-links them into a frame
sequence, encodes frame-exact MP4s into the slot the toolkit consumes.
Four colours only. Hard cuts only. No rounded corners, no easing.
"""
import argparse, json, os, shutil, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FPS = 24
GROUND, PAPER = (0x0A, 0x0A, 0x0A), (0xF2, 0xF0, 0xEB)
SIGNAL, MUTE = (0xE8, 0x45, 0x2C), (0x6B, 0x6B, 0x6B)


def find_font(cands):
    for path, idx in cands:
        if Path(path).exists():
            return path, idx
    raise SystemExit("no font among %s" % [c[0] for c in cands])


DISPLAY = find_font([("/System/Library/Fonts/HelveticaNeue.ttc", 1),
                     ("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 0),
                     ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 0)])
MONO = find_font([("/System/Library/Fonts/Menlo.ttc", 0),
                  ("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf", 0),
                  ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 0)])


def F(spec, size):
    return ImageFont.truetype(spec[0], size, index=spec[1])


class Layout:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.portrait = h > w
        ref = 1080.0 if self.portrait else 1920.0
        # GATE V title-safe inset, then sit well outside it.
        self.mx = int((54 if self.portrait else 96) * (w / ref)) + 60
        self.my = int((96 if self.portrait else 54) * (w / ref)) + 60
        s = 1.18 if self.portrait else 1.0
        self.display = int((190 if self.portrait else 230) * s)
        self.row = int((108 if self.portrait else 130) * s)
        self.data = int((56 if self.portrait else 64) * s)
        self.caption = int((40 if self.portrait else 46) * s)
        self.rule = max(6, int(w / 430))

    @property
    def left(self): return self.mx
    @property
    def right(self): return self.w - self.mx
    @property
    def top(self): return self.my
    @property
    def bot(self): return self.h - self.my
    @property
    def iw(self): return self.right - self.left
    @property
    def ih(self): return self.bot - self.top


def canvas(L):
    im = Image.new("RGB", (L.w, L.h), GROUND)
    return im, ImageDraw.Draw(im)


def tracked(d, xy, text, font, fill, track=0.0):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + track
    return x


def width_of(text, font, track=0.0):
    return sum(font.getlength(c) + track for c in text) - track if text else 0


def rule(d, L, y, colour=MUTE, thick=None):
    t = thick or L.rule
    d.rectangle([L.left, y, L.right, y + t], fill=colour)


def grid(d, L):
    """Faint column scaffolding — part of the look, and it carries the bbox."""
    g = tuple(int(G + (M - G) * 0.12) for G, M in zip(GROUND, MUTE))
    cols = 12
    gut = L.iw / cols
    for c in range(1, cols):
        x = int(L.left + c * gut)
        d.rectangle([x, L.top, x + 2, L.bot], fill=g)


def band_rows(L, rows, title=None, show=None):
    """Rows spread across the full safe height.

    Every row's rule is drawn from the first frame, so the scaffolding is
    present immediately and the layout never re-flows as text reveals.
    `show` limits how many rows carry text; the rest are empty slots.
    """
    n_show = len(rows) if show is None else show

    def draw():
        im, d = canvas(L)
        grid(d, L)
        y = L.top
        if title:
            f = F(MONO, L.caption)
            tracked(d, (L.left, y), title, f, MUTE, L.caption * 0.16)
            y += int(L.caption * 2.1)
            rule(d, L, y, MUTE)
            y += int(L.rule * 5)
        n = max(1, len(rows))
        slot = (L.bot - y) / n
        for i, (text, colour, kind) in enumerate(rows):
            ry = y + i * slot
            revealed = i < n_show
            if revealed:
                if kind == "display":
                    size = L.row
                    f = F(DISPLAY, size)
                    while width_of(text, f, -size * 0.02) > L.iw and size > 40:
                        size -= 6
                        f = F(DISPLAY, size)
                    tracked(d, (L.left, ry + slot * 0.18), text, f, colour, -size * 0.02)
                else:
                    size = L.data
                    f = F(MONO, size)
                    while width_of(text, f, size * 0.06) > L.iw and size > 24:
                        size -= 3
                        f = F(MONO, size)
                    tracked(d, (L.left, ry + slot * 0.22), text, f, colour, size * 0.06)
            rl = (colour if colour is SIGNAL else MUTE) if revealed else \
                 tuple(int(G + (M - G) * 0.35) for G, M in zip(GROUND, MUTE))
            rule(d, L, int(ry + slot * 0.86), rl)
        return im
    return draw


def title_card(L, line1, line2, sub):
    def draw():
        im, d = canvas(L)
        grid(d, L)
        rule(d, L, L.top, SIGNAL, L.rule * 3)
        size = L.display
        f = F(DISPLAY, size)
        while max(width_of(line1, f, -size * 0.02), width_of(line2, f, -size * 0.02)) > L.iw and size > 60:
            size -= 8
            f = F(DISPLAY, size)
        y = L.top + int(L.ih * 0.17)
        tracked(d, (L.left, y), line1, f, PAPER, -size * 0.02)
        tracked(d, (L.left, y + int(size * 1.12)), line2, f, PAPER, -size * 0.02)
        fs = F(MONO, L.caption)
        sy = L.bot - int(L.caption * 2.6)
        rule(d, L, sy - int(L.caption * 1.1), MUTE)
        tracked(d, (L.left, sy), sub, fs, MUTE, L.caption * 0.18)
        return im
    return draw


def full_word(L, word, colour=SIGNAL, sub=None):
    def draw():
        im, d = canvas(L)
        grid(d, L)
        size = int(L.display * 1.5)
        f = F(DISPLAY, size)
        while width_of(word, f, -size * 0.02) > L.iw and size > 60:
            size -= 10
            f = F(DISPLAY, size)
        rule(d, L, L.top, colour, L.rule * 3)
        y = L.top + int(L.ih * 0.30)
        tracked(d, (L.left, y), word, f, colour, -size * 0.02)
        if sub:
            fs = F(MONO, L.caption)
            tracked(d, (L.left, L.bot - int(L.caption * 2.4)), sub, fs, MUTE, L.caption * 0.18)
        rule(d, L, L.bot, colour, L.rule * 3)
        return im
    return draw


def EL(weight=1):
    return ("el", weight)


def allocate(segs, total):
    fixed = sum(f for f, _ in segs if isinstance(f, int))
    ws = [(i, 1 if f is None else f[1]) for i, (f, _) in enumerate(segs) if not isinstance(f, int)]
    out = [f if isinstance(f, int) else 0 for f, _ in segs]
    left, wsum, acc = total - fixed, sum(w for _, w in ws) or 1, 0
    for j, (i, w) in enumerate(ws):
        share = left * w // wsum if j < len(ws) - 1 else left - acc
        out[i] = share
        acc += share
    drift = total - sum(out)
    if drift:
        out[-1] = max(1, out[-1] + drift)
    return out


# ---- scenes -----------------------------------------------------------------
D, M = "display", "mono"

SCENES = {
 "B00": lambda L: [(EL(1), title_card(L, "THE TOKEN THAT", "VERIFIED NOTHING",
                                      "A FALLBACK ON A FAILED CHECK"))],

 "B01": lambda L: (lambda R: [
    (24, band_rows(L, R, "WHO DECIDES ACCESS", 1)),
    (24, band_rows(L, R, "WHO DECIDES ACCESS", 2)),
    (EL(5), band_rows(L, R, "WHO DECIDES ACCESS", 3))])(
    [("TEXTBOOK", MUTE, D), ("TOKEN", SIGNAL, D), ("HUB", MUTE, D)]),

 "B02": lambda L: (lambda R: [
    (30, band_rows(L, R, "WHAT THE TOKEN CARRIES", 3)),
    (EL(5), band_rows(L, R, "WHAT THE TOKEN CARRIES", 4))])(
    [("userId", MUTE, M), ("textbookId", MUTE, M), ("exp", MUTE, M),
     ("SIGNATURE", SIGNAL, D)]),

 "B03": lambda L: (lambda R: [
    (30, band_rows(L, R, "THE CATCH BLOCK", 1)),
    (30, band_rows(L, R, "THE CATCH BLOCK", 2)),
    (EL(5), band_rows(L, R, "THE CATCH BLOCK", 3))])(
    [("VERIFY", MUTE, D), ("FAILED", SIGNAL, D), ("DECODE IT ANYWAY", PAPER, D)]),

 "B04": lambda L: (lambda R: [
    (28, band_rows(L, R, "WHEN THE FALLBACK RUNS", 1)),
    (28, band_rows(L, R, "WHEN THE FALLBACK RUNS", 2)),
    (EL(5), band_rows(L, R, "WHEN THE FALLBACK RUNS", 3))])(
    [("VALID SIGNATURE - VERIFIED", MUTE, M), ("NO TOKEN - REJECTED", MUTE, M),
     ("BAD SIGNATURE - DECODED AND ACCEPTED", SIGNAL, M)]),

 "B05": lambda L: (lambda R: [
    (36, band_rows(L, R, "A TOKEN ANYONE COULD WRITE", 2)),
    (EL(4), band_rows(L, R, "A TOKEN ANYONE COULD WRITE", 3)),
    (EL(3), full_word(L, "ACCEPTED", SIGNAL, "NO SIGNATURE REQUIRED"))])(
    [("userId: <any user>", PAPER, M), ("textbookId: <any book>", PAPER, M),
     ("SIGNATURE: NONE", SIGNAL, M)]),

 "B06": lambda L: (lambda R: [
    (30, band_rows(L, R, "WHY IT WAS THERE", 1)),
    (EL(5), band_rows(L, R, "WHY IT WAS THERE", 2))])(
    [("WRITTEN FOR OLD TOKENS", MUTE, D), ("KEPT FOR EVERY TOKEN", SIGNAL, D)]),

 "B07": lambda L: (lambda R: [
    (30, band_rows(L, R, "THE FIX", 1)),
    (30, band_rows(L, R, "THE FIX", 2)),
    (EL(5), band_rows(L, R, "THE FIX", 3))])(
    [("NO SECRET - 503", PAPER, M), ("BAD SIGNATURE - REJECTED", PAPER, M),
     ("NO THIRD PATH", SIGNAL, D)]),

 "END": lambda L: [(EL(1), title_card(L, "THE TOKEN THAT", "VERIFIED NOTHING",
                                       "A FALLBACK ON A FAILED CHECK"))],

 "B08": lambda L: (lambda R: [
    (36, band_rows(L, R, "WHAT TO TAKE FROM IT", 1)),
    (EL(4), band_rows(L, R, "WHAT TO TAKE FROM IT", 2)),
    (EL(3), title_card(L, "THE TOKEN THAT", "VERIFIED NOTHING",
                       "A FALLBACK ON A FAILED CHECK"))])(
    [("A FALLBACK ON A FAILED CHECK", MUTE, D),
     ("IS THE CHECK BEING OPTIONAL", SIGNAL, D)]),
}


def render_beat(bid, L, duration_s, outdir, workroot):
    total = max(1, round(duration_s * FPS))
    segs = SCENES[bid](L)
    counts = allocate(segs, total)
    work = workroot / bid
    (work / "states").mkdir(parents=True)
    (work / "frames").mkdir()
    n = 0
    for idx, ((_, fn), cnt) in enumerate(zip(segs, counts)):
        if cnt <= 0:
            continue
        st = work / "states" / ("s%04d.png" % idx)
        fn().save(st, compress_level=1)
        for _ in range(cnt):
            n += 1
            os.link(st, work / "frames" / ("%06d.png" % n))
    out = outdir / ("%s.mp4" % bid)
    subprocess.run(["ffmpeg", "-y", "-framerate", str(FPS),
                    "-i", str(work / "frames" / "%06d.png"),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                    "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
                    "-color_trc", "bt709", "-colorspace", "bt709", str(out)],
                   check=True, capture_output=True)
    shutil.rmtree(work)
    return out, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--aspect", default="16:9", choices=["16:9", "9:16"])
    ap.add_argument("--sheet")
    ap.add_argument("--out")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    reel = Path(__file__).resolve().parent.parent
    sheet = json.loads(Path(a.sheet or reel / "beat_sheet.json").read_text())
    W, H = (3840, 2160) if a.aspect == "16:9" else (2160, 3840)
    L = Layout(W, H)
    outdir = Path(a.out or reel / "media")
    outdir.mkdir(parents=True, exist_ok=True)
    workroot = Path(tempfile.mkdtemp(prefix="scenes-"))
    print("[render] %s %dx%d @%dfps -> %s" % (a.aspect, W, H, FPS, outdir))
    for b in sheet["beats"]:
        bid = b["beat_id"]
        if a.only and bid not in a.only:
            continue
        if bid not in SCENES:
            print("[render] %s: no scene — skipped" % bid)
            continue
        dur = b.get("actual_duration_s") or b["estimated_duration_s"]
        out, n = render_beat(bid, L, float(dur), outdir, workroot)
        print("[render] %s %6.2fs %5d frames -> %s" % (bid, float(dur), n, out.name))
    shutil.rmtree(workroot, ignore_errors=True)


if __name__ == "__main__":
    main()
