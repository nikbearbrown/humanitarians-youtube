#!/usr/bin/env python3
"""Claude-palette teaching plates for Madison Weekly — Dec 4. 16:9 and 9:16."""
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


def wrap(d, xy, s, f, fill, max_w, line_h, anchor="lt"):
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
    x, y = xy
    for i, line in enumerate(lines):
        text(d, (x, y + i * line_h), line, f, fill, anchor)
    return len(lines)


def two_cards(path, w, h, kicker, title, sub, left, right, source, falsifier, accent="right"):
    im, d = plate(w, h)
    portrait = h > w
    unit = w if portrait else h
    s = (int(unit * (0.032 if portrait else 0.018)),
         int(unit * (0.070 if portrait else 0.055)),
         int(unit * (0.034 if portrait else 0.028)))
    top = header(d, w, h * (0.055 if portrait else 0.07), kicker, title, sub, s)
    fl = font(SANS, int(unit * (0.028 if portrait else 0.018)), 1)
    fh = font(SERIF, int(unit * (0.048 if portrait else 0.042)))
    fb = font(SERIF, int(unit * (0.032 if portrait else 0.026)))
    pad = w * 0.08
    gap = w * 0.03
    if portrait:
        card_w = w - 2 * pad
        avail = h * 0.88 - top
        card_h = (avail - gap) / 2
        boxes = [(pad, top + h * 0.01, pad + card_w, top + h * 0.01 + card_h),
                 (pad, top + h * 0.01 + card_h + gap, pad + card_w, top + h * 0.01 + 2 * card_h + gap)]
    else:
        card_w = (w - 2 * pad - gap) / 2
        card_h = h * 0.82 - top
        y0 = top + h * 0.02
        boxes = [(pad, y0, pad + card_w, y0 + card_h),
                 (pad + card_w + gap, y0, pad + 2 * card_w + gap, y0 + card_h)]
    cards = (left, right)
    for i, ((x0, y0, x1, y1), card) in enumerate(zip(boxes, cards)):
        ink = SPARK if (accent == "right" and i == 1) or (accent == "left" and i == 0) else INK
        d.rounded_rectangle([x0, y0, x1, y1], radius=int(unit * 0.012), outline=BORDER, width=4)
        d.rectangle([x0, y0, x0 + 10, y1], fill=ink)
        text(d, (x0 + w * 0.03, y0 + h * 0.03), card[0].upper(), fl, ink)
        text(d, (x0 + w * 0.03, y0 + h * 0.08), card[1], fh, INK)
        wrap(d, (x0 + w * 0.03, y0 + h * 0.18), card[2], fb, SOFT,
             max_w=(x1 - x0) - w * 0.06, line_h=int(unit * (0.040 if portrait else 0.032)))
    footer(d, w, h, source, falsifier, (int(unit * (0.022 if portrait else 0.016)),
                                        int(unit * (0.032 if portrait else 0.024))))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    print("wrote", path, im.size)


def main():
    src = "Madison project brief · VeriScope prototype · Dec 2026"
    (OUT / "media").mkdir(exist_ok=True)
    (OUT / "pantry").mkdir(exist_ok=True)
    two_cards(
        OUT / "media/B02.png", 3840, 2160,
        "plate 1 · train path",
        "Two models. One is in the dashboard.",
        "Trained after public fake and genuine datasets, cleaning, and profile-level signals.",
        ("Logistic Regression", "Trained.", "A linear classifier on the same profile-level signals. Trained. Not the dashboard model."),
        ("Random Forest", "In the dashboard.", "Performed best in cross-validation. That is why the dashboard uses it."),
        src, "Best in cross-validation is not a live Instagram score.", accent="right")
    two_cards(
        OUT / "pantry/B02-916.png", 2160, 3840,
        "plate 1 · train path",
        "Two models. One in the dashboard.",
        "Public fake and genuine sets. Profile-level signals.",
        ("Logistic Regression", "Trained.", "Same signals. Not the dashboard model."),
        ("Random Forest", "In the dashboard.", "Won cross-validation. That is why it is in use."),
        src, "Best in CV is not a live Instagram score.", accent="right")
    two_cards(
        OUT / "media/B03.png", 3840, 2160,
        "plate 2 · prototype",
        "A dashboard is not live Instagram.",
        "FastAPI health and scoring. Streamlit on top. Temporary name: VeriScope.",
        ("On one account", "Risk, metrics, evidence.", "Username label and profile signals in. Suspicious-pattern risk, account metrics, engagement evidence, and the model's limits out."),
        ("On a batch", "CSV and Excel.", "Batch auditing, WebAIM contrast work, and a product identity. Still offline. Still a temporary name."),
        src, "A dashboard is not live fetch.", accent="right")
    two_cards(
        OUT / "pantry/B03-916.png", 2160, 3840,
        "plate 2 · prototype",
        "A dashboard is not live Instagram.",
        "FastAPI plus Streamlit. Temporary name: VeriScope.",
        ("On one account", "Risk, metrics, evidence.", "Signals in. Risk, metrics, evidence, and limits out."),
        ("On a batch", "CSV and Excel.", "Batch audit and contrast work. Still offline."),
        src, "A dashboard is not live fetch.", accent="right")
    two_cards(
        OUT / "media/B04.png", 3840, 2160,
        "plate 3 · ranking vs catch",
        "A ranking score is not a catch rate.",
        "External test: a separate 5,000-record Hugging Face set.",
        ("Ranking", "0.965 ROC-AUC.", "Strong ranking on the external set. Five-fold cross-validation on the training benchmark came first."),
        ("Fake class", "34.8% caught.", "Default threshold. Too conservative. Not a definitive judgment. Next: calibrate on representative validation data."),
        src, "Thirty-four point eight percent is not a verdict.", accent="right")
    two_cards(
        OUT / "pantry/B04-916.png", 2160, 3840,
        "plate 3 · ranking vs catch",
        "Ranking is not a catch rate.",
        "External set: 5,000 Hugging Face records.",
        ("Ranking", "0.965 ROC-AUC.", "Strong ranking on the external set."),
        ("Fake class", "34.8% caught.", "Default threshold. Too conservative. Not a verdict."),
        src, "Thirty-four point eight percent is not a verdict.", accent="right")
    for name in ("B02", "B03", "B04"):
        (OUT / "pantry" / f"{name}.png").write_bytes((OUT / "media" / f"{name}.png").read_bytes())


if __name__ == "__main__":
    main()
