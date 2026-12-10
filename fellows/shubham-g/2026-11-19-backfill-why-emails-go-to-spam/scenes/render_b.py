# -*- coding: utf-8 -*-
"""Brutalist restyle: flat saturated colour, hard black borders, hard shadows, Impact + Consolas.
usage (env OUT_DIR=output_brutalist ANIM=0.16 DY=18 FADE=0.08): render_b.py <key> <h|v>"""
import os, sys
os.environ.setdefault("OUT_DIR", "output_brutalist")
os.environ.setdefault("ANIM", "0.16"); os.environ.setdefault("DY", "18"); os.environ.setdefault("FADE", "0.08")
import numpy as np
from PIL import Image, ImageDraw
import render as R
from render import font, wrap, Canvas, CHIP, HANDLE

FD = "C:/Windows/Fonts/"
R.F_BLACK, R.F_BOLD, R.F_REG = FD + "impact.ttf", FD + "consolab.ttf", FD + "consola.ttf"
IMPACT, MONOB, MONO = R.F_BLACK, R.F_BOLD, R.F_REG
INK, PAPER = (10, 10, 10), (255, 255, 255)
GOOD, BAD = (90, 230, 130), (255, 95, 85)
SH = 12  # hard shadow offset
BW = 6   # border width


def box(d, x0, y0, x1, y1, fill, shadow=True):
    if shadow:
        d.rectangle([x0 + SH, y0 + SH, x1 + SH, y1 + SH], fill=INK + (255,))
    d.rectangle([x0, y0, x1, y1], fill=fill + (255,), outline=INK + (255,), width=BW)


