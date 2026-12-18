#!/usr/bin/env python3
"""Claude-palette plates for Madison Weekly — Dec 18. 16:9 and 9:16, not screenshots."""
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


def four_stats(path, w, h, kicker, title, sub, rows, source, falsifier, accent=2):
    """rows: four (number, label, hedge). 2x2 grid."""
    im, d = plate(w, h)
    portrait = h > w
    unit = w if portrait else h
    s = (int(unit * (0.026 if portrait else 0.016)),
         int(unit * (0.048 if portrait else 0.042)),
         int(unit * (0.026 if portrait else 0.022)))
    header(d, w, h * 0.05, kicker, title, sub, s)
    fn = font(SERIF, int(unit * (0.078 if portrait else 0.070)))
    fl = font(SANS, int(unit * (0.022 if portrait else 0.015)), 1)
    fh = font(SERIF, int(unit * (0.024 if portrait else 0.018)))
    left, right = w * 0.08, w * 0.92
    top, bot = h * 0.28, h * 0.86
    gap_x, gap_y = (right - left) * 0.04, (bot - top) * 0.06
    cell_w = (right - left - gap_x) / 2
    cell_h = (bot - top - gap_y) / 2
    boxes = []
    for r in range(2):
        for c in range(2):
            x0 = left + c * (cell_w + gap_x)
            y0 = top + r * (cell_h + gap_y)
            boxes.append((x0, y0, x0 + cell_w, y0 + cell_h))
    for i, ((x0, y0, x1, y1), row) in enumerate(zip(boxes, rows)):
        hot = i == accent
        d.rectangle([x0, y0, x1, y1], outline=SPARK if hot else BORDER, width=5 if hot else 4)
        cx = (x0 + x1) / 2
        text(d, (cx, y0 + (y1 - y0) * 0.38), row[0], fn, SPARK if hot else INK, "mm")
        text(d, (cx, y0 + (y1 - y0) * 0.66), row[1].upper(), fl, SPARK if hot else INK, "mm")
        text(d, (cx, y0 + (y1 - y0) * 0.82), row[2], fh, SOFT, "mm")
    footer(d, w, h, source, falsifier, (int(unit * (0.018 if portrait else 0.013)),
                                        int(unit * (0.024 if portrait else 0.018))))
    im.save(path)
    print("wrote", path, im.size)


def three_stats(path, w, h, kicker, title, sub, rows, source, falsifier, accent=2):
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
    src1 = "Gavia-test-checklist-2026-12-14.xlsx · counted from cells"
    fal1 = "61 of 67 ticked is not 56 of 67 passed."
    src2 = "Click Every Button · Issues #1 and #2 · Gavia 0.7.0"
    fal2 = "Four in work this week. Not closed. Update next week."
    src3 = "VeriScope brief · TwiBot-20 · ten-platform review"
    fal3 = "A public bot set is not live Instagram."

    four_stats(OUT / "media/B02.png", 3840, 2160, "receipt 1 · gavia 0.7.0",
               "Ticked off is not passed.",
               "Sixty-seven features. Driven through the installed app.",
               [("56", "passed", "as expected"),
                ("3", "caveats", "worked, with a note"),
                ("2", "failed", "Vegnet water · Use default"),
                ("6", "not tested", "person or newer than 0.7.0")],
               src1, fal1, accent=2)
    four_stats(OUT / "pantry/B02-916.png", 2160, 3840, "receipt 1 · gavia 0.7.0",
               "Ticked off is not passed.",
               "Sixty-seven features. Installed app.",
               [("56", "passed", "as expected"),
                ("3", "caveats", "worked, with a note"),
                ("2", "failed", "Vegnet water · Use default"),
                ("6", "not tested", "person or newer than 0.7.0")],
               src1, fal1, accent=2)
    two_cards(OUT / "media/B03.png", 3840, 2160, "receipt 1 · two fails",
              "Four issues in work.",
              "The sheet logs six. Four are this week's. Update next week.",
              ("fail · issue 2", "Vegnet on open water.",
               ["drone photo, two loons", "Common reed 43% and 30%", "threshold 0.25 lets weak boxes through"]),
              ("fail · issue 1", "Use default nested the library.",
               ["lands in Gavia/Gavia", "Finder .DS_Store looks not empty", "Settings still says not default"]),
              src2, fal2)
    two_cards(OUT / "pantry/B03-916.png", 2160, 3840, "receipt 1 · two fails",
              "Four issues in work.",
              "Not closed. Update next week.",
              ("fail · issue 2", "Vegnet on open water.",
               ["drone photo, two loons", "Common reed 43% and 30%", "threshold 0.25"]),
              ("fail · issue 1", "Use default nested the library.",
               ["lands in Gavia/Gavia", "Finder .DS_Store", "still says not default"]),
              src2, fal2)
    three_stats(OUT / "media/B04.png", 3840, 2160, "receipt 2 · veriscope",
                "Working prototype. Not production.",
                "A review aid. Not a fake or real verdict.",
                [("11,826", "labeled accounts", "TwiBot-20. not live Instagram."),
                 ("10", "platforms reviewed", "all account-level, rule-based."),
                 ("0", "live fetch", "approved data still open.")],
                src3, fal3, accent=2)
    three_stats(OUT / "pantry/B04-916.png", 2160, 3840, "receipt 2 · veriscope",
                "Not production.",
                "Not a fake or real verdict.",
                [("11,826", "labeled accounts", "TwiBot-20. not live Instagram."),
                 ("10", "platforms reviewed", "all account-level, rule-based."),
                 ("0", "live fetch", "approved data still open.")],
                src3, fal3, accent=2)
    for name in ("B02", "B03", "B04"):
        (OUT / "pantry" / f"{name}.png").write_bytes((OUT / "media" / f"{name}.png").read_bytes())


if __name__ == "__main__":
    main()
