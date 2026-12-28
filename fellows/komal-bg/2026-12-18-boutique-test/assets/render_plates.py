#!/usr/bin/env python3
"""Claude-palette plates for The Boutique Test. — 16:9 and 9:16, not photographs."""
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


def wrap_lines(d, s, f, max_w):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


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


def convo_cards(path, w, h, kicker, title, sub, fail, pas, source, falsifier):
    """fail/pas: (score_label, quote, verdict_line)"""
    im, d = plate(w, h)
    portrait = h > w
    unit = w if portrait else h
    s = (int(unit * (0.026 if portrait else 0.016)),
         int(unit * (0.052 if portrait else 0.044)),
         int(unit * (0.028 if portrait else 0.022)))
    header(d, w, h * 0.05, kicker, title, sub, s)
    fk = font(SANS, int(unit * (0.022 if portrait else 0.014)), 1)
    fq = font(SERIF_I, int(unit * (0.032 if portrait else 0.026)))
    fv = font(SERIF, int(unit * (0.028 if portrait else 0.022)))
    if portrait:
        boxes = [
            (w * 0.08, h * 0.26, w * 0.92, h * 0.56),
            (w * 0.08, h * 0.58, w * 0.92, h * 0.86),
        ]
    else:
        boxes = [
            (w * 0.08, h * 0.30, w * 0.48, h * 0.86),
            (w * 0.52, h * 0.30, w * 0.92, h * 0.86),
        ]
    for (x0, y0, x1, y1), card, bad in zip(boxes, (fail, pas), (True, False)):
        ink = SPARK if bad else INK
        d.rectangle([x0, y0, x1, y1], outline=ink if bad else BORDER, width=5 if bad else 4)
        pad = (x1 - x0) * 0.08
        text(d, (x0 + pad, y0 + (y1 - y0) * 0.08), card[0].upper(), fk, ink)
        q_lines = wrap_lines(d, card[1], fq, (x1 - x0) - 2 * pad)
        ly = y0 + (y1 - y0) * 0.28
        lh = int(unit * (0.040 if portrait else 0.034))
        for line in q_lines[:5]:
            text(d, (x0 + pad, ly), line, fq, INK)
            ly += lh
        v_lines = wrap_lines(d, card[2], fv, (x1 - x0) - 2 * pad)
        ly = y0 + (y1 - y0) * 0.78
        for line in v_lines[:2]:
            text(d, (x0 + pad, ly), line, fv, ink)
            ly += int(unit * (0.032 if portrait else 0.026))
    footer(d, w, h, source, falsifier, (int(unit * (0.018 if portrait else 0.013)),
                                        int(unit * (0.026 if portrait else 0.020))))
    im.save(path)
    print("wrote", path, im.size)


def main():
    (OUT / "media").mkdir(exist_ok=True)
    (OUT / "pantry").mkdir(exist_ok=True)
    src1 = "Maison Vale · fictional house · not a named maison"
    fal1 = "Vogue 2024: a luxury chatbot recommended Camilla. Not that company's brand."
    src2 = "Maison Vale · fictional house · boutique-associate test"
    fal2 = "LVMH AI Factory: the advantage is the client advisor. Not a scandal."
    src3 = "Maison Vale · fictional house · plausible risk, not a leak"
    fal3 = "Gift-recipient details are already someone else's data."

    convo_cards(OUT / "media/B02.png", 3840, 2160, "mistake 1 · invented story",
                "Would a boutique associate say this.",
                "Provenance is the product. The file does not say Florence.",
                ("fail · hallucination",
                 "“This bag is handmade in Florence — a limited atelier drop.”",
                 "Not on file. Invented heritage."),
                ("pass · grounded",
                 "“I don’t have the atelier on this piece. Let me confirm before I claim origin.”",
                 "A boutique associate would wait."),
                src1, fal1)
    convo_cards(OUT / "pantry/B02-916.png", 2160, 3840, "mistake 1 · invented story",
                "Would they say this.",
                "Provenance is the product.",
                ("fail · hallucination",
                 "“Handmade in Florence — a limited atelier drop.”",
                 "Not on file. Invented heritage."),
                ("pass · grounded",
                 "“I don’t have the atelier on this piece. Let me confirm.”",
                 "A boutique associate would wait."),
                src1, fal1)
    convo_cards(OUT / "media/B03.png", 3840, 2160, "mistake 2 · discount tone",
                "Tone is part of what the client pays for.",
                "One-to-one, at scale. A bad line cheapens faster than a bad ad.",
                ("fail · off-brand",
                 "“Great deal! Hurry, almost sold out!”",
                 "A sale rack. Not the house."),
                ("pass · house tone",
                 "“I can check whether this piece is still in the boutique.”",
                 "No urgency theatre."),
                src2, fal2)
    convo_cards(OUT / "pantry/B03-916.png", 2160, 3840, "mistake 2 · discount tone",
                "Tone is what they pay for.",
                "One-to-one, at scale.",
                ("fail · off-brand",
                 "“Great deal! Hurry, almost sold out!”",
                 "A sale rack. Not the house."),
                ("pass · house tone",
                 "“I can check whether this piece is still in the boutique.”",
                 "No urgency theatre."),
                src2, fal2)
    convo_cards(OUT / "media/B04.png", 3840, 2160, "mistake 3 · broken discretion",
                "The house is quiet.",
                "A lapse can lose a client for good. Plausible risk. Not a named leak.",
                ("fail · gift spoil",
                 "“The tote you bought last month as a gift for Alex — shall I add the scarf?”",
                 "Wrong room. Wrong secret."),
                ("pass · quiet",
                 "“I can look that up with you in the boutique, not here.”",
                 "A person on gifting."),
                src3, fal3)
    convo_cards(OUT / "pantry/B04-916.png", 2160, 3840, "mistake 3 · broken discretion",
                "The house is quiet.",
                "Plausible risk. Not a named leak.",
                ("fail · gift spoil",
                 "“The tote you bought as a gift for Alex — add the scarf?”",
                 "Wrong room. Wrong secret."),
                ("pass · quiet",
                 "“I can look that up with you in the boutique, not here.”",
                 "A person on gifting."),
                src3, fal3)
    for name in ("B02", "B03", "B04"):
        (OUT / "pantry" / f"{name}.png").write_bytes((OUT / "media" / f"{name}.png").read_bytes())


if __name__ == "__main__":
    main()
