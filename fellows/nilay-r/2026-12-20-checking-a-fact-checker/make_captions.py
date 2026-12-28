#!/usr/bin/env python3
"""make_captions.py — reel-local SRT writer (works around toolkit write_srt
truncation; see FRICTIONAL.md #14 and #18).

- Text: each beat's narration_text, verbatim, split into cues of at most
  2 lines x 42 chars. Breaks prefer sentence ends, then clause punctuation,
  then word boundaries.
- Timing: each beat's real window in the compiled mp4. compile.py stamps a
  frame-rounded render_duration_s on every beat, and the mp4 is those clips
  concatenated, so their running sum is the true beat start. Inside a beat,
  cues share the window in proportion to character count. The last cue ends
  at the mp4's ffprobe duration.
- Self-check: the cue text joined back together must equal the narration
  exactly, beat by beat, or the script exits 1 and writes nothing.

Usage (brutalist env):  python3 make_captions.py <compiled.mp4>
Writes <slug>.srt next to beat_sheet.json.
"""
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
WIDTH, MAX_LINES = 42, 2


def fits(text):
    return len(textwrap.wrap(text, WIDTH, break_long_words=False)) <= MAX_LINES


def phrases(text):
    """Sentences; any sentence too long for one cue is split at , ; :"""
    out = []
    # a sentence ends at . ! ? followed by a space and a capital/quote
    # (so "M.S. in" is not a break)
    for sent in re.split(r'(?<=[.!?])\s+(?=[A-Z"“])', text):
        if fits(sent):
            out.append(sent)
        else:
            parts = re.split(r"(?<=[,;:])\s+", sent)
            # a fragment under 12 chars ("Hi,") would flash as its own cue;
            # join it to the next fragment instead
            while len(parts) > 1 and len(parts[0]) < 12:
                parts[:2] = [parts[0] + " " + parts[1]]
            out.extend(parts)
    return out


def balanced(p):
    """Split a too-long phrase into halves at the middle word until each fits,
    so no cue is left holding one stray word ("up.")."""
    if fits(p):
        return [p]
    words = p.split(" ")
    mid = len(words) // 2
    return balanced(" ".join(words[:mid])) + balanced(" ".join(words[mid:]))


def cues_for(text):
    """Greedily pack phrases into cues; fall back to words if a phrase is too long."""
    cues, cur = [], ""
    for p in phrases(text):
        units = balanced(p)
        for u in units:
            trial = f"{cur} {u}".strip()
            if fits(trial):
                cur = trial
            else:
                cues.append(cur)
                cur = u
    if cur:
        cues.append(cur)
    return cues


def ts(sec):
    ms = int(round(sec * 1000))
    h, rem = divmod(ms // 1000, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02}:{m:02}:{s:02},{ms % 1000:03}"


def mp4_duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    mp4 = Path(sys.argv[1])
    sheet = json.loads((HERE / "beat_sheet.json").read_text())
    beats = sheet["beats"]
    end_of_film = mp4_duration(mp4)

    timeline = sum(b["render_duration_s"] for b in beats)
    if abs(timeline - end_of_film) > 0.05:
        sys.exit(f"timeline {timeline:.3f}s != mp4 {end_of_film:.3f}s — re-render before captioning")

    blocks, n, start, ok = [], 0, 0.0, True
    for i, b in enumerate(beats):
        text = b["narration_text"].strip()
        end = end_of_film if i == len(beats) - 1 else start + b["render_duration_s"]
        cues = cues_for(text)
        if " ".join(cues) != text:                        # verbatim self-check
            print(f"[captions] MISMATCH in {b['beat_id']}")
            ok = False
        total_chars = sum(len(c) for c in cues)
        t = start
        for j, c in enumerate(cues):
            t_end = end if j == len(cues) - 1 else t + (end - start) * len(c) / total_chars
            n += 1
            blocks.append(f"{n}\n{ts(t)} --> {ts(t_end)}\n" + "\n".join(textwrap.wrap(c, WIDTH)))
            t = t_end
        print(f"[captions] {b['beat_id']:5} {ts(start)}–{ts(end)}  {len(cues)} cues  verbatim={'yes' if ' '.join(cues) == text else 'NO'}")
        start = end
    if not ok:
        sys.exit(1)
    out = HERE / f"{sheet['metadata']['slug']}.srt"
    out.write_text("\n\n".join(blocks) + "\n")
    print(f"[captions] wrote {out}  ({n} cues, ends {ts(end_of_film)} = mp4 duration)")


if __name__ == "__main__":
    main()
