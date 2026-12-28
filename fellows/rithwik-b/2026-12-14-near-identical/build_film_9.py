#!/usr/bin/env python3
"""Author the beat sheet + paperwork for film 9 of the AI Fluency x Brutalist series.

Near-Identical Isn't Identical: three tests for "is this a copy?" (hash, distance, a person
looking), using the series' own corrected claim (the bio-art reel's "pixel-identical") as the
example. Facts re-checked 2026-12-14 against Medhavy/bio-art main at c3387a9 (13 Dec 2026):
234 PNGs, 234 distinct MD5s; detector at 2/255 gives the same 184 figures in 33 clusters as
the July snapshot; closest pair 0.57/255; 906 pairs under 2; median pair 9.7.
Same lessons as films 7-8: fast B01 typing, no commas in corrections, short tab labels,
a language on every code card, B07 eyebrow set explicitly.
"""
import json
from build_films import HERE, film, paperwork, rows

SLUG = "hai-near-identical"

SHEET = film(
    SLUG, "Near-Identical Isn't Identical", 9,
    "Choose the right test for \"is this a copy?\" (exact hash, near-duplicate distance, or a person "
    "looking) and say which test backs a claim of \"identical\"",
    "Hallo, HAI",
    ('claude "are these two figures the same image?"',
     ["hash · 234 files, 234 different", "exact copies · 0", "same drawing · 184 figures"],
     "Hallo, I'm Bella, for Humanitarians A I. Two figures look the same. Are they? Claude ran two tests "
     "on the whole library. One said no file is a copy. The other said one hundred eighty four figures "
     "reuse a drawing. Both were right."),
    ("Here's the whole idea.\nIf it looks identical\nit is identical.",
     "it is identical", "name the test",
     "Here's the whole idea. Looking identical isn't a fact yet. Identical according to what? A file "
     "check, a distance, or your own eyes. Each test answers a different question, so a claim of "
     "identical needs to say which one it used."),
    [
     ("Our own reel made this mistake. It said sixteen figures were pixel identical. It sounded precise. "
      "It was the one word in the script that no test had actually checked.",
      [{"at": "pixel identical", "event": "the word IDENTICAL fills the frame"}],
      {"kind": "masked", "word": "Identical", "heading": "The claim", "sub": "precise-sounding, never tested"}),
     ("Test one is a hash. A fingerprint of every byte in the file. Two hundred thirty four figures gave "
      "two hundred thirty four different fingerprints. By this test, there are no copies at all.",
      [{"at": "Two hundred thirty four", "event": "lens walks files, distinct hashes, lands on exact copies 0"}],
      {"kind": "focus", "heading": "Test 1 · hash every file",
       "items": rows(("Files", "234"), ("Distinct hashes", "234"), ("Exact copies", "0")),
       "focus": 2, "cues": [0.25, 0.55]}),
     ("Test two is a distance. Shrink each figure to sixty four pixels in grey, and measure how far apart "
      "two pictures are. The closest pair differs by about half a shade out of two hundred fifty five. A "
      "hash can't see that. A distance can.",
      [{"at": "start", "event": "tab: hash"}, {"at": "Test two", "event": "tabs switch: distance"}],
      {"kind": "tabs", "labels": ["Hash", "Distance"],
       "items": [{"label": "Every byte"}, {"label": "234 of 234 differ"}, {"label": "Says: no copies"}],
       "items2": [{"label": "64 px grey"}, {"label": "Closest: 0.57 of 255"}, {"label": "Says: 184 repeat"}],
       "cues": [0.3]}),
     ("But a distance needs a line. Where does near stop? Precision holds steady from two shades to five, "
      "then falls apart. By eight, three of every four matches are wrong. So the line went at two, the "
      "strict end of the flat part.",
      [{"at": "Precision", "event": "chart draws precision at each threshold"}],
      {"kind": "chart", "heading": "Test 2 · where to draw the line", "sub": "precision %, by threshold",
       "labels": ["t=1", "t=2", "t=5", "t=6", "t=8"], "values": [69, 69, 69, 63, 25]}),
     ("Test three is a person looking. It's the only test that sees meaning. It also slips. In the hand "
      "audit, one drawing got two different labels, and one label covered two different drawings. Looking "
      "works best on groups a measurement has already found.",
      [{"at": "Test three", "event": "lens walks what looking can and can't do"}, {"at": "works best", "event": "lens lands on the last row"}],
      {"kind": "focus", "heading": "Test 3 · a person looks",
       "items": rows(("Sees meaning", "only this test"), ("One drawing", "labelled B and D"),
                     ("Template B", "really 2 drawings"), ("Template C", "really 2 drawings"),
                     ("Best use", "check the groups")),
       "focus": 4, "cues": [0.16, 0.3, 0.44, 0.58]}),
    ],
    ("The Correction", 'claude "check the reel: are 16 figures pixel-identical?"',
     ["hash · 49 of 49 different", "distance · near-identical, not identical", "B06 rewritten · fact-check row 5"],
     "Here's the real check. The reel's claim went through both tests. The hash said none of the forty "
     "nine molecule figures were identical. The distance said many were near identical. So the line was "
     "rewritten, and the fact check says why."),
    ("dupdetect.py",
     "# test 1 · exact\nsame_file = md5(a) == md5(b)\n\n"
     "# test 2 · near\nv = bg.convert(\"L\").resize((64, 64))\n"
     "d = abs(m[:, None] - m[None, :]).mean(axis=2)\n"
     "near = d < 2.0   # shades out of 255",
     "Exact, then near.",
     "Both tests fit on one card. The hash asks if two files are the same bytes. The distance asks if two "
     "pictures are close. Neither one knows biology. Deciding whether close means copied is still your "
     "job."),
    ("which test do I need?",
     [("Same file, resaved?", "hash"), ("Same picture, new name?", "distance"),
      ("Same drawing, new prompt?", "distance, then look"), ("Right for the prompt?", "a person")],
     "Where this bites. Pick the test that matches the question. A hash for the same file. A distance for "
     "the same picture. A distance, then your eyes, for the same drawing under a new prompt. And only a "
     "person can say whether it answers the prompt."),
    ("Tested", "Name the test", "hash · distance · look",
     "So, the verdict. Near identical isn't identical. Before you write either word, run the test, and "
     "say which one you ran."),
    ("Name the Test",
     "Here are files my AI tool produced: [attach]. First check for exact copies by hash. Then group the "
     "ones that are near-identical and say how close each group is. Then list the groups I should look at "
     "myself, and tell me what each test can and can't show.",
     "Your turn. Paste this into Claude, with files your A I tool made. Check for exact copies by hash. "
     "Group the near identical ones, and say how close each group is. Then list the groups to look at "
     "yourself. The tests find candidates. Calling something a copy is still your call."),
)

