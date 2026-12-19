# -*- coding: utf-8 -*-
"""Render one video (key, format) -> MP4.  usage: render.py <key> <h|v> [seconds_limit]"""
import json, os, sys, wave, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from content import VIDEOS, CHIP, HANDLE

FPS = 24
FD = "C:/Windows/Fonts/"
F_BOLD, F_REG, F_BLACK = FD + "segoeuib.ttf", FD + "segoeui.ttf", FD + "seguibl.ttf"
F_JA, F_KO = FD + "YuGothB.ttc", FD + "malgunbd.ttf"
OPENER, OUTRO, PAD = 2.8, 4.0, 0.45
ANIM = float(os.environ.get('ANIM', 0.55)); DY = float(os.environ.get('DY', 36)); FADE = float(os.environ.get('FADE', 0.3))

_fc = {}
def font(path, size):
    k = (path, int(size))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, int(size))
    return _fc[k]

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))

class Canvas:
    def __init__(self, fmt, v):
        self.fmt = fmt
        self.W, self.H = (1920, 1080) if fmt == "h" else (1080, 1920)
        self.vert = fmt == "v"
        self.u = 1.0
        self.v = v
        self.acc, self.acc2, self.bgc = v["accent"], v["accent2"], v["bg"]
        if self.vert:
            self.x0, self.x1 = 70, self.W - 70
            self.y0, self.y1 = 270, self.H - 330
        else:
            self.x0, self.x1 = 150, self.W - 150
            self.y0, self.y1 = 170, self.H - 120
        self.bg = self.make_bg()

    # ---- background with chip
    def make_bg(self):
        W, H = self.W, self.H
        ys = np.linspace(0, 1, H)[:, None, None]
        xs = np.linspace(0, 1, W)[None, :, None]
        base = np.array(self.bgc, dtype=np.float32)[None, None, :]
        acc = np.array(self.acc, dtype=np.float32)[None, None, :]
        acc2 = np.array(self.acc2, dtype=np.float32)[None, None, :]
        img = base * (1 - 0.35 * ys) * np.ones((H, W, 1), np.float32)
        g1 = np.exp(-(((xs - 0.9) * (W / H)) ** 2 + (ys - 0.05) ** 2) / 0.10)
        g2 = np.exp(-(((xs - 0.05) * (W / H)) ** 2 + (ys - 0.98) ** 2) / 0.12)
        img = img + acc * 0.22 * g1 + acc2 * 0.16 * g2
        im0 = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
        im = Image.new("RGBA", im0.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        step = 90
        for x in range(0, W, step):
            for y in range(0, H, step):
                d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=(255, 255, 255, 22))
        # chip
        f = font(F_BOLD, 30)
        tw = f.getlength(CHIP)
        cw, ch = tw + 86, 64
        cx = self.x0 if not self.vert else (self.W - cw) / 2
        cy = 60 if not self.vert else 150
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=ch / 2, fill=(255, 255, 255, 30), outline=self.acc + (200,), width=2)
        d.ellipse([cx + 24, cy + ch / 2 - 8, cx + 40, cy + ch / 2 + 8], fill=self.acc + (255,))
        d.text((cx + 56, cy + ch / 2 - 1), CHIP, font=f, fill=(255, 255, 255, 240), anchor="lm")
        im0.alpha_composite(im)
        return im0.convert("RGB")

    # ---- element builders (return RGBA image)
    def text_el(self, lines, f, fill, w, align="center", spacing=1.18, anchor_pad=6):
        lh = int(f.size * spacing)
        h = lh * len(lines) + anchor_pad * 2 + int(f.size * 0.25)
        im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for i, ln in enumerate(lines):
            if align == "center": d.text((w / 2, anchor_pad + i * lh), ln, font=f, fill=fill, anchor="ma")
            else: d.text((0, anchor_pad + i * lh), ln, font=f, fill=fill, anchor="la")
        return im

    def kicker(self, text, s):
        f = font(F_BOLD, 32 * s)
        t = text.upper()
        sp = 6
        w = sum(f.getlength(c) + sp for c in t)
        im = Image.new("RGBA", (int(w + 10), int(52 * s)), (0, 0, 0, 0))
        d = ImageDraw.Draw(im); x = 0
        for c in t:
            d.text((x, 4), c, font=f, fill=self.acc + (255,)); x += f.getlength(c) + sp
        return im

    def headline(self, text, s, w, size=None):
        size = (size or (96 if self.vert else 78)) * s
        f = font(F_BLACK, size)
        return self.text_el(wrap(text, f, w), f, (255, 255, 255, 255), w, spacing=1.12)

    def card(self, w, title, lines, tone, s, fs=38, ts=48, minh=0):
        accent = {"good": (74, 222, 128), "bad": (248, 113, 113), "neutral": self.acc2}[tone]
        ft, fl = font(F_BOLD, ts * s), font(F_REG, fs * s)
        pad = 34 * s
        tl = wrap(title, ft, w - 2 * pad)
        bl = [wrap(x, fl, w - 2 * pad - 30 * s) for x in lines]
        hh = len(tl) * ft.size * 1.2
        bh = sum(len(b) * fl.size * 1.3 + 16 * s for b in bl)
        h = int(max(minh, pad + hh + 14 * s + bh + pad - 10 * s))
        im = Image.new("RGBA", (int(w), h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=28, fill=(255, 255, 255, 22), outline=accent + (210,), width=3)
        d.rounded_rectangle([0, 28, 10, h - 28], radius=5, fill=accent + (255,))
        y = pad
        for ln in tl:
            d.text((pad, y), ln, font=ft, fill=accent + (255,)); y += ft.size * 1.2
        y += 14 * s
        for b in bl:
            d.ellipse([pad, y + fl.size * 0.5 - 6, pad + 12, y + fl.size * 0.5 + 6], fill=accent + (255,))
            for ln in b:
                d.text((pad + 30 * s, y), ln, font=fl, fill=(240, 240, 250, 255)); y += fl.size * 1.3
            y += 16 * s
        return im

    def row_card(self, w, n, title, desc, s):
        ft, fl = font(F_BOLD, 46 * s), font(F_REG, 34 * s)
        pad, bd = 30 * s, 84 * s
        tw = w - 2 * pad - bd - 24 * s
        tl, dl = wrap(title, ft, tw), wrap(desc, fl, tw)
        th = len(tl) * ft.size * 1.2 + len(dl) * fl.size * 1.3
        h = int(max(bd, th) + 2 * pad)
        im = Image.new("RGBA", (int(w), h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=28, fill=(255, 255, 255, 22), outline=(255, 255, 255, 60), width=2)
        cy = h / 2
        d.ellipse([pad, cy - bd / 2, pad + bd, cy + bd / 2], fill=self.acc + (255,))
        d.text((pad + bd / 2, cy), str(n), font=font(F_BLACK, 48 * s), fill=self.bgc + (255,), anchor="mm")
        y = cy - th / 2
        for ln in tl:
            d.text((pad + bd + 24 * s, y), ln, font=ft, fill=(255, 255, 255, 255)); y += ft.size * 1.2
        for ln in dl:
            d.text((pad + bd + 24 * s, y), ln, font=fl, fill=(205, 210, 230, 255)); y += fl.size * 1.3
        return im

    def funnel_bar(self, w, bw_frac, name, desc, color, s):
        bw = int(w * bw_frac); h = int(150 * s)
        fn, fd = font(F_BLACK, 46 * s), font(F_REG, 32 * s)
        im = Image.new("RGBA", (int(w), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        x = (w - bw) / 2
        d.rounded_rectangle([x, 0, x + bw, h - 1], radius=26, fill=color + (255,))
        dl = wrap(desc, fd, bw - 40)
        th = fn.size * 1.15 + len(dl) * fd.size * 1.25
        y = (h - th) / 2
        d.text((w / 2, y), name, font=fn, fill=self.bgc + (255,), anchor="ma"); y += fn.size * 1.15
        for ln in dl:
            d.text((w / 2, y), ln, font=fd, fill=self.bgc + (235,), anchor="ma"); y += fd.size * 1.25
        return im

    def bar_row(self, w, label, frac, txt, color, s):
        fl, fv = font(F_BOLD, 34 * s), font(F_BOLD, 32 * s)
        h = int(110 * s)
        im = Image.new("RGBA", (int(w), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((0, 0), label, font=fl, fill=(235, 238, 250, 255))
        by, bh = 50 * s, 52 * s
        d.rounded_rectangle([0, by, w, by + bh], radius=bh / 2, fill=(255, 255, 255, 25))
        bw = max(bh, (w) * frac)
        d.rounded_rectangle([0, by, bw, by + bh], radius=bh / 2, fill=color + (255,))
        tw = fv.getlength(txt)
        if bw - bh > tw + 20:
            d.text((bw - 24, by + bh / 2), txt, font=fv, fill=self.bgc + (255,), anchor="rm")
        else:
            d.text((bw + 16, by + bh / 2), txt, font=fv, fill=(255, 255, 255, 255), anchor="lm")
        return im

    # ---- scene layouts: return list of (RGBA, x, y)
    def stack(self, ims, gap):
        cw = self.x1 - self.x0
        total = sum(i.height for i in ims) + gap * (len(ims) - 1)
        y = self.y0 + max(0, ((self.y1 - self.y0) - total) / 2)
        out = []
        for im in ims:
            out.append((im, self.x0 + (cw - im.width) / 2, y)); y += im.height + gap
        return out, total

    def layout(self, sc, s):
        cw = self.x1 - self.x0
        t = sc["type"]
        ims, gap = [], 26 * s
        if t == "hook":
            ims = [self.kicker(sc["kicker"], s), self.headline(sc["text"], s, cw, size=(128 if self.vert else 118))]
            gap = 40 * s
        elif t == "quote":
            f = font(F_BLACK, (84 if self.vert else 76) * s)
            ims = [self.kicker(sc["kicker"], s), self.text_el(wrap("\u201C" + sc["text"] + "\u201D", f, cw), f, (255, 255, 255, 255), cw, spacing=1.2)]
            gap = 50 * s
        elif t == "stat":
            fb = font(F_BLACK, (150 if self.vert else 170) * s)
            bl = wrap(sc["big"], fb, cw)
            fc = font(F_REG, (46 if self.vert else 48) * s)
            big = self.text_el(bl, fb, self.acc + (255,), cw, spacing=1.05)
            ims = [self.kicker(sc["kicker"], s), big, self.text_el(wrap(sc["caption"], fc, cw * 0.86), fc, (225, 228, 245, 255), cw)]
            gap = 36 * s
        elif t == "list":
            ims = [self.kicker(sc["kicker"], s), self.headline(sc["headline"], s, cw)]
            for i, (a, b) in enumerate(sc["items"], 1):
                ims.append(self.row_card(cw, i, a, b, s))
        elif t == "compare":
            ims = [self.kicker(sc["kicker"], s), self.headline(sc["headline"], s, cw, size=(84 if self.vert else 70))]
            if self.vert:
                ims.append(self.card(cw, sc["left"]["title"], sc["left"]["lines"], sc["left"]["tone"], s, 34, 44))
                ims.append(self.card(cw, sc["right"]["title"], sc["right"]["lines"], sc["right"]["tone"], s, 34, 44))
            else:
                cwid = (cw - 40) / 2
                a = self.card(cwid, sc["left"]["title"], sc["left"]["lines"], sc["left"]["tone"], s)
                b = self.card(cwid, sc["right"]["title"], sc["right"]["lines"], sc["right"]["tone"], s)
                hh = max(a.height, b.height)
                a = self.card(cwid, sc["left"]["title"], sc["left"]["lines"], sc["left"]["tone"], s, minh=hh)
                b = self.card(cwid, sc["right"]["title"], sc["right"]["lines"], sc["right"]["tone"], s, minh=hh)
                ims.extend([("pair", a, b, cwid)])
        elif t == "funnel":
            ims = [self.kicker(sc["kicker"], s), self.headline(sc["headline"], s, cw)]
            cols = [self.acc, self.acc2, (74, 222, 128)]
            for (nm, ds), fr, c in zip(sc["stages"], [1.0, 0.82, 0.64], cols):
                ims.append(self.funnel_bar(cw, fr, nm, ds, c, s))
        elif t == "bars":
            ims = [self.kicker(sc["kicker"], s), self.headline(sc["headline"], s, cw, size=(84 if self.vert else 70))]
            for lb, fr, tx, g in sc["rows"]:
                ims.append(self.bar_row(cw, lb, fr, tx, self.acc if g == "a" else self.acc2, s))
            fn = font(F_REG, 28 * s)
            ims.append(self.text_el([sc["note"]], fn, (180, 186, 210, 255), cw))
        # flatten pair
        flat = []
        for im in ims:
            if isinstance(im, tuple):
                flat.append(im)
            else:
                flat.append(im)
        # compute stack with pair support
        heights = [(im[1].height if isinstance(im, tuple) else im.height) for im in flat]
        total = sum(heights) + gap * (len(flat) - 1)
        return flat, heights, total, gap

    def card_fit(self, im, h):
        out = Image.new("RGBA", (im.width, int(h)), (0, 0, 0, 0))
        out.paste(im, (0, 0))
        if im.height < h:  # redraw border at full height
            d = ImageDraw.Draw(out)
        return out

    def build_scene(self, sc):
        s = 1.3 if not self.vert else 1.2
        for _ in range(14):
            flat, heights, total, gap = self.layout(sc, s)
            if total <= (self.y1 - self.y0):
                break
            s *= 0.94
        cw = self.x1 - self.x0
        y = self.y0 + max(0, ((self.y1 - self.y0) - total) / 2)
        els = []
        for im, h in zip(flat, heights):
            if isinstance(im, tuple):
                _, a, b, cwid = im
                els.append((a, self.x0, y)); els.append((b, self.x0 + cwid + 40, y))
            else:
                els.append((im, self.x0 + (cw - im.width) / 2, y))
            y += h + gap
        return els

    # ---- special scenes
    def opener(self):
        g = self.v["greet"]; cw = self.x1 - self.x0; els = []
        fw = font(F_BLACK, 170 if not self.vert else 150)
        wl = wrap(g["word"], fw, cw)
        els.append(self.text_el(wl, fw, self.acc + (255,), cw))
        if g["native"]:
            fn = font(F_JA if g["lang"] == "Japanese" else F_KO if g["lang"] == "Korean" else F_BOLD, 96)
            els.append(self.text_el([g["native"]], fn, (255, 255, 255, 255), cw))
        fm = font(F_REG, 44)
        els.append(self.text_el([f'{g["lang"]} for \u201C{g["meaning"]}\u201D'], fm, (215, 220, 240, 255), cw))
        ft = font(F_BOLD, 48 if not self.vert else 46)
        els.append(self.text_el(wrap(self.v["title"], ft, cw * 0.9), ft, (255, 255, 255, 235), cw))
        return self.place(els, 34)

    def outro(self):
        cw = self.x1 - self.x0; els = []
        els.append(self.kicker("Thanks for watching", 1.0))
        fh = font(F_BLACK, 74 if not self.vert else 74)
        els.append(self.text_el(wrap(HANDLE, fh, cw), fh, self.acc + (255,), cw, spacing=1.1))
        ft = font(F_BOLD, 46)
        els.append(self.text_el(wrap(self.v["title"], ft, cw * 0.9), ft, (255, 255, 255, 240), cw))
        fl = font(F_REG, 40)
        els.append(self.text_el(["Follow for more marketing and AI ideas"], fl, (210, 215, 235, 255), cw))
        return self.place(els, 38)

    def place(self, ims, gap):
        cw = self.x1 - self.x0
        total = sum(i.height for i in ims) + gap * (len(ims) - 1)
        y = self.y0 + max(0, ((self.y1 - self.y0) - total) / 2); out = []
        for im in ims:
            out.append((im, self.x0 + (cw - im.width) / 2, y)); y += im.height + gap
        return out


def ease(p): p = clamp(p); return 1 - (1 - p) ** 3

def make_timeline(key, v, cv):
    durs = json.load(open(os.path.join(ROOT, "durations.json")))
    tl = []  # (start, dur, els, narr_file)
    t = 0.0
    tl.append(dict(t0=t, dur=OPENER, els=cv.opener(), wav=None)); t += OPENER
    for i, sc in enumerate(v["scenes"]):
        d = durs[f"{key}_{i:02d}"] + PAD + (0.5 if i == 0 else 0)
        els = cv.build_scene(sc)
        tl.append(dict(t0=t, dur=d, els=els, wav=os.path.join(ROOT, "audio", f"{key}_{i:02d}.wav"), lead=(0.5 if i == 0 else 0)))
        t += d
    tl.append(dict(t0=t, dur=OUTRO, els=cv.outro(), wav=None)); t += OUTRO
    return tl, t

def build_audio(tl, total, path):
    sr = 24000
    buf = np.zeros(int(total * sr) + sr * 400, dtype=np.float32)
    for sc in tl:
        if sc["wav"]:
            with wave.open(sc["wav"]) as w:
                a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
            st = int((sc["t0"] + sc.get("lead", 0)) * sr)
            buf[st:st + len(a)] += a
    buf = buf[:int(total * sr)]
    pk = np.abs(buf).max()
    if pk > 0: buf = buf / pk * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((buf * 32767).astype(np.int16).tobytes())

def render(key, fmt, limit=None):
    v = VIDEOS[key]
    cv = Canvas(fmt, v)
    tl, total = make_timeline(key, v, cv)
    if limit: total = min(total, limit)
    out_dir = os.path.join(ROOT, "..", os.environ.get("OUT_DIR", "output")); os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(ROOT, "tmp"); os.makedirs(tmp, exist_ok=True)
    wavp = os.path.join(tmp, f"{key}_{fmt}.wav")
    build_audio(tl, total, wavp)
    UHD = os.environ.get("UHD") == "1"
    if UHD: name = f"{key}_{'16x9_3840x2160' if fmt == 'h' else '9x16_2160x3840'}"
    else: name = f"{key}_{'16x9_1920x1080' if fmt == 'h' else '9x16_1080x1920'}"
    outp = os.path.abspath(os.path.join(out_dir, name + (".test.mp4" if limit else ".mp4")))
    bgm = ("aevalsrc='0.5*sin(2*PI*110*t)+0.35*sin(2*PI*165*t)+0.3*sin(2*PI*220*t)+0.25*sin(2*PI*277.18*t)':s=24000:d=%f,"
           "lowpass=f=700,tremolo=f=0.15:d=0.5,volume=0.045,afade=t=in:d=2,afade=t=out:st=%f:d=3") % (total, max(0, total - 3))
    vf = (["-vf", ("scale=3840:2160" if fmt == "h" else "scale=2160:3840") + ":flags=lanczos"] if UHD else [])
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{cv.W}x{cv.H}", "-r", str(FPS), "-i", "-",
           "-i", wavp, "-f", "lavfi", "-i", bgm,
           "-filter_complex", "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,aresample=48000[a]",
           "-map", "0:v", "-map", "[a]"] + vf + ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", outp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nf = int(total * FPS)
    cache_key, cache_bytes = None, None
    for n in range(nf):
        t = n / FPS
        sc = next((x for x in tl if x["t0"] <= t < x["t0"] + x["dur"]), tl[-1])
        lt = t - sc["t0"]
        els = sc["els"]
        k = len(els)
        # appearance times
        span = max(0.1, sc["dur"] - 2.4 - sc.get("lead", 0))
        times = []
        for i in range(k):
            if i < 2: times.append(0.15 + i * 0.3 + sc.get("lead", 0) * 0)
            else: times.append(sc.get("lead", 0) + 0.9 + span * 0.6 * (i - 2) / max(1, k - 3) if k > 3 else 1.0 + (i - 2) * 1.5)
        fin = lt < FADE or lt > sc["dur"] - FADE
        settled = all(lt >= ta + 0.6 for ta in times)
        ck = ("S", id(sc)) if (settled and not fin) else None
        if ck is not None and ck == cache_key:
            p.stdin.write(cache_bytes); continue
        frame = cv.bg.copy().convert("RGBA")
        for (im, x, y), ta in zip(els, times):
            e = ease((lt - ta) / ANIM)
            if e <= 0: continue
            dy = (1 - e) * DY
            if e < 1:
                a = im.getchannel("A").point(lambda q, e=e: int(q * e))
                im2 = im.copy(); im2.putalpha(a)
            else:
                im2 = im
            frame.paste(im2, (int(x), int(y + dy)), im2)
        rgb = frame.convert("RGB")
        if fin:
            f_in = clamp(lt / FADE); f_out = clamp((sc["dur"] - lt) / FADE)
            m = min(f_in, f_out)
            rgb = Image.blend(Image.new("RGB", rgb.size, cv.bgc), rgb, m)
        b = rgb.tobytes()
        if ck is not None: cache_key, cache_bytes = ck, b
        else: cache_key = None
        p.stdin.write(b)
    p.stdin.close(); p.wait()
    print("done", outp, round(total, 1), "s")

if __name__ == "__main__":
    lim = float(sys.argv[3]) if len(sys.argv) > 3 else None
    render(sys.argv[1], sys.argv[2], lim)
