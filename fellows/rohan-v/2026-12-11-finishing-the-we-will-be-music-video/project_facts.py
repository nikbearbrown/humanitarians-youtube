"""Reads the final We Will Be motion-lyrics project and writes evidence/project_facts.json: every number the progress
video speaks or shows. Source: D:/Rohan/Claude/motion-lyrics/projects/we-will-be-full (Rohan's own project files)."""
import json, subprocess
from collections import Counter
from pathlib import Path

P = Path("D:/Rohan/Claude/motion-lyrics/projects/we-will-be-full")
HERE = Path(__file__).resolve().parent
proj = json.loads((P / "project.json").read_text(encoding="utf-8"))
al = json.loads((P / "work" / "alignment.json").read_text(encoding="utf-8"))
rep = json.loads((P / "review" / "report.json").read_text(encoding="utf-8"))
an = json.loads((P / "analysis.json").read_text(encoding="utf-8"))
lines = al["lines"]
lang, words, review = Counter(), Counter(), Counter()
for l in lines:
    lang[l["lang"]] += 1; words[l["lang"]] += len(l["words"]); review[l.get("review") or "sure"] += 1
sections = [x.strip("[]") for x in (P / "lyrics.txt").read_text(encoding="utf-8").splitlines() if x.startswith("[")]

def probe(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration",
                        "-of", "json", str(f)], capture_output=True, text=True).stdout
    j = json.loads(o); s = j["streams"][0]
    return {"w": s["width"], "h": s["height"], "fps": s["r_frame_rate"], "seconds": round(float(j["format"]["duration"]), 1),
            "mb": round(f.stat().st_size / 1e6)}

# two Hindi/English line pairs the skill marked confident (no review flag), with aligned word times
def pick(lid):
    l = next(l for l in lines if l["id"] == lid)
    assert not l.get("review"), lid
    return l
show = [pick(i) for i in ("g11l0", "g11l1", "g36l0", "g36l1")]
F = {
    "edit": {k: proj["media"][k] for k in ("duration", "width", "height", "fps")},
    "lines": len(lines), "lines_by_lang": dict(lang), "words": sum(words.values()), "words_by_lang": dict(words),
    "sections": sections, "tracks": ["hi (Devanagari, sung, primary)", "en (Latin, sung)", "en companion"],
    "pipeline": proj["pipeline"], "aligner": al["model"], "anchors": al["anchors"],
    "review": {"mean_confidence": rep["meanConfidence"], "check": rep["check"], "glance": rep["glance"],
               "sure": review["sure"], "per_line": [l.get("review") or "sure" for l in lines],
               "per_line_lang": [l["lang"] for l in lines], "per_line_start": [l["words"][0]["start"] for l in lines]},
    "style": proj["style"], "title_card": proj["graphics"][0],
    "tempo_bpm": an["tempo"],
    "renders": {"16x9": probe(P / "out" / "we-will-be-full-1080p-16x9.mp4"), "9x16": probe(P / "out" / "we-will-be-full-1080p-9x16.mp4")},
    "show_lines": [{"lang": l["lang"], "words": [[w["text"], w["start"], w["end"]] for w in l["words"]]} for l in show],
}
assert F["lines"] == rep["sungLines"] and F["review"]["check"] + F["review"]["glance"] + F["review"]["sure"] == F["lines"]
(HERE / "evidence" / "project_facts.json").write_text(json.dumps(F, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in F.items() if k not in ("review", "show_lines")}, ensure_ascii=False))
print("review", {k: v for k, v in F["review"].items() if not k.startswith("per_line")})