FACTS = [
    ("B00/B03", "234 figure PNGs give 234 distinct MD5 hashes; 0 exact copies", "TRUE (measured 2026-12-14)",
     "md5 over index.json file_png entries, Medhavy/bio-art main c3387a9"),
    ("B00", "184 figures reuse a drawing (33 groups at 2/255)", "TRUE (measured)",
     "bio-art-audit/out/summary.json; re-run on c3387a9 → out-2026-12-13/summary.json, identical"),
    ("B02", "The reel said 16 figures were \"pixel-identical\"", "TRUE",
     "reel FACTCHECK.md row 5 (PARTIAL, Nov 2); original B06 narration"),
    ("B04", "Closest pair differs by ~0.57/255 mean grey at 64 px", "TRUE (measured)",
     "dupdetect.distances() minimum off-diagonal, 2026-12-14"),
    ("B05", "Precision 69% at t=1,2,5; 63% at t=6; 25% at t=8 (\"three of four wrong\")", "TRUE against the hand labels (measured, rounded); the hand labels are themselves noisy, see REPORT.md",
     "summary.json calibration: 0.687/0.689/0.688/0.629/0.251"),
    ("B05", "Threshold set at 2, strict end of the flat part", "TRUE", "dupdetect.py THRESHOLD = 2.0; REPORT.md"),
    ("B06", "Hand audit gave one drawing labels B and D; templates B and C each hold 2 drawings", "TRUE (checked by eye)",
     "bio-art-audit/out/disagree-fp.png, hand-template-B.png, hand-template-C.png"),
    ("B07", "49 molecule PNGs, 49 distinct MD5s; many near-identical; B06 rewritten, fact-check row 5", "TRUE",
     "reel FACTCHECK.md rows 5, 5d; re-cut beat_sheet.json B06 (2026-12-04)"),
    ("B08", "Code card shows dupdetect.py's distance core plus an md5 comparison", "TRUE (simplified to fit)",
     "dupdetect.py load()/distances(); md5 line is illustrative of the hash test run"),
    ("B09", "Which test answers which question", "JUDGMENT", "framed as advice"),
]

if __name__ == "__main__":
    sheet = SHEET
    sheet["metadata"]["series"] = "AI Fluency × Brutalist (film 9)"
    b01 = sheet["beats"][1]["shot"]["remotion"]["props"]
    b01.update(charMs=20, hesitateBetween=6, hesitateWithin=1, mistakeRate=2)
    assert "," not in b01["triggerWords"] + b01["replacementWords"]
    sheet["beats"][8]["shot"]["remotion"]["props"]["language"] = "python"
    sheet["beats"][7]["shot"]["remotion"]["props"]["topic"] = "WORKED EXAMPLE"  # build_films.py hardcodes "FILM 1 BUILD"
    for b in sheet["beats"]:
        p = b["shot"]["remotion"]["props"]
        assert all(len(l) <= 12 for l in p.get("labels", [])) or p.get("kind") == "chart", p.get("labels")
    folder = HERE / SLUG
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "beat_sheet.json").write_text(json.dumps(sheet, indent=1, ensure_ascii=False))
    paperwork(folder, sheet, FACTS)
    words = sum(len(b["narration_text"].split()) for b in sheet["beats"])
    print(f"{SLUG}: {len(sheet['beats'])} beats, {words} words")
