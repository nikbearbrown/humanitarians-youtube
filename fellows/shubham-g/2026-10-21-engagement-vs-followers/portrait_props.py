"""Portrait-only props for engagement-vs-followers/vertical (shorter copy, never smaller type)."""
import json, sys, pathlib
P = {
 "B00": {"largeText": False, "segment": "Followers or Customers?"}, "B05": {"largeText": False}, "B09": {"largeText": False},
 "B01": {"fontSize": 220, "lineSpacing": 1.3},
 "B02": {"sparkLine": "Crowd or customers?", "cheap": "A follow: free.", "trust": "A purchase: trust.", "scaleNote": "", "rightNumber": "1,000 = 1 square"},
 "B03": {"sparkLine": "It shrinks every step.", "line": "Smaller at every step.", "caption": "Illustrative"},
 "B04": {"effortTitle": "EFFORT", "sparkLine": "Watch the effort."},
 "B06": {"contrast": "100,000 who never buy\n→ $0", "source": "Kevin Kelly, 2008"},
 "B07": {"notes": [{"title": "Followers matter", "line": "reach finds new people", "at": 0.06},
                   {"title": "True fans take years", "line": "trust is earned slowly", "at": 0.41}]},
 "B08": {"artifactTitle": "One page", "artifactHeading": "Followers or customers?",
         "artifactLines": ["A follow is a tap.", "A purchase is trust.", "Watch effort, not count.", "1,000 × $100 = $100,000/yr."],
         "largeText": False, "textScale": 2.0},
 "B10": {"title": "100,000\nFollowers or\n1,000\nCustomers?", "scale": 0.8},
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
