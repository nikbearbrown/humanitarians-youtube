"""balance_audio.py — trim/pad each beat's mp3 so sum(ceil(duration*24)) == 1440 (exactly 60.000 s).

Each beat keeps its speech plus TAIL s of its own trailing silence; B01 is padded to B01_LEN so the
hesitant writer's correction lands; B11 (outro) absorbs the remainder. Originals are kept in
mp3/_raw/ the first time this runs, and every run re-trims from them
(after regenerating a beat with Kokoro, delete its mp3/_raw/ copy so the new take is picked up).
Then writes actual_duration_s into both sheets (via build_sheets.py, which carries it into props).
"""
import json
import math
import pathlib
import re
import shutil
import subprocess

REEL = pathlib.Path(__file__).resolve().parents[1]
MP3, RAW = REEL / "mp3", REEL / "mp3" / "_raw"
FPS, TOTAL = 24, 1440
TAIL, B01_LEN = 0.15, 3.6  # B01 typed straight (no correction) since 2026-12-09
LEAD = {"B10": 0.15}  # lead-in so "Your" does not start on the cut (lead-ins did not fix B07/B08 openers: reworded instead)
MIN_LEN = {"B00": 4.35}  # ClaudeComposerAsk shows its 4th result line (the AI-voice disclosure is line 1) by 4.17 s
EXTRA = {"B06": 0.4}  # totp: spare time to the worked example (B06); the outro keeps the rest
IDS = [f"B{i:02d}" for i in range(12)]


def speech_end(p):
    err = subprocess.run(["ffmpeg", "-i", str(p), "-af", "silencedetect=n=-40dB:d=0.2", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                               capture_output=True, text=True).stdout)
    # last silence that runs to the end of the file
    if starts and (len(ends) < len(starts) or ends[-1] >= dur - 0.05):
        return starts[-1]
    return dur


def probe(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def write(src, dst, length, lead=0.0):
    pre = f"adelay={int(lead * 1000)}:all=1," if lead else ""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-af", f"{pre}apad,atrim=0:{length:.4f}",
                    "-ar", "24000", "-ac", "1", "-b:a", "128k", str(dst)], check=True)


RAW.mkdir(exist_ok=True)
for b in IDS:
    src = MP3 / f"beat-{b}.mp3"
    if not (RAW / src.name).exists():   # after regenerating a beat, delete its mp3/_raw copy first
        shutil.copy2(src, RAW / src.name)

frames, target = {}, {}
for b in IDS[:-1]:
    end = speech_end(RAW / f"beat-{b}.mp3")
    L = B01_LEN if b == "B01" else max(end + TAIL + LEAD.get(b, 0) + EXTRA.get(b, 0), MIN_LEN.get(b, 0))
    frames[b] = math.ceil(L * FPS)
frames["B11"] = TOTAL - sum(frames.values())
b11_end = speech_end(RAW / "beat-B11.mp3")
print(f"B11 gets {frames['B11']} frames = {frames['B11']/FPS:.3f} s (speech ends {b11_end:.2f} s)")
assert frames["B11"] / FPS > b11_end + 0.1, "outro too short — cut words"

actual = {}
for b in IDS:
    # aim 10 ms under the frame boundary so mp3 padding can't push ceil() over
    L = frames[b] / FPS - 0.01
    write(RAW / f"beat-{b}.mp3", MP3 / f"beat-{b}.mp3", L, LEAD.get(b, 0))
    d = probe(MP3 / f"beat-{b}.mp3")
    if math.ceil(d * FPS) != frames[b]:
        write(RAW / f"beat-{b}.mp3", MP3 / f"beat-{b}.mp3", L - 0.03, LEAD.get(b, 0))
        d = probe(MP3 / f"beat-{b}.mp3")
    actual[b] = round(d, 3)
    print(b, frames[b], actual[b], math.ceil(actual[b] * FPS))
s = sum(math.ceil(v * FPS) for v in actual.values())
print("sum frames", s)
assert s == TOTAL, s

for rel in ("beat_sheet.json", "vertical/beat_sheet.json"):
    p = REEL / rel
    if not p.exists():
        continue
    d = json.loads(p.read_text())
    for beat in d["beats"]:
        beat["audio_file"] = f"mp3/beat-{beat['beat_id']}.mp3"
        beat["actual_duration_s"] = actual[beat["beat_id"]]
        if beat["beat_id"] == "B01":
            beat["tail_pad_note"] = f"audio padded with trailing silence to {actual['B01']} s so the typed line completes and holds"
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
# mirror audio into the vertical reel
(REEL / "vertical/mp3").mkdir(parents=True, exist_ok=True)
for b in IDS:
    shutil.copy2(MP3 / f"beat-{b}.mp3", REEL / "vertical/mp3" / f"beat-{b}.mp3")
subprocess.run(["python3", str(REEL / "evidence/build_sheets.py")], check=True)
