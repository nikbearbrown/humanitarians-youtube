#!/usr/bin/env python3
"""Claude-palette plates for Madison Weekly — Dec 11. 16:9 and 9:16, not screenshots."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PAGE, INK, SOFT, SPARK, BORDER = "#FAF9F5", "#3D3929", "#73705F", "#D97757", "#E5E2D9"
ART = Path("/Users/komalganapathy/Desktop/brutalist.art/runtime/fonts/EB_Garamond/static")
SERIF = str(ART / "EBGaramond-Medium.ttf")
SERIF_I = str(ART / "EBGaramond-Italic.ttf")
SANS = "/System/Library/Fonts/Avenir Next.ttc"
OUT = Path(__file__).resolve().parents[1]


def font(path, size, index=0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", size)


def text(draw, xy, s, f, fill=INK, anchor="lt"):
    draw.text(xy, s, font=f, fill=fill, anchor=anchor)


def plate(w, h):
    im = Image.new("RGB", (w, h), PAGE)
    d = ImageDraw.Draw(im)
    return im, d


def header(d, w, y, kicker, title, sub, sizes):
    fk, ft, fs = (font(SANS, sizes[0], 1), font(SERIF, sizes[1]), font(SERIF, sizes[2]))
    text(d, (w * 0.08, y), kicker.upper(), fk, SOFT)
    text(d, (w * 0.08, y + sizes[0] * 1.8), title, ft, INK)
    text(d, (w * 0.08, y + sizes[0] * 1.8 + sizes[1] * 1.15), sub, fs, SOFT)
    return y + sizes[0] * 1.8 + sizes[1] * 1.15 + sizes[2] * 1.6


def footer(d, w, h, source, falsifier, sizes):
    ff, fi = font(SANS, sizes[0], 1), font(SERIF_I, sizes[1])
    d.line((w * 0.08, h * 0.90, w * 0.92, h * 0.90), fill=BORDER, width=3)
    text(d, (w * 0.08, h * 0.925), source, ff, SOFT)
    text(d, (w * 0.08, h * 0.96), falsifier, fi, SPARK)


def three_stats(path, w, h, kicker, title, sub, rows, source, falsifier, accent=2):
    """rows: (number, label, hedge)"""
    im, d = plate(w, h)
    portrait = h > w
    unit = w if portrait else h
    s = (int(unit * (0.028 if portrait else 0.016)),
         int(unit * (0.052 if portrait else 0.044)),
         int(unit * (0.028 if portrait else 0.022)))
    header(d, w, h * 0.05, kicker, title, sub, s)
    fn = font(SERIF, int(unit * (0.090 if portrait else 0.080)))
    fl = font(SANS, int(unit * (0.024 if portrait else 0.016)), 1)
    fh = font(SERIF, int(unit * (0.028 if portrait else 0.020)))
    if portrait:
        top, bot = h * 0.26, h * 0.86
        gap = (bot - top) / 3
        boxes = [(w * 0.08, top + i * gap, w * 0.92, top + (i + 1) * gap - gap * 0.08) for i in range(3)]
    else:
        left, right = w * 0.08, w * 0.92
        gap = (right - left) / 3
        boxes = [(left + i * gap + gap * 0.04, h * 0.32, left + (i + 1) * gap - gap * 0.04, h * 0.86) for i in range(3)]
    for i, ((x0, y0, x1, y1), row) in enumerate(zip(boxes, rows)):
        hot = i == accent
        d.rectangle([x0, y0, x1, y1], outline=SPARK if hot else BORDER, width=5 if hot else 4)
        cx = (x0 + x1) / 2
        text(d, (cx, y0 + (y1 - y0) * 0.38), row[0], fn, SPARK if hot else INK, "mm")
        text(d, (cx, y0 + (y1 - y0) * 0.68), row[1].upper(), fl, SPARK if hot else INK, "mm")
        text(d, (cx, y0 + (y1 - y0) * 0.84), row[2], fh, SOFT, "mm")
    footer(d, w, h, source, falsifier, (int(unit * (0.018 if portrait else 0.013)),
                                        int(unit * (0.026 if portrait else 0.020))))
    im.save(path)
    print("wrote", path, im.size)


def two_cards(path, w, h, kicker, title, sub, left, right, source, falsifier):
    """left/right: (kicker, heading, lines[])"""
    im, d = plate(w, h)
    portrait = h > w
    unit = w if portrait else h
    s = (int(unit * (0.028 if portrait else 0.018)),
         int(unit * (0.058 if portrait else 0.048)),
         int(unit * (0.030 if portrait else 0.024)))
    header(d, w, h * 0.055, kicker, title, sub, s)
    fk = font(SANS, int(unit * (0.026 if portrait else 0.016)), 1)
    fh = font(SERIF, int(unit * (0.048 if portrait else 0.036)))
    fl = font(SERIF, int(unit * (0.034 if portrait else 0.026)))
    if portrait:
        boxes = [
            (w * 0.08, h * 0.28, w * 0.92, h * 0.56),
            (w * 0.08, h * 0.58, w * 0.92, h * 0.86),
        ]
    else:
        boxes = [
            (w * 0.08, h * 0.32, w * 0.48, h * 0.86),
            (w * 0.52, h * 0.32, w * 0.92, h * 0.86),
        ]
    for (x0, y0, x1, y1), card, accent in zip(boxes, (left, right), (True, False)):
        d.rectangle([x0, y0, x1, y1], outline=SPARK if accent else BORDER, width=5 if accent else 4)
        pad = (x1 - x0) * 0.08
        text(d, (x0 + pad, y0 + (y1 - y0) * 0.10), card[0].upper(), fk, SPARK if accent else SOFT)
        text(d, (x0 + pad, y0 + (y1 - y0) * 0.22), card[1], fh, SPARK if accent else INK)
        ly = y0 + (y1 - y0) * 0.42
        for line in card[2]:
            text(d, (x0 + pad, ly), line, fl, INK)
            ly += (y1 - y0) * 0.14
    footer(d, w, h, source, falsifier, (int(unit * (0.020 if portrait else 0.014)),
                                        int(unit * (0.028 if portrait else 0.022))))
    im.save(path)
    print("wrote", path, im.size)


def main():
    (OUT / "media").mkdir(exist_ok=True)
    (OUT / "pantry").mkdir(exist_ok=True)
    src1 = "VeriScope Status Slide · validated prototype · Dec 2026"
    fal1 = "Training CV is not the external set. Offline. Not a verdict."
    src2 = "Test It Before Apple Does · Gavia 0.6.0 · 26 field photos"
    fal2 = "One MacBook Pro M2 Pro. Not a census of every Mac."
    src3 = "Test It Before Apple Does · Gavia_0.6.0_aarch64.dmg · read-only check"
    fal3 = "A download is not an App Store listing."

    three_stats(OUT / "media/B02.png", 3840, 2160, "receipt 1 · veriscope",
                "Validated. Still offline.",
                "A prioritization aid. Not a fake or real verdict.",
                [("0.990", "training CV", "five-fold, train set"),
                 ("0.965", "external ranking", "5,000 independent records"),
                 ("34.8%", "fake-class recall", "default threshold. too conservative.")],
                src1, fal1, accent=2)
    three_stats(OUT / "pantry/B02-916.png", 2160, 3840, "receipt 1 · veriscope",
                "Validated. Still offline.",
                "Not a fake or real verdict.",
                [("0.990", "training CV", "five-fold, train set"),
                 ("0.965", "external ranking", "5,000 independent records"),
                 ("34.8%", "fake-class recall", "default threshold. too conservative.")],
                src1, fal1, accent=2)
    three_stats(OUT / "media/B03.png", 3840, 2160, "receipt 2 · gavia speed",
                "App Review sets no speed target.",
                "It rejects crashes, drain, and broken rules.",
                [("0.17 s", "one pass, median", "slowest 0.65 s"),
                 ("2.8 s", "tiling on, median", "slowest 5.5 s"),
                 ("~580 MB", "peak memory", "includes 63 MB of photos")],
                src2, fal2, accent=0)
    three_stats(OUT / "pantry/B03-916.png", 2160, 3840, "receipt 2 · gavia speed",
                "No speed target.",
                "Crashes, drain, and broken rules.",
                [("0.17 s", "one pass, median", "slowest 0.65 s"),
                 ("2.8 s", "tiling on, median", "slowest 5.5 s"),
                 ("~580 MB", "peak memory", "includes 63 MB of photos")],
                src2, fal2, accent=0)
    two_cards(OUT / "media/B04.png", 3840, 2160, "receipt 2 · the rules",
              "Three fail. Three pass.",
              "Checked on the real Gavia 0.6.0 download.",
              ("fail · 2.4.5", "Not store-ready.",
               ["no App Sandbox", "a DMG, not a signed package", "its own GitHub updater"]),
              ("pass", "Already in the binary.",
               ["models ship inside the app", "category: utilities", "no private frameworks"]),
              src3, fal3)
    two_cards(OUT / "pantry/B04-916.png", 2160, 3840, "receipt 2 · the rules",
              "Three fail. Three pass.",
              "The real Gavia 0.6.0 download.",
              ("fail · 2.4.5", "Not store-ready.",
               ["no App Sandbox", "a DMG, not a signed package", "its own GitHub updater"]),
              ("pass", "Already in the binary.",
               ["models ship inside the app", "category: utilities", "no private frameworks"]),
              src3, fal3)
    for name in ("B02", "B03", "B04"):
        (OUT / "pantry" / f"{name}.png").write_bytes((OUT / "media" / f"{name}.png").read_bytes())


if __name__ == "__main__":
    main()
