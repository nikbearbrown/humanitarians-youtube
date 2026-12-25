#!/usr/bin/env python3
"""build_custom.py — Medhavy chapter-video assembly (handoff guide §6 / §12).

Data-driven off beat_sheet.json: copy into any reel folder and run from inside it.

    python3 build_custom.py

Format (guide §6):
  canvas 1920x1080, 30 fps, white background
  Zone 1 (0-880 px)    panel image fitted inside 1920x880, aspect kept, centred, never cropped
  Zone 2 (880-960 px)  caption = beat.new_visual_element, bold 60 px, #4a4a4a, centred
  Zone 3 (960-1080 px) blank, reserved for burned-in subtitles
Timing (guide §6.1):
  2.0 s opening hold on panel 1 before narration starts
  narration back-to-back, each panel on screen for its own measured duration
  1.5 s cross-dissolve centred on each narration boundary (0.75 s either side)
  after the last word: freeze, fade to white over 1.0 s, audio fades to silence
The §6.2 recap flash-through is NOT implemented: no beat in this reel says "sum".
v2 addition: optional beat["switch_image"] = {"to": "media/BNN.png", "at_word": "<word>"}
dissolves to a second image mid-beat, centred on that word (timed from mp3/words.json).

If metadata.audio_status starts with "DRAFT", outputs are named <slug>-formatted-DRAFT.*
Mac port of the Windows original: Segoe UI is not on macOS, so the caption font falls
back to Helvetica Neue Bold (override with CAPTION_FONT=/path/to/font.ttf[:index]).
"""
import json, os, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
Z1_H, Z2_H = 880, 80
CAPTION_PX, CAPTION_RGB = 60, (0x4a, 0x4a, 0x4a)
LEAD_IN, XFADE, TAIL = 2.0, 1.5, 1.0
HALF = XFADE / 2

FONT_CANDIDATES = [
    ("C:/Windows/Fonts/segoeuib.ttf", 0),
    ("/Library/Fonts/Segoe UI Bold.ttf", 0),
    ("/System/Library/Fonts/HelveticaNeue.ttc", 1),     # Helvetica Neue Bold
    ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 0),
]


def caption_font():
    env = os.environ.get("CAPTION_FONT")
    if env:
        path, _, idx = env.partition(":")
        return ImageFont.truetype(path, CAPTION_PX, index=int(idx or 0))
    for path, idx in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, CAPTION_PX, index=idx)
    sys.exit("[build] no caption font found; set CAPTION_FONT")


def render_frame(img_path, caption, font, out):
    canvas = Image.new("RGB", (W, H), "white")
    src = Image.open(img_path)
    if src.mode in ("RGBA", "LA", "P"):
        src = src.convert("RGBA")
        bg = Image.new("RGBA", src.size, "white")
        bg.alpha_composite(src)
        src = bg
    src = src.convert("RGB")
    scale = min(W / src.width, Z1_H / src.height)          # fit WITHIN, never crop
    size = (round(src.width * scale), round(src.height * scale))
    src = src.resize(size, Image.LANCZOS)
    canvas.paste(src, ((W - size[0]) // 2, (Z1_H - size[1]) // 2))
    d = ImageDraw.Draw(canvas)
    l, t, r, b = d.textbbox((0, 0), caption, font=font)
    if r - l > W - 80:
        print(f"[build] WARNING caption too wide for the strip: {caption!r}")
    d.text(((W - (r - l)) / 2 - l, Z1_H + (Z2_H - (b - t)) / 2 - t),
           caption, font=font, fill=CAPTION_RGB)
    canvas.save(out)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-4000:])
        sys.exit(f"[build] ffmpeg FAILED (exit {r.returncode})")
    return r


