#!/usr/bin/env python3
"""Madison Weekly — Jan 1 plates. 16:9 Excel/HTML frames + 9:16 companions, not a crop."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PAGE, INK, SOFT, RED, BORDER = "#FBFBF9", "#121715", "#5A6461", "#B3262E", "#D8DCD9"
PASS, FAIL, FIXED, NT = "#1E5E52", "#B3262E", "#1F4E79", "#5A6461"
ART = Path("/Users/komalganapathy/Desktop/brutalist.art/runtime/fonts/EB_Garamond/static")
SERIF = str(ART / "EBGaramond-Medium.ttf")
SERIF_I = str(ART / "EBGaramond-Italic.ttf")
SANS = "/System/Library/Fonts/Avenir Next.ttc"
OUT = Path(__file__).resolve().parents[1]
SRC = Path(__file__).resolve().parent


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


def fit_into(im, box_w, box_h):
    r = min(box_w / im.width, box_h / im.height)
    nw, nh = max(1, int(im.width * r)), max(1, int(im.height * r))
    return im.resize((nw, nh), Image.Resampling.LANCZOS)


def as_4k(im):
    if im.size != (3840, 2160):
        return im.resize((3840, 2160), Image.Resampling.LANCZOS)
    return im


def portrait_frame(w, h, kicker, title, sub, img, caption):
    im = Image.new("RGB", (w, h), PAGE)
    d = ImageDraw.Draw(im)
    fk = font(SANS, 48, 1)
    ft = font(SERIF, 92)
    fs = font(SERIF, 44)
    fc = font(SERIF_I, 40)
    text(d, (w * 0.08, h * 0.045), kicker.upper(), fk, RED)
    ly = h * 0.045 + 78
    for line in wrap_lines(d, title, ft, w * 0.84)[:3]:
        text(d, (w * 0.08, ly), line, ft, INK)
        ly += 100
    for line in wrap_lines(d, sub, fs, w * 0.84)[:3]:
        text(d, (w * 0.08, ly), line, fs, SOFT)
        ly += 52
    box_top = ly + 28
    box_bot = h * 0.88
    fitted = fit_into(img.convert("RGB"), int(w * 0.84), int(box_bot - box_top))
    x = int((w - fitted.width) / 2)
    y = int(box_top + ((box_bot - box_top) - fitted.height) / 2)
    im.paste(fitted, (x, y))
    d.rectangle([x, y, x + fitted.width, y + fitted.height], outline=BORDER, width=3)
    d.line((w * 0.08, h * 0.905, w * 0.92, h * 0.905), fill=BORDER, width=3)
    for i, line in enumerate(wrap_lines(d, caption, fc, w * 0.84)[:2]):
        text(d, (w * 0.08, h * 0.925 + i * 44), line, fc, RED)
    return im


def portrait_counts(w, h):
    im = Image.new("RGB", (w, h), PAGE)
    d = ImageDraw.Draw(im)
    fk = font(SANS, 48, 1)
    ft = font(SERIF, 80)
    fn = font(SERIF, 200)
    fb = font(SERIF, 52)
    fs = font(SANS, 36, 1)
    text(d, (w * 0.08, h * 0.045), "THE LATER SHEET", fk, RED)
    text(d, (w * 0.08, h * 0.10), "Sixty-four", ft, INK)
    text(d, (w * 0.08, h * 0.155), "passed.", ft, INK)
    text(d, (w * 0.08, h * 0.24), "64", fn, PASS)
    text(d, (w * 0.08, h * 0.355), "of 67. 15 of 15 suites.", fb, SOFT)
    rows = [
        ("Fail", FAIL, "Vegnet on open water", "row 25"),
        ("Not tested", NT, "Drop a recording", "row 48"),
        ("Fixed", FIXED, "Use default — test, not hand", "row 60"),
    ]
    y = h * 0.46
    for label, color, check, rows_s in rows:
        d.rectangle([w * 0.08, y, w * 0.92, y + 300], outline=BORDER, width=3)
        text(d, (w * 0.11, y + 36), label.upper(), fk, color)
        text(d, (w * 0.11, y + 120), check, fb, INK)
        text(d, (w * 0.11, y + 200), rows_s, fs, SOFT)
        y += 330
    d.line((w * 0.08, h * 0.92, w * 0.92, h * 0.92), fill=BORDER, width=3)
    fi = font(SERIF_I, 40)
    text(d, (w * 0.08, h * 0.94), "Gavia-test-checklist-2026-12-29.xlsx · 66 of 67 ticked.", fi, RED)
    return im


def portrait_three(w, h):
    im = Image.new("RGB", (w, h), PAGE)
    d = ImageDraw.Draw(im)
    fk = font(SANS, 48, 1)
    ft = font(SERIF, 84)
    fb = font(SERIF, 48)
    fs = font(SANS, 36, 1)
    text(d, (w * 0.08, h * 0.045), "THREE NOT PASS", fk, RED)
    text(d, (w * 0.08, h * 0.10), "Four on the deck", ft, INK)
    text(d, (w * 0.08, h * 0.155), "is not 64 on the sheet.", ft, INK)
    rows = [
        ("25", "Fail", FAIL, "Vegnet on open water", "Common reed 43% and 30%. Model, not app."),
        ("48", "Not tested", NT, "Drop a recording", "Same fix as photos. Not tried by hand."),
        ("60", "Fixed", FIXED, "Use default", "Test passes. History moves. Not rechecked by hand."),
    ]
    y = h * 0.28
    for num, status, color, feat, note in rows:
        d.rectangle([w * 0.08, y, w * 0.92, y + 420], outline=BORDER, width=3)
        text(d, (w * 0.11, y + 32), "ROW " + num, fk, SOFT)
        text(d, (w * 0.11, y + 100), status.upper(), fk, color)
        text(d, (w * 0.11, y + 180), feat, fb, INK)
        ly = y + 260
        for line in wrap_lines(d, note, fs, w * 0.74)[:3]:
            text(d, (w * 0.11, ly), line, fs, SOFT)
            ly += 44
        y += 460
    d.line((w * 0.08, h * 0.92, w * 0.92, h * 0.92), fill=BORDER, width=3)
    fi = font(SERIF_I, 40)
    text(d, (w * 0.08, h * 0.94), "Photo drop now Pass on the 0.7.1 installer.", fi, RED)
    return im


def main():
    (OUT / "media").mkdir(exist_ok=True)
    (OUT / "pantry").mkdir(exist_ok=True)
    pairs = (
        ("B02", SRC / "excel-frames/summary-4k.png"),
        ("B03", SRC / "excel-frames/remaining-4k.png"),
        ("B04", SRC / "html-extracts/slide-8.png"),
    )
    for name, src in pairs:
        im = as_4k(Image.open(src).convert("RGB"))
        dest = OUT / "media" / f"{name}.png"
        im.save(dest)
        (OUT / "pantry" / f"{name}.png").write_bytes(dest.read_bytes())
        print("wrote", dest, im.size)

    portrait_counts(2160, 3840).save(OUT / "pantry/B02-916.png")
    print("wrote", OUT / "pantry/B02-916.png")
    portrait_three(2160, 3840).save(OUT / "pantry/B03-916.png")
    print("wrote", OUT / "pantry/B03-916.png")

    ui = Image.open(SRC / "html-extracts/embed-1.jpg")
    portrait_frame(
        2160, 3840,
        "still fail · vegnet",
        "Measure the model before changing it.",
        "Two Common reed boxes on open water. Cutoff is 25%.",
        ui,
        "Gavia 0.7.0's own output. 43% and 30%. Retrain with water as a negative.",
    ).save(OUT / "pantry/B04-916.png")
    print("wrote", OUT / "pantry/B04-916.png")


if __name__ == "__main__":
    main()
