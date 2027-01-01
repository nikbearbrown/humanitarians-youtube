#!/usr/bin/env python3
"""Claude-palette plates for The Pre-Test. — 16:9 and 9:16, not photographs."""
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
    src1 = "Yeykelis, Pichai, Cummings, Reeves · arXiv 2408.16073 · 2024"
    fal1 = "76% of main effects is not a conversion rate. Interactions were much weaker."
    src2 = "Brand, Israeli, Ngwe · QME 2026 · Ayelet Israeli, Me Myself and AI"
    fal2 = "A supplement, not a substitute. Fine-tune the same category. Not a new one."
    src3 = "Tsai and Lai · University of Melbourne · arXiv 2609.25677 · 2026"
    fal3 = "Seeing is not perceiving. Calibrate, intervene, deploy. Keep a human panel."

    convo_cards(OUT / "media/B02.png", 3840, 2160, "move 1 · silicon audience",
                "Ask the panel before you buy the media.",
                "Nineteen thousand four hundred unique AI personas. Journal of Marketing experiments.",
                ("19,447 personas",
                 "They re-ran 133 findings from 14 papers. Rapid message testing is the practical claim.",
                 "About 76% of the original main effects."),
                ("not a conversion",
                 "Do not read seventy-six percent as a promise that your ad will convert.",
                 "Interaction effects were much weaker."),
                src1, fal1)
    convo_cards(OUT / "pantry/B02-916.png", 2160, 3840, "move 1 · silicon audience",
                "Ask the panel before you buy.",
                "19,447 unique AI personas.",
                ("19,447 personas",
                 "133 findings from the Journal of Marketing. Rapid message testing.",
                 "About 76% of the original main effects."),
                ("not a conversion",
                 "Do not read 76% as a promise that your ad will convert.",
                 "Interaction effects were much weaker."),
                src1, fal1)
    convo_cards(OUT / "media/B03.png", 3840, 2160, "move 2 · supplement",
                "A score is not a spend.",
                "Harvard and Microsoft. Willingness-to-pay from a language model.",
                ("wrong-signed",
                 "Estimates were sometimes close to human studies, often inaccurate, and in some cases the wrong sign.",
                 "It kind of works."),
                ("not a substitute",
                 "Fine-tuning on prior human surveys from the same category helps. A new category, or a split between groups, does not.",
                 "Supplement. Not a substitute."),
                src2, fal2)
    convo_cards(OUT / "pantry/B03-916.png", 2160, 3840, "move 2 · supplement",
                "A score is not a spend.",
                "Harvard and Microsoft. Willingness-to-pay.",
                ("wrong-signed",
                 "Sometimes close. Often inaccurate. In some cases the wrong sign.",
                 "It kind of works."),
                ("not a substitute",
                 "Fine-tune the same category. Not a new one, and not a split between groups.",
                 "Supplement. Not a substitute."),
                src2, fal2)
    convo_cards(OUT / "media/B04.png", 3840, 2160, "the hard case · a picture",
                "Seeing is not perceiving.",
                "Six canonical visual marketing experiments. Logos, shape, color.",
                ("saw the image",
                 "Every setup passed the easy check: the model could see the picture.",
                 "Manipulation checks passed."),
                ("missed the meaning",
                 "None of the setups reproduced more than two of the six human effects. One reversed the human pattern.",
                 "Only a human panel shows how people will differ."),
                src3, fal3)
    convo_cards(OUT / "pantry/B04-916.png", 2160, 3840, "the hard case · a picture",
                "Seeing is not perceiving.",
                "Six visual marketing experiments.",
                ("saw the image",
                 "Every setup passed the easy check: the model could see the picture.",
                 "Manipulation checks passed."),
                ("missed the meaning",
                 "None of the setups hit more than two of six. One reversed the human pattern.",
                 "Only a human panel shows how people differ."),
                src3, fal3)
    for name in ("B02", "B03", "B04"):
        (OUT / "pantry" / f"{name}.png").write_bytes((OUT / "media" / f"{name}.png").read_bytes())


if __name__ == "__main__":
    main()
