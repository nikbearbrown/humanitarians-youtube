"""Portrait-only props for hai-fifth-week-mascot/vertical (shorter copy, never smaller type)."""
import json, sys, pathlib
P = {
 "B00": {"largeText": False, "segment": "A Face for HAI"}, "B04": {"largeText": False, "segment": "Where It Shows Up"},
 "B09": {"largeText": False},
 "B01": {"text": "A mascot\nis just a\ndecoration.", "fontSize": 220, "lineSpacing": 1.3},
 "B02": {"logoLine": "who made it", "charLine": "someone to follow", "line": "Faces connect."},
 "B03": {"sparkLine": "Every detail speaks.",
         "traits": [{"title": "Baby", "why": "still learning", "at": 0.08}, {"title": "Brown bear", "why": "warm, protective", "at": 0.41},
                    {"title": "Light blue tie", "why": "calm, ready to work", "at": 0.71}]},
 "B05": {"tiles": [{"kind": "event", "label": "Events", "at": 0.13}, {"kind": "lyrics", "label": "Lyrics", "at": 0.25},
                   {"kind": "social", "label": "Social", "at": 0.47}, {"kind": "slides", "label": "Workshops", "at": 0.55},
                   {"kind": "sticker", "label": "Stickers", "at": 0.63}, {"kind": "welcome", "label": "Welcome", "at": 0.69}],
         "line": "One bear, everywhere."},
 "B06": {"rows": [{"old": "An organization", "next": "A friend next to you", "at": 0.16, "strikeAt": 0.56, "nextAt": 0.62},
                  {"old": "Look what AI can do", "next": "Come learn with us", "at": 0.81, "strikeAt": 0.88, "nextAt": 0.9}]},
 "B07": {"rules": [{"label": "Same brown", "at": 0.3}, {"label": "Same light blue tie", "at": 0.39}, {"label": "Same friendly face", "at": 0.49}],
         "drawing": "Changing → a drawing", "someone": "Same → someone known"},
 "B08": {"artifactTitle": "One page", "artifactHeading": "A face for HAI",
         "artifactLines": ["A character to follow.", "Every detail says something.", "Use it everywhere.", "Keep it the same."],
         "largeText": False, "textScale": 2.0},
 "B10": {"title": "Week 5\nLearning:\nMeet Our\nMascot", "scale": 0.8},
}
def apply(sheet_path, rename=False):
    p = pathlib.Path(sheet_path); d = json.loads(p.read_text(encoding="utf-8"))
    for b in d["beats"]:
        r = b["shot"]["remotion"]
        if rename and not r["pattern"].endswith("916"):
            r["pattern"] += "916"
        r["props"].update(P.get(b["beat_id"], {}))
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print("portrait props applied:", p)
if __name__ == "__main__":
    apply(sys.argv[1], rename=len(sys.argv) > 2)
