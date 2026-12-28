#!/usr/bin/env python3
"""build_sheet.py — turn SCRIPT-DRAFT.md into beat_sheet.json (boilerplate).

Each "## Bxx act" section gives one beat: its "On screen:" line becomes
on_screen_text (a literal \\n becomes a line break) and its "Narration:" line
becomes narration_text, verbatim. Every beat is a still card drawn by
make_cards.py and held for its narration (shot.motion = hold).

Usage (from this folder):  python3 build_sheet.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
META = {
    "title": "Progress update: week of Dec 14",
    "slug": "hai-progress-2026-12-14",
    "topic": "Progress update: how hallucination checkers treat true but unsupported sentences",
}


def main():
    text = (HERE / "SCRIPT-DRAFT.md").read_text()
    beats = []
    for m in re.finditer(r"(?m)^## (B\d\d) (.*)\n((?:(?!^## ).*\n?)*)", text):
        bid, act, body = m.group(1), m.group(2).strip(), m.group(3)
        on_screen = re.search(r"(?m)^On screen: (.*)$", body).group(1).replace("\\n", "\n")
        narration = re.search(r"(?m)^Narration: (.*)$", body).group(1).strip()
        beats.append({
            "beat_id": bid, "act": act,
            "on_screen_text": on_screen, "narration_text": narration,
            "new_visual_element": on_screen.replace("\n", " / "),
            "shot": {"type": "STILL", "source": "own", "motion": "hold"},
            "qc": {"sparse_by_design": True,
                   "sparse_reason": "Text card, chart or diagram by design; negative space is intentional."},
            "estimated_duration_s": round(len(narration.split()) / 2.7, 1),
        })
    sheet = {
        "metadata": {
            **META,
            "register": "Plain", "engine": "kokoro", "voice_kokoro": "am_onyx",
            "aspect_ratio": "16:9", "author": "Nilay R.",
            "narration_disclosure": ("Narration is AI-generated (Kokoro am_onyx). Claude Code drafted the script "
                                     "from Nilay R.'s project, notes and sources; the research shown was run by "
                                     "Claude Code and partly verified by Nilay (see FACTCHECK.md). Nilay approved "
                                     "the script for recording on 2026-12-21."),
            "note": "Every beat is a reel-local card (media/<BID>.png, drawn by make_cards.py); "
                    "native 9:16 versions in pantry/<BID>-916.png.",
            "pronounce": {"RAG": "ɹˈæɡ", "RAGTruth": "ɹˈæɡ tɹˈuːθ",
                          "WiCE": "dˈʌbəljˌuː ˈaɪ sˈiː ˈiː"},   # spelled out: no source gives a spoken form
        },
        "beats": beats,
    }
    (HERE / "beat_sheet.json").write_text(json.dumps(sheet, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote beat_sheet.json: {len(beats)} beats, "
          f"{sum(len(b['narration_text'].split()) for b in beats)} words")


if __name__ == "__main__":
    main()
