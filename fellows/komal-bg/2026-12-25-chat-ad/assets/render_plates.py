#!/usr/bin/env python3
"""Claude-palette plates for The Chat Ad. — 16:9 and 9:16, not photographs."""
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
    src1 = "OpenAI · Testing ads in ChatGPT · Feb 2026 · Episode 13"
    fal1 = "OpenAI says the ad does not write the answer. Advertisers do not see chats."
    src2 = "Tang, Sun, Curran, Schaub, Shin · IMWUT 2025 · Ads that Talk Back"
    fal2 = "179 people. About 35% thought they could detect an advertisement."
    src3 = "Zelch, Hagen, Potthast · CHIIR 2024 · native ads in generated search"
    fal3 = "175 people. More than half missed the placement when they did not expect ads."

    convo_cards(OUT / "media/B02.png", 3840, 2160, "how 1 · matching",
                "The ad sits under the answer.",
                "Labeled. Separate. Picked from this chat.",
                ("labeled box",
                 "Sponsored, below the answer. A recipe chat can pull a meal-kit ad.",
                 "This chat, past chats, past ad clicks."),
                ("kept private",
                 "Advertisers do not see the conversation. OpenAI says the ad does not write the answer.",
                 "Matching. Not injecting."),
                src1, fal1)
    convo_cards(OUT / "pantry/B02-916.png", 2160, 3840, "how 1 · matching",
                "The ad sits under the answer.",
                "Labeled. Separate. Picked from this chat.",
                ("labeled box",
                 "Sponsored, below the answer. Recipe chat → meal-kit ad.",
                 "This chat, past chats, past ad clicks."),
                ("kept private",
                 "Advertisers do not see the chat. The ad does not write the answer.",
                 "Matching. Not injecting."),
                src1, fal1)
    convo_cards(OUT / "media/B03.png", 3840, 2160, "how 2 · injecting",
                "The brand lives in the sentence.",
                "University of Michigan, 2025. Not OpenAI's live product.",
                ("179 people",
                 "Personalized product mentions woven into the chatbot's reply. People noticed brands.",
                 "Only about 35% thought they could detect an ad."),
                ("after the reveal",
                 "People rated those replies a bit higher, then bristled when they learned they had been advertised to.",
                 "A sponsored icon in the corner did little."),
                src2, fal2)
    convo_cards(OUT / "pantry/B03-916.png", 2160, 3840, "how 2 · injecting",
                "The brand lives in the sentence.",
                "Michigan, 2025. Not OpenAI's live product.",
                ("179 people",
                 "Product mentions woven into the reply. People noticed brands.",
                 "About 35% thought they could detect an ad."),
                ("after the reveal",
                 "Rated a bit higher, then bristled when they learned it was an ad.",
                 "A sponsored icon did little."),
                src2, fal2)
    convo_cards(OUT / "media/B04.png", 3840, 2160, "native search · 2024",
                "When they were not expecting ads, more than half missed.",
                "Generated search answers with brand names slipped in.",
                ("175 people",
                 "GPT-4 and You Chat blended brand names into the passage. Not a labeled box.",
                 "Native advertising in a reply."),
                ("two hows",
                 "Matching: a box under the answer. Injecting: a brand inside the sentence.",
                 "OpenAI's live test is matching."),
                src3, fal3)
    convo_cards(OUT / "pantry/B04-916.png", 2160, 3840, "native search · 2024",
                "More than half missed.",
                "Brand names slipped into generated search.",
                ("175 people",
                 "GPT-4 and You Chat blended brands into the passage.",
                 "Native advertising in a reply."),
                ("two hows",
                 "Matching: a box under the answer. Injecting: a brand in the sentence.",
                 "OpenAI's live test is matching."),
                src3, fal3)
    for name in ("B02", "B03", "B04"):
        (OUT / "pantry" / f"{name}.png").write_bytes((OUT / "media" / f"{name}.png").read_bytes())


if __name__ == "__main__":
    main()