class BCanvas(Canvas):
    def __init__(self, fmt, v):
        super().__init__(fmt, v)
        # brutalist type sizes tweak: Impact is condensed so allow bigger

    def make_bg(self):
        W, H = self.W, self.H
        im = Image.new("RGBA", (W, H), self.acc + (255,))
        d = ImageDraw.Draw(im)
        for x in range(0, W, 120):
            d.line([x, 0, x, H], fill=INK + (28,), width=2)
        for y in range(0, H, 120):
            d.line([0, y, W, y], fill=INK + (28,), width=2)
        d.rectangle([0, 0, W - 1, H - 1], outline=INK + (255,), width=18)
        f = font(MONOB, 30)
        tw = f.getlength(CHIP); cw, ch = tw + 50, 62
        cx = self.x0 if not self.vert else (W - cw) / 2
        cy = 64 if not self.vert else 150
        d.rectangle([cx + 8, cy + 8, cx + cw + 8, cy + ch + 8], fill=PAPER + (255,), outline=INK + (255,), width=4)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=INK + (255,))
        d.text((cx + cw / 2, cy + ch / 2), CHIP, font=f, fill=PAPER + (255,), anchor="mm")
        return im.convert("RGB")

    def text_el(self, lines, f, fill, w, align="center", spacing=1.18, anchor_pad=6):
        return super().text_el(lines, f, INK + (255,), w, align, spacing, anchor_pad)

    def kicker(self, text, s):
        f = font(MONOB, 32 * s)
        t = text.upper(); pad = 18 * s
        w = f.getlength(t) + 2 * pad; h = 56 * s
        im = Image.new("RGBA", (int(w + 4), int(h + 4)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, w, h], fill=INK + (255,))
        d.text((w / 2, h / 2), t, font=f, fill=PAPER + (255,), anchor="mm")
        return im

    def headline(self, text, s, w, size=None):
        size = (size or (96 if self.vert else 78)) * s * 1.12
        f = font(IMPACT, size)
        return self.text_el(wrap(text.upper(), f, w), f, INK, w, spacing=1.05)

    def card(self, w, title, lines, tone, s, fs=38, ts=48, minh=0):
        band = {"good": GOOD, "bad": BAD, "neutral": (255, 230, 80)}[tone]
        ft, fl = font(IMPACT, ts * 1.05 * s), font(MONO, fs * 0.92 * s)
        cwid = w - SH - 4; pad = 30 * s
        tl = wrap(title.upper(), ft, cwid - 2 * pad)
        bl = [wrap(x, fl, cwid - 2 * pad - 34 * s) for x in lines]
        hh = len(tl) * ft.size * 1.15 + 2 * 18 * s
        bh = sum(len(b) * fl.size * 1.35 + 14 * s for b in bl) + pad
        h = int(max(minh - SH - 4, hh + bh + 10))
        im = Image.new("RGBA", (int(w), h + SH + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        box(d, 2, 2, cwid, h, PAPER)
        d.rectangle([2, 2, cwid, 2 + hh], fill=band + (255,), outline=INK + (255,), width=BW)
        y = 2 + 18 * s
        for ln in tl:
            d.text((pad, y), ln, font=ft, fill=INK + (255,)); y += ft.size * 1.15
        y = 2 + hh + 22 * s
        for b in bl:
            d.rectangle([pad, y + fl.size * 0.45 - 7, pad + 14, y + fl.size * 0.45 + 7], fill=INK + (255,))
            for ln in b:
                d.text((pad + 34 * s, y), ln, font=fl, fill=INK + (255,)); y += fl.size * 1.35
            y += 14 * s
        return im

    def row_card(self, w, n, title, desc, s):
        ft, fl = font(IMPACT, 50 * s), font(MONO, 31 * s)
        pad, bd = 26 * s, 90 * s
        cwid = w - SH - 4
        tw = cwid - 2 * pad - bd - 26 * s
        tl, dl = wrap(title.upper(), ft, tw), wrap(desc, fl, tw)
        th = len(tl) * ft.size * 1.1 + len(dl) * fl.size * 1.3
        h = int(max(bd, th) + 2 * pad)
        im = Image.new("RGBA", (int(w), h + SH + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        box(d, 2, 2, cwid, h, PAPER)
        cy = 2 + h / 2
        d.rectangle([2 + pad, cy - bd / 2, 2 + pad + bd, cy + bd / 2], fill=INK + (255,))
        d.text((2 + pad + bd / 2, cy), str(n), font=font(IMPACT, 62 * s), fill=PAPER + (255,), anchor="mm")
        y = cy - th / 2
        for ln in tl:
            d.text((2 + pad + bd + 26 * s, y), ln, font=ft, fill=INK + (255,)); y += ft.size * 1.1
        for ln in dl:
            d.text((2 + pad + bd + 26 * s, y), ln, font=fl, fill=INK + (255,)); y += fl.size * 1.3
        return im

    def funnel_bar(self, w, bw_frac, name, desc, color, s):
        # colour arg from layout is accent-based; map by width to brutalist palette
        fill = {1.0: PAPER, 0.82: INK, 0.64: GOOD}.get(bw_frac, PAPER)
        txt = PAPER if fill == INK else INK
        bw = int((w - SH - 4) * bw_frac); h = int(150 * s) + SH + 4
        fn, fd = font(IMPACT, 54 * s), font(MONO, 30 * s)
        im = Image.new("RGBA", (int(w), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        x = (w - SH - 4 - bw) / 2 + 2
        bh = int(150 * s)
        box(d, x, 2, x + bw, bh, fill)
        dl = wrap(desc, fd, bw - 40)
        th = fn.size * 1.1 + len(dl) * fd.size * 1.25
        y = 2 + (bh - th) / 2
        cxm = x + bw / 2
        d.text((cxm, y), name, font=fn, fill=txt + (255,), anchor="ma"); y += fn.size * 1.1
        for ln in dl:
            d.text((cxm, y), ln, font=fd, fill=txt + (255,), anchor="ma"); y += fd.size * 1.25
        return im

    def bar_row(self, w, label, frac, txt, color, s):
        fl, fv = font(MONOB, 32 * s), font(MONOB, 30 * s)
        h = int(120 * s)
        im = Image.new("RGBA", (int(w), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((2, 0), label, font=fl, fill=INK + (255,))
        by, bh = 46 * s, 56 * s
        cw = w - SH - 4
        d.rectangle([2, by, cw, by + bh], fill=PAPER + (255,), outline=INK + (255,), width=5)
        bw = max(bh, cw * frac)
        fillc = INK if color == self.acc else GOOD
        d.rectangle([2, by, bw, by + bh], fill=fillc + (255,), outline=INK + (255,), width=5)
        tw = fv.getlength(txt)
        if bw - 2 > tw + 40:
            d.text((bw - 20, by + bh / 2), txt, font=fv, fill=(PAPER if fillc == INK else INK) + (255,), anchor="rm")
        else:
            d.text((bw + 16, by + bh / 2), txt, font=fv, fill=INK + (255,), anchor="lm")
        return im

    def opener(self):
        g = self.v["greet"]; cw = self.x1 - self.x0; els = []
        fw = font(IMPACT, 230 if not self.vert else 200)
        els.append(self.text_el(wrap(g["word"].upper(), fw, cw), fw, INK, cw, spacing=1.0))
        if g["native"]:
            path = {"Japanese": R.F_JA, "Korean": R.F_KO, "Chinese": FD + "msyhbd.ttc", "Thai": FD + "LeelawUI.ttf"}.get(g["lang"], FD + "segoeuib.ttf")
            els.append(self.text_el([g["native"]], font(path, 100), INK, cw))
        fm = font(MONOB, 38)
        els.append(self.kicker(f'{g["lang"]} for "{g["meaning"]}"', 1.0))
        ft = font(IMPACT, 60 if not self.vert else 56)
        els.append(self.text_el(wrap(self.v["title"].upper(), ft, cw * 0.92), ft, INK, cw, spacing=1.05))
        return self.place(els, 34)

    def outro(self):
        cw = self.x1 - self.x0; els = [self.kicker("Thanks for watching", 1.0)]
        fh = font(IMPACT, 96 if not self.vert else 92)
        els.append(self.text_el(wrap(HANDLE.upper(), fh, cw), fh, INK, cw, spacing=1.02))
        ft = font(MONOB, 40)
        els.append(self.text_el(wrap(self.v["title"], ft, cw * 0.9), ft, INK, cw))
        els.append(self.kicker(self.v.get("follow", "Follow for more marketing + AI ideas"), 1.0))
        return self.place(els, 38)


R.Canvas = BCanvas

if __name__ == "__main__":
    R.render(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else None)
