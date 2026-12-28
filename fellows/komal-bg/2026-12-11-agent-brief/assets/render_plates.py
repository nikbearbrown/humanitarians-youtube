#!/usr/bin/env python3
"""Claude-palette plates for The Agent Brief. — 16:9 and 9:16, not photographs."""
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


def two_cards(path, w, h, kicker, title, sub, left, right, source, falsifier):
    """left/right: (kicker, heading, lines[])"""
    im, d = plate(w, h)
    portrait = h > w
    unit = h if not portrait else w
    s = (int(unit * (0.018 if not portrait else 0.028)),
         int(unit * (0.048 if not portrait else 0.058)),
         int(unit * (0.024 if not portrait else 0.030)))
    header(d, w, h * 0.055, kicker, title, sub, s)
    fk = font(SANS, int(unit * (0.016 if not portrait else 0.026)), 1)
    fh = font(SERIF, int(unit * (0.036 if not portrait else 0.048)))
    fl = font(SERIF, int(unit * (0.026 if not portrait else 0.034)))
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
    for (x0, y0, x1, y1), card, accent in zip(boxes, (left, right), (False, True)):
        d.rectangle([x0, y0, x1, y1], outline=BORDER, width=4)
        pad = (x1 - x0) * 0.08
        text(d, (x0 + pad, y0 + (y1 - y0) * 0.10), card[0].upper(), fk, SPARK if accent else SOFT)
        text(d, (x0 + pad, y0 + (y1 - y0) * 0.22), card[1], fh, SPARK if accent else INK)
        ly = y0 + (y1 - y0) * 0.42
        for line in card[2]:
            text(d, (x0 + pad, ly), line, fl, INK)
            ly += (y1 - y0) * 0.14
    footer(d, w, h, source, falsifier, (int(unit * (0.014 if not portrait else 0.020)),
                                        int(unit * (0.022 if not portrait else 0.028))))
    im.save(path)
    print("wrote", path, im.size)


def three_cards(path, w, h, kicker, title, sub, cards, source, falsifier, accent=2):
    """cards: list of (kicker, heading, lines[]) — three columns or stacked."""
    im, d = plate(w, h)
    portrait = h > w
    unit = h if not portrait else w
    s = (int(unit * (0.016 if not portrait else 0.026)),
         int(unit * (0.044 if not portrait else 0.052)),
         int(unit * (0.022 if not portrait else 0.028)))
    header(d, w, h * 0.05, kicker, title, sub, s)
    fk = font(SANS, int(unit * (0.014 if not portrait else 0.022)), 1)
    fh = font(SERIF, int(unit * (0.030 if not portrait else 0.040)))
    fl = font(SERIF, int(unit * (0.022 if not portrait else 0.030)))
    if portrait:
        top, bot = h * 0.24, h * 0.86
        gap = (bot - top) / 3
        boxes = [
            (w * 0.08, top + i * gap + gap * 0.04, w * 0.92, top + (i + 1) * gap - gap * 0.06)
            for i in range(3)
        ]
    else:
        left, right = w * 0.08, w * 0.92
        gap = (right - left) / 3
        boxes = [
            (left + i * gap + gap * 0.04, h * 0.32, left + (i + 1) * gap - gap * 0.04, h * 0.86)
            for i in range(3)
        ]
    for i, ((x0, y0, x1, y1), card) in enumerate(zip(boxes, cards)):
        hot = i == accent
        d.rectangle([x0, y0, x1, y1], outline=SPARK if hot else BORDER, width=5 if hot else 4)
        pad = (x1 - x0) * 0.08
        text(d, (x0 + pad, y0 + (y1 - y0) * 0.10), card[0].upper(), fk, SPARK if hot else SOFT)
        text(d, (x0 + pad, y0 + (y1 - y0) * 0.26), card[1], fh, SPARK if hot else INK)
        ly = y0 + (y1 - y0) * 0.48
        for line in card[2]:
            text(d, (x0 + pad, ly), line, fl, INK)
            ly += (y1 - y0) * 0.16
    footer(d, w, h, source, falsifier, (int(unit * (0.013 if not portrait else 0.018)),
                                        int(unit * (0.020 if not portrait else 0.026))))
    im.save(path)
    print("wrote", path, im.size)


def main():
    (OUT / "media").mkdir(exist_ok=True)
    (OUT / "pantry").mkdir(exist_ok=True)
    src1 = "Aga Murdoch | AI Training · Custom GPTs Explained · YouTube 2025"
    fal1 = "May require a paid ChatGPT plan. Not a census."
    src2 = "Data Science Basics | AI · Claude Projects · YouTube 2026"
    fal2 = "A demo bakery. Not a client case."
    src3 = "The AI Productivity Coach · Gemini Full Tutorial · YouTube 2026"
    fal3 = "One tutorial walkthrough. Not every Gem."

    gpt = [
        ("1 · instructions", "Write the person.",
         ["persona", "tone", "do and don't"]),
        ("2 · knowledge", "Upload the house.",
         ["style guide", "brand voice", "files you already have"]),
        ("3 · no code", "Configure. Save.",
         ["no API", "no coding", "share with the team"]),
    ]
    gem = [
        ("1 · name", "Name the Gem.",
         ["one job", "one voice", "saved once"]),
        ("2 · instructions", "Direct. Practical.",
         ["jargon-free", "short sentences", "no hype"]),
        ("3 · knowledge", "Attach the docs.",
         ["brand files", "then test", "same brief"]),
    ]

    three_cards(OUT / "media/B02.png", 3840, 2160, "desk 1 · custom gpt",
                "No coding. A written person.",
                "Instructions, knowledge, save. That is the personality file.",
                gpt, src1, fal1, accent=2)
    three_cards(OUT / "pantry/B02-916.png", 2160, 3840, "desk 1 · custom gpt",
                "No coding.",
                "Instructions, knowledge, save.",
                gpt, src1, fal1, accent=2)
    two_cards(OUT / "media/B03.png", 3840, 2160, "desk 2 · claude project",
              "Same prompt. Two rooms.",
              "Outside the project it is generic. Inside, it follows the house.",
              ("outside · blank chat", "Generic spring menu.",
               ["no house", "no bans", "the average"]),
              ("inside · Sunrise Bakery", "Never corporate jargon.",
               ["tone + audience", "brand guide uploaded", "demo, not a client"]),
              src2, fal2)
    two_cards(OUT / "pantry/B03-916.png", 2160, 3840, "desk 2 · claude project",
              "Same prompt. Two rooms.",
              "Outside generic. Inside the house.",
              ("outside · blank chat", "Generic spring menu.",
               ["no house", "no bans", "the average"]),
              ("inside · Sunrise Bakery", "Never corporate jargon.",
               ["tone + audience", "brand guide uploaded", "demo, not a client"]),
              src2, fal2)
    three_cards(OUT / "media/B04.png", 3840, 2160, "desk 3 · gemini gem",
                "Third desk. Same brief.",
                "Name it. Write instructions. Attach knowledge. Test.",
                gem, src3, fal3, accent=1)
    three_cards(OUT / "pantry/B04-916.png", 2160, 3840, "desk 3 · gemini gem",
                "Third desk.",
                "Name. Instructions. Knowledge.",
                gem, src3, fal3, accent=1)
    for name in ("B02", "B03", "B04"):
        (OUT / "pantry" / f"{name}.png").write_bytes((OUT / "media" / f"{name}.png").read_bytes())


if __name__ == "__main__":
    main()
