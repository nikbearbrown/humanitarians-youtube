#!/usr/bin/env python3
"""Madison Weekly — Dec 25 plates. 16:9 HTML frames + 9:16 companions, not a crop."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PAGE, INK, SOFT, RED, BORDER = "#FBFBF9", "#121715", "#5A6461", "#B3262E", "#D8DCD9"
ART = Path("/Users/komalganapathy/Desktop/brutalist.art/runtime/fonts/EB_Garamond/static")
SERIF = str(ART / "EBGaramond-Medium.ttf")
SERIF_I = str(ART / "EBGaramond-Italic.ttf")
SANS = "/System/Library/Fonts/Avenir Next.ttc"
OUT = Path(__file__).resolve().parents[1]
SRC = Path(__file__).resolve().parent / "html-extracts"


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


def portrait_math(w, h):
    im = Image.new("RGB", (w, h), PAGE)
    d = ImageDraw.Draw(im)
    fk = font(SANS, 48, 1)
    ft = font(SERIF, 88)
    fn = font(SERIF, 160)
    fb = font(SERIF, 52)
    fs = font(SANS, 36, 1)
    text(d, (w * 0.08, h * 0.05), "ELEVEN LEFT", fk, RED)
    text(d, (w * 0.08, h * 0.10), "Done means every", ft, INK)
    text(d, (w * 0.08, h * 0.155), "row checked, and", ft, INK)
    text(d, (w * 0.08, h * 0.21), "none failing.", ft, INK)
    text(d, (w * 0.08, h * 0.32), "67 − 56 =", fb, SOFT)
    text(d, (w * 0.08, h * 0.38), "11", fn, RED)
    rows = [
        ("Fail", "Storage · Vegnet on water", "rows 60 · 25"),
        ("Partial", "Keys · scroll · audio", "rows 21 · 7 · 46"),
        ("Not tested", "Banner · drag · lock · menu", "rows 67 · 36 · 48 · 54 · 61 · 6"),
    ]
    y = h * 0.58
    for label, check, rows_s in rows:
        d.rectangle([w * 0.08, y, w * 0.92, y + 280], outline=BORDER, width=3)
        text(d, (w * 0.11, y + 36), label.upper(), fk, RED if label == "Fail" else SOFT)
        text(d, (w * 0.11, y + 110), check, fb, INK)
        text(d, (w * 0.11, y + 190), rows_s, fs, SOFT)
        y += 310
    d.line((w * 0.08, h * 0.92, w * 0.92, h * 0.92), fill=BORDER, width=3)
    fi = font(SERIF_I, 40)
    text(d, (w * 0.08, h * 0.94), "Eleven Rows Left · Gavia 0.7.0 · 15 suites still pass.", fi, RED)
    return im


def main():
    (OUT / "media").mkdir(exist_ok=True)
    (OUT / "pantry").mkdir(exist_ok=True)
    pairs = (
        ("B02", "slide-3.png"),
        ("B03", "slide-4.png"),
        ("B04", "slide-5.png"),
    )
    for name, src in pairs:
        p = SRC / src
        im = Image.open(p).convert("RGB")
        if im.size != (3840, 2160):
            im = im.resize((3840, 2160), Image.Resampling.LANCZOS)
        dest = OUT / "media" / f"{name}.png"
        im.save(dest)
        (OUT / "pantry" / f"{name}.png").write_bytes(dest.read_bytes())
        print("wrote", dest, im.size)

    portrait_math(2160, 3840).save(OUT / "pantry/B02-916.png")
    print("wrote", OUT / "pantry/B02-916.png")

    nest = Image.open(SRC / "embed-1.jpg")
    portrait_frame(
        2160, 3840,
        "step 1 · storage",
        "Fix what touches people's data first.",
        "Finder leaves a hidden D S Store. Use default then nests the library.",
        nest,
        "Ignore that file when a folder is called empty. Add a test with one in it.",
    ).save(OUT / "pantry/B03-916.png")
    print("wrote", OUT / "pantry/B03-916.png")

    ui = Image.open(SRC / "embed-3.jpg")
    portrait_frame(
        2160, 3840,
        "step 2 · vegnet",
        "Measure the model before changing it.",
        "Two Common reed boxes on open water. Cutoff is 25%.",
        ui,
        "Gavia 0.7.0's own output. 43% and 30%. Measure, then retrain or raise.",
    ).save(OUT / "pantry/B04-916.png")
    print("wrote", OUT / "pantry/B04-916.png")


if __name__ == "__main__":
    main()
