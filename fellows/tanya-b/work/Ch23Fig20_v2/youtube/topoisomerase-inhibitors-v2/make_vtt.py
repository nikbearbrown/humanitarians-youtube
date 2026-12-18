#!/usr/bin/env python3
"""make_vtt.py — WebVTT captions for a Medhavy reel (handoff guide §13).

Run from inside the reel folder, after align.py and build_custom.py:

    python3 make_vtt.py

One cue per sentence of narration_text (the correctly spelled source of truth, never
the phoneme overrides). Cue times come from mp3/words.json (per-beat word frames) and
are offset onto the final video timeline exactly as build_custom.py lays out the audio:
the 2 s opening hold, then every beat's narration back-to-back with no gaps.
Re-run align.py + this script whenever any beat's narration text or audio changes.
"""
import json, re, sys
from pathlib import Path

LEAD_IN = 2.0          # must match build_custom.py


def ts(t):
    h, rem = divmod(max(t, 0.0), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


def main():
    reel = Path.cwd()
    sheet = json.loads((reel / "beat_sheet.json").read_text())
    md, beats = sheet["metadata"], sheet["beats"]
    words = json.loads((reel / "mp3" / "words.json").read_text())
    fps = float(words["fps"])
    draft = str(md.get("audio_status", "")).upper().startswith("DRAFT")
    stem = f"{md['slug']}-formatted" + ("-DRAFT" if draft else "")

    cues, offset = [], LEAD_IN
    for b in beats:
        bid = b["beat_id"]
        ws = words["beats"].get(bid)
        if not ws:
            sys.exit(f"[vtt] {bid}: no word timings; run align.py first")
        sentences = re.findall(r"[^.!?]+[.!?]+", b["narration_text"].strip())
        i = 0
        for sent in sentences:
            n = len(sent.split())
            chunk = ws[i:i + n]
            if len(chunk) != n:
                sys.exit(f"[vtt] {bid}: word count mismatch at {sent!r}; re-run align.py")
            start = chunk[0]["startFrame"]
            if i == 0 and chunk[0]["endFrame"] <= chunk[0]["startFrame"]:
                # align.py could not match the beat's FIRST word (Whisper splits rare
                # terms, e.g. "Topo isomerase") and collapsed it to zero width at a later
                # frame. Kokoro clips start speaking at 0 s, so the cue starts there.
                start = 0
            cues.append((offset + start / fps,
                         offset + chunk[-1]["endFrame"] / fps, sent.strip()))
            i += n
        if i != len(ws):
            sys.exit(f"[vtt] {bid}: {len(ws) - i} aligned words left over; re-run align.py")
        offset += float(b["actual_duration_s"])

    # no overlapping cues; leave each on screen until just before the next
    out_lines = ["WEBVTT", ""]
    if draft:
        out_lines += ["NOTE DRAFT — narration not yet signed off (PEDAGOGY.md verdict pending)", ""]
    for k, (s, e, text) in enumerate(cues):
        if k + 1 < len(cues):
            e = min(max(e, s + 0.5), cues[k + 1][0] - 0.01)
        out_lines += [str(k + 1), f"{ts(s)} --> {ts(e)}", text, ""]
    out = reel / f"{stem}.vtt"
    out.write_text("\n".join(out_lines))
    print(f"[vtt] OK  {out.name}  {len(cues)} cues, last ends {ts(cues[-1][1])}")


if __name__ == "__main__":
    main()