def main():
    reel = Path.cwd()
    sheet = json.loads((reel / "beat_sheet.json").read_text())
    md, beats = sheet["metadata"], sheet["beats"]
    draft = str(md.get("audio_status", "")).upper().startswith("DRAFT")
    stem = f"{md['slug']}-formatted" + ("-DRAFT" if draft else "")
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"

    # 1. frames
    frames_dir = reel / "_build" / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    font = caption_font()
    print(f"[build] caption font: {' '.join(font.getname())}")
    # Optional mid-beat image switch (v2 addition): beat["switch_image"] =
    #   {"to": "media/B07.png", "at_word": "collides"}
    # The beat starts on its own panel and dissolves to "to" (same caption), the
    # dissolve centred on the start of that word, timed from mp3/words.json.
    words_path = reel / "mp3" / "words.json"
    words = json.loads(words_path.read_text()) if words_path.exists() else None

    # segments: (frame png, label, time the segment's dissolve-IN is centred on)
    segments, durs, audio, t = [], [], [], LEAD_IN
    for b in beats:
        bid = b["beat_id"]
        img, mp3 = reel / "media" / f"{bid}.png", reel / b["audio_file"]
        d = float(b.get("actual_duration_s") or 0)
        for p in (img, mp3):
            if not p.exists():
                sys.exit(f"[build] {bid}: missing {p.relative_to(reel)}")
        out = frames_dir / f"{bid}.png"
        render_frame(img, b["new_visual_element"], font, out)
        segments.append((out, bid, t))
        sw = b.get("switch_image")
        if sw:
            if not words or bid not in words["beats"]:
                sys.exit(f"[build] {bid}: switch_image needs mp3/words.json; run align.py")
            hit = [w for w in words["beats"][bid]
                   if w["text"].strip(".,;:!?").lower() == sw["at_word"].lower()]
            if not hit:
                sys.exit(f"[build] {bid}: switch word {sw['at_word']!r} not in aligned words")
            t_sw = t + hit[0]["startFrame"] / float(words["fps"])
            out2 = frames_dir / f"{bid}-switch.png"
            render_frame(reel / sw["to"], b["new_visual_element"], font, out2)
            segments.append((out2, f"{bid}>{Path(sw['to']).stem}", t_sw))
        t += d
        durs.append(d); audio.append(mp3)

    # 2. timeline: a 1.5 s dissolve is centred on every segment boundary
    #    (narration boundaries, plus any mid-beat switch word)
    end_speech = t
    total = end_speech + TAIL
    bounds = [s[2] for s in segments[1:]]                    # dissolve centres
    starts = [0.0] + [x - HALF for x in bounds]
    stops = [x + HALF for x in bounds] + [total]
    lengths = [stops[i] - starts[i] for i in range(len(segments))]
    for i, (f, label, _) in enumerate(segments):
        if stops[i] - starts[i] < XFADE * 2:
            sys.exit(f"[build] {label}: on screen {lengths[i]:.2f}s, too short for two dissolves")
        print(f"[build] {label:10s} clip {starts[i]:6.2f}-{stops[i]:6.2f}s")

    # 3. one ffmpeg pass
    n, m = len(beats), len(segments)
    cmd = [ffmpeg, "-y", "-v", "error"]
    for (f, _, _), L in zip(segments, lengths):
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{L:.3f}", "-i", str(f)]
    for a in audio:
        cmd += ["-i", str(a)]
    fc = []
    for i in range(m):          # explicit fps= on every input (guide §12 timebase lesson)
        fc.append(f"[{i}:v]fps={FPS},format=yuv420p,settb=AVTB[v{i}]")
    prev = "v0"
    for i in range(1, m):
        fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={XFADE}:"
                  f"offset={bounds[i-1] - HALF:.3f}[x{i}]")
        prev = f"x{i}"
    ends, acc = [], LEAD_IN                                  # per-beat narration ends
    for d in durs:
        acc += d
        ends.append(acc)
    fc.append(f"[{prev}]fade=t=out:st={end_speech:.3f}:d={TAIL}:color=white,"
              f"trim=duration={total:.3f}[vout]")
    a_in = "".join(f"[{m + i}:a]" for i in range(n))
    fc.append(f"{a_in}concat=n={n}:v=0:a=1,aresample=48000,"
              f"adelay={int(LEAD_IN * 1000)}:all=1,apad=whole_dur={total:.3f},"
              f"afade=t=out:st={ends[-1]:.3f}:d={TAIL}[aout]")
    out = reel / f"{stem}.mp4"
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ac", "2",
            "-movflags", "+faststart", str(out)]
    run(cmd)

    # 4. verify the output really is complete (guide §12: never trust the log)
    p = run([shutil.which("ffprobe") or "ffprobe", "-v", "error", "-show_entries",
             "format=duration:stream=codec_type,width,height,r_frame_rate",
             "-of", "json", str(out)])
    info = json.loads(p.stdout)
    got = float(info["format"]["duration"])
    kinds = sorted(s["codec_type"] for s in info["streams"])
    if kinds != ["audio", "video"] or abs(got - total) > 0.15:
        sys.exit(f"[build] OUTPUT CHECK FAILED: streams={kinds} duration={got:.2f}s "
                 f"expected {total:.2f}s")
    (reel / "_build" / "timeline.json").write_text(json.dumps(
        {"lead_in": LEAD_IN, "xfade": XFADE, "tail": TAIL, "total": total,
         "beats": [{"beat_id": b["beat_id"], "narration_start": ends[i] - durs[i],
                    "narration_end": ends[i]} for i, b in enumerate(beats)]}, indent=2))
    print(f"[build] OK  {out.name}  {got:.2f}s  (expected {total:.2f}s)")


if __name__ == "__main__":
    main()
