#!/usr/bin/env python3
"""Claude-palette plates for The House Voice. — 16:9 and 9:16, not photographs."""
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


def vbars(path, w, h, kicker, title, sub, rows, source, falsifier, accent=0):
    im, d = plate(w, h)
    s = (int(h * 0.018), int(h * 0.055), int(h * 0.028)) if w > h else (int(w * 0.028), int(w * 0.072), int(w * 0.036))
    top = header(d, w, h * 0.07, kicker, title, sub, s)
    max_v = max(r[1] for r in rows) or 1
    n = len(rows)
    plot_t, plot_b = top + h * 0.04, h * 0.82
    plot_l, plot_r = w * 0.10, w * 0.90
    gap = (plot_r - plot_l) / n
    bar_w = gap * (0.62 if n <= 2 else 0.48)
    fl = font(SANS, int(h * 0.020), 1)
    fv = font(SERIF, int(h * 0.038))
    for i, (label, value, display) in enumerate(rows):
        x = plot_l + i * gap + (gap - bar_w) / 2
        bh = (value / max_v) * (plot_b - plot_t) * 0.92
        y = plot_b - bh
        d.rectangle([x, y, x + bar_w, plot_b], fill=SPARK if i == accent else INK)
        text(d, (x + bar_w / 2, y - h * 0.018), display, fv, INK, "mb")
        words = label.split()
        ly = plot_b + h * 0.016
        lines = [" ".join(words[:1]), " ".join(words[1:])] if len(words) > 1 else [label]
        for line in lines:
            if line:
                text(d, (x + bar_w / 2, ly), line.upper(), fl, SPARK if i == accent else INK, "mt")
                ly += int(h * 0.022)
    d.rectangle([plot_l, plot_b, plot_r, plot_b + 3], fill=INK)
    footer(d, w, h, source, falsifier, (int(h * 0.016), int(h * 0.024)))
    im.save(path)
    print("wrote", path, im.size)


def hbars(path, w, h, kicker, title, sub, rows, source, falsifier, accent=0):
    im, d = plate(w, h)
    s = (int(w * 0.032), int(w * 0.070), int(w * 0.034))
    top = header(d, w, h * 0.06, kicker, title, sub, s)
    max_v = max(r[1] for r in rows) or 1
    n = len(rows)
    plot_t, plot_b = top + h * 0.02, h * 0.82
    plot_l, plot_r = w * 0.10, w * 0.90
    row_h = (plot_b - plot_t) / n
    fl = font(SANS, int(w * 0.030), 1)
    fv = font(SERIF, int(w * 0.048))
    for i, (label, value, display) in enumerate(rows):
        y0 = plot_t + i * row_h
        text(d, (plot_l, y0 + row_h * 0.12), label.upper(), fl, SPARK if i == accent else INK)
        bar_top = y0 + row_h * 0.38
        bar_h = row_h * 0.32
        bw = (value / max_v) * (plot_r - plot_l) * 0.92
        d.rectangle([plot_l, bar_top, plot_l + bw, bar_top + bar_h], fill=SPARK if i == accent else INK)
        text(d, (plot_l + bw + w * 0.02, bar_top + bar_h / 2), display, fv, INK, "lm")
    footer(d, w, h, source, falsifier, (int(w * 0.022), int(w * 0.032)))
    im.save(path)
    print("wrote", path, im.size)


def one_number(path, w, h, kicker, title, sub, number, caption, source, falsifier):
    im, d = plate(w, h)
    portrait = h > w
    unit = h if not portrait else w
    s = (int(unit * (0.018 if not portrait else 0.032)),
         int(unit * (0.055 if not portrait else 0.070)),
         int(unit * (0.028 if not portrait else 0.034)))
    header(d, w, h * 0.07, kicker, title, sub, s)
    fn = font(SERIF, int(h * 0.22 if not portrait else w * 0.22))
    fc = font(SANS, int(unit * (0.028 if not portrait else 0.040)), 1)
    text(d, (w * 0.50, h * 0.52), number, fn, SPARK, "mm")
    text(d, (w * 0.50, h * 0.72), caption.upper(), fc, INK, "mt")
    footer(d, w, h, source, falsifier, (int(unit * (0.016 if not portrait else 0.022)),
                                        int(unit * (0.024 if not portrait else 0.032))))
    im.save(path)
    print("wrote", path, im.size)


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


def main():
    (OUT / "media").mkdir(exist_ok=True)
    (OUT / "pantry").mkdir(exist_ok=True)
    drop = [
        ("lexical", 15, "−15%"),
        ("syntactic", 12, "−12%"),
        ("semantic", 2, "−2%"),
        ("language style", 3, "−3%"),
    ]
    src1 = "Liu · EMAC 2026 · Italy ChatGPT ban · restaurant Instagram"
    fal1 = "Restaurants. Not a census of every brand."
    src2 = "Liu · EMAC 2026 · average likes, business-week, log spec"
    fal2 = "Posting slowed. Distinct is not always more sales."
    src3 = "Mailchimp Content Style Guide · Liquid Death public slogan"
    fal3 = "Published voice. Not an AI case study."

    vbars(OUT / "media/B02.png", 3840, 2160, "chart 1 · similarity", "The tool gone. The copy less alike.",
          "Relative drop in Instagram similarity during Italy's ChatGPT ban.", drop, src1, fal1, accent=0)
    hbars(OUT / "pantry/B02-916.png", 2160, 3840, "chart 1 · similarity", "Copy got less alike.",
          "Relative drop in Instagram similarity during Italy's ChatGPT ban.", drop, src1, fal1, accent=0)
    one_number(OUT / "media/B03.png", 3840, 2160, "chart 2 · likes", "Less alike. More likes.",
               "Same paper, same window.", "+3.5%", "average likes during the ban", src2, fal2)
    one_number(OUT / "pantry/B03-916.png", 2160, 3840, "chart 2 · likes", "More likes.",
               "Same paper, same window.", "+3.5%", "average likes during the ban", src2, fal2)
    two_cards(OUT / "media/B04.png", 3840, 2160, "specimen · two houses", "Written down. Not an adjective.",
              "Opposite registers. A model cannot act on “be professional.”",
              ("Mailchimp · published guide", "Voice stays. Tone changes.",
               ["plainspoken", "genuine", "dry humor"]),
              ("Liquid Death · public slogan", "Murder Your Thirst.",
               ["opposite register", "short, declared", "not “professional”"]),
              src3, fal3)
    two_cards(OUT / "pantry/B04-916.png", 2160, 3840, "specimen · two houses", "Written down.",
              "Opposite registers. Not “be professional.”",
              ("Mailchimp · published guide", "Voice stays. Tone changes.",
               ["plainspoken", "genuine", "dry humor"]),
              ("Liquid Death · public slogan", "Murder Your Thirst.",
               ["opposite register", "short, declared", "not “professional”"]),
              src3, fal3)
    for name in ("B02", "B03", "B04"):
        (OUT / "pantry" / f"{name}.png").write_bytes((OUT / "media" / f"{name}.png").read_bytes())


if __name__ == "__main__":
    main()
