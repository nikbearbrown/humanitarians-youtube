"""Shared beat-sheet authoring for the week-14/15 reels (same contract as week 13).

B00, B07 and B08 are the channel's standard Remotion cards (ClaudeComposerAsk, HaiApplyCard, HaiTitleOutro). B01-B06 are
HyperFrames compositions with three.js scenes (hyperframes/), rendered at 4K into media/<beat>.mp4 (16:9) and
pantry/<beat>-916.mp4 (9:16); their shot.remotion holds props only, so remotion_scenes.py skips them and sync_cues.py
still writes the cues. Name rule: 'Row-Haan' in narration, 'Rohan V.' on screen, no surnames anywhere."""
import json
from pathlib import Path


def rem(eye, bid, act, text, pattern, props, est):
    return {"beat_id": bid, "act": act, "narration_text": text,
            "shot": {"type": "GRAPHIC", "source": "remotion", "motion": "choreographed",
                     "remotion": {"pattern": pattern, "props": {**props, "eyebrow": eye}}},
            "estimated_duration_s": est}


def hf(eye, bid, act, text, comp, title, est):
    return {"beat_id": bid, "act": act, "narration_text": text,
            "shot": {"type": "GRAPHIC", "source": "hyperframes", "motion": "choreographed",
                     "hyperframes": {"composition": comp, "project": "hyperframes"},
                     "remotion": {"props": {"title": title, "eyebrow": eye}}},
            "estimated_duration_s": est}


def intro(eye, segment, text, command, output):
    return rem(eye, "B00", "ASK", text, "ClaudeComposerAsk",
               {"greeting": "Hi, Rohan", "topic": eye, "segment": segment, "command": command,
                "runningText": "working it out…", "folderLabel": "@HumanitariansAI", "modelLabel": "Claude",
                "effortLabel": "Desktop", "output": output,
                "disclosure": "Narration: AI voice (Kokoro af_bella), script by Rohan V."}, 11)


def apply_card(eye, text, title, lede, steps, spark):
    return rem(eye, "B07", "WHAT TO DO", text, "HaiApplyCard",
               {"title": title, "lede": lede, "steps": steps, "sparkLine": spark}, 9)


def outro(eye, text, title):
    return rem(eye, "B08", "OUTRO", text, "HaiTitleOutro",
               {"title": title, "handle": "@HumanitariansAI", "subline": "Rohan V."}, 7)


def write(here, title, slug, eye, handoff, note, tags, beats, cues):
    sheet = {
        "metadata": {
            "title": title, "slug": slug, "topic": eye,
            "register": "Pragmatist", "audience": "Humanitarians AI", "brand": "claude", "engine": "kokoro",
            "voice_kokoro": "af_bella", "palette": "claude", "style_preset": "claude", "ground": "#FAF9F5",
            "aspect_ratio": "16:9", "fps": 30, "presenter": "Rohan V.", "channel": "@HumanitariansAI",
            "channel_title": "@HumanitariansAI", "handoff_name": handoff,
            "renderer": "B01-B06 HyperFrames + three.js (hyperframes/), the rest Remotion",
            "ai_disclosure": "Narration is an AI voice (Kokoro af_bella, Rohan V.'s persistent choice for the series); "
                             "script and decisions by Rohan V.",
            "note": note + " NAME: 'Row-Haan' in narration; 'Rohan V.' on screen. WORD-CLOCK via cues.json.",
            "tags": ["Humanitarians AI", *tags, "beginner", "Lyrical Literacy"],
        },
        "beats": beats,
    }
    here = Path(here)
    (here / "beat_sheet.json").write_text(json.dumps(sheet, ensure_ascii=False, indent=1), encoding="utf-8")
    cues = {"_comment": "Cue name -> anchor phrase spoken in that beat's narration. sync_cues.py resolves each against "
                        "mp3/words.json and writes the measured fraction into beat_sheet.json at shot.remotion.props.cues.",
            **cues}
    (here / "cues.json").write_text(json.dumps(cues, ensure_ascii=False, indent=1), encoding="utf-8")
    words = sum(len(b["narration_text"].split()) for b in beats)
    # every cue phrase must occur in its beat's narration (sync_cues needs it verbatim)
    text = {b["beat_id"]: b["narration_text"].lower() for b in beats}
    missing = [(bid, k, v) for bid, d in cues.items() if bid in text for k, v in d.items() if v.lower() not in text[bid]]
    print(f"{slug}: beat_sheet.json + cues.json written · {words} words (~{words / 2.55:.0f} s of narration)"
          + (f" · MISSING CUES {missing}" if missing else " · all cues found"))
