#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16) for
"The Week Slides Became Required" (Boopesh M.). Backfill for the week of 29 Nov - 5 Dec
2026, made on 7 Dec 2026.

Every repository number spoken or shown comes from code/results.json (written by
code/week_stats.py) and is asserted here. Boopesh's own week comes only from
../2026-12-05-weekly-report-backfill/README.md (his own account), checked below by
looking for its phrases. No fellow is named in the narration (asserted).

Re-running preserves metadata.approvals / metadata.build and, per beat whose narration is
unchanged, the measured audio and render stamps. This script never writes an approval.
"""
import json
import re
from pathlib import Path

REEL = Path(__file__).resolve().parent
R = json.loads((REEL / "code" / "results.json").read_text())
REPORT = (REEL.parent / "2026-12-05-weekly-report-backfill" / "README.md").read_text()

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen " \
       "fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def w(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " and " + w(n % 100))


N = {
    "prs": R["merged_prs"], "squash": R["squash_merges"], "work": R["new_work_folders"],
    "fellows": R["fellows_with_work"], "in_week": R["work_by_date"]["in week"],
    "earlier": R["work_by_date"]["before week"], "weekly": R["weekly_report_folders"],
    "weekly_fellows": R["weekly_report_fellows"], "slides": R["slides_after_rule"],
    "slide_fellows": R["slides_after_rule_fellows"], "pres": R["slides_in_presentation_folder"],
    "later": R["slides_after_week_to_ref"], "nov": R["slides_added_nov_29_30"],
}
# ---- the story's claims, asserted against the run --------------------------------------
assert N == {"prs": 40, "squash": 6, "work": 142, "fellows": 29, "in_week": 40, "earlier": 102,
             "weekly": 38, "weekly_fellows": 12, "slides": 10, "slide_fellows": 4, "pres": 4,
             "later": 10, "nov": 0}, ("results changed -- rewrite the narration numbers", N)
assert R["rule_commit"]["date"].startswith("Fri 2026-11-20")                     # "On November twentieth"
assert all(s["arrived"].startswith("Fri 2026-12-04") for s in R["slides_list"])  # "all on Friday"
assert R["work_by_month"].get("2026-09", 0) > 0                                   # "some from September"
assert R["other_new_html"] == ["fellows/anjana-n/2026-12-04-weekly-work-progress/presentation-slides.html"]
# Boopesh's own week: only what his report says (his own account)
for phrase in ("Video and code review for Raman Effect and AI+1",
               "Research and planning for the AI-in-finance series",
               "No video was finished during the week itself",
               "no deck was saved during the week",
               "there was no PM meeting this week",
               "to log each week in the week itself; from the week of 6 Dec I do"):
    assert phrase in REPORT, phrase
# Correction from Boopesh himself (8 Dec 2026, relayed by the coordinator): there was NO meeting with his
# Project Manager in 29 Nov - 5 Dec, so nothing was presented. This overrides the report's "Team meeting" item.
NO_PM_MEETING = True

TITLE = "The Week Slides Became Required"
SLUG = "slides-became-required"
TOPIC = "Irreducibly Human"
LABEL = "Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026."
COMPOSER = {"topic": TOPIC, "segment": TITLE, "folderLabel": "@HumanitariansAI", "modelLabel": "Claude"}

META = {
    "title": TITLE,
    "slug": SLUG,
    "skill": "ai-explainer",
    "kind_note": "progress update; " + LABEL,
    "backfill": {"covers": "2026-11-29..2026-12-05", "made_on": "2026-12-07", "label": LABEL},
    "creator": "Boopesh M.",
    "fellow": "Boopesh M.",
    "brand": "claude-hai",
    "channel": "claude-hai",
    "channel_title": "",
    "topic": TOPIC,
    "audience": "HAI",
    "register": "Plain",
    "engine": "kokoro",
    "voice_kokoro": "am_onyx",
    "voice_policy": "persistent-fellow-selected",
    "palette": "claude",
    "pronounce": {"Kokoro": "kˈoʊkəɹoʊ", "Raman": "ɹˈɑːmən"},
    "date": "2026-12-07",
    "source": [
        "code/week_stats.py -> code/results.json + code/run.log (humanitarians-youtube main @ "
        + R["ref"][:8] + "; window Sun 29 Nov - Sat 5 Dec 2026, America/New_York; run twice, identical)",
        "fellows/README.md (slide rule, added in " + R["rule_commit"]["sha"][:8] + " on 2026-11-20)",
        "fellows/boopesh-m/2026-12-05-weekly-report-backfill/README.md (Boopesh's own account of his week)",
    ],
    "visual_policy": "Every repository number is read from code/results.json at render time. No fellow "
                     "is named in narration or on screen. Boopesh's own items carry an 'own account' tag.",
}


def rem(bid, act, narration, pattern, props, show):
    return {"beat_id": bid, "act": act, "narration_text": narration,
            "shot": {"type": "GRAPHIC", "source": "remotion", "lane": "bookend",
                     "motion": "illustrate", "show": show,
                     "remotion": {"pattern": pattern, "props": props}}}


def man(bid, act, narration, scene, intent, show):
    return {"beat_id": bid, "act": act, "narration_text": narration,
            "visual_intent": intent,
            "shot": {"type": "GRAPHIC", "source": "manim", "lane": "manim", "motion": "illustrate",
                     "show": show, "manim": {"scene_class": scene, "file": "scenes.py"}}}


ASK = ('claude "count the fellows repo for Nov 29 - Dec 5: merged PRs, new folders, '
       'and slides.html files after the Dec 1 rule"')
ASK_OUT = [f"{N['prs']} merged PRs · {N['work']} new work folders · {N['fellows']} fellows",
           f"{N['earlier']} of the {N['work']} dated before the week",
           f"{N['slides']} slides.html files, from {N['slide_fellows']} fellows"]
TURN_CMD = ("List every week since Dec 1, 2026 (Sunday to Saturday). For each one, check my fellows "
            "folder for a dated subfolder holding slides.html and FRICTIONAL.md. Show me the missing "
            "weeks by date.")

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about the week slides became required: November "
        "twenty-ninth to December fifth, in the fellows' repository. This is an AI voice reading my "
        "script, and I asked Claude to count that week in the git history.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK, runningText="reading the git history…",
             output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    man("B10", "THE RULE",
        "On November twentieth, the fellows' guide gained a rule. Starting December first, each weekly "
        "presentation deck goes into the repository, in its own dated folder, as a file named slides "
        "dot H T M L. This was the first week under that rule.",
        "B10_Rule",
        "A short timeline: Nov 20 (rule added), Dec 1 (rule starts), the week band Nov 29 - Dec 5; a card "
        "quoting the rule's two key lines from fellows/README.md.",
        [{"at": "November twentieth", "event": "timeline: the Nov 20 tick lights"},
         {"at": "Starting December first", "event": "Dec 1 tick lights; the rule card types in"},
         {"at": "slides", "event": "'slides.html' in accent"},
         {"at": "first week", "event": "the week band shades"}]),
    man("B20", "THE WEEK",
        f"That week, {w(N['prs'])} pull requests merged into main, {w(N['squash'])} of them as squash "
        f"merges. And {w(N['work'])} new dated work folders landed, from {w(N['fellows'])} fellows.",
        "B20_Week",
        "Three big number tiles from results.json: 40 merged PRs (6 squash), 142 new dated work folders, "
        "29 fellows.",
        [{"at": "pull requests", "event": "tile 1: 40 merged PRs"},
         {"at": "squash", "event": "sub-line: 6 squash merges"},
         {"at": "new dated work folders", "event": "tile 2: 142"},
         {"at": "fellows", "event": "tile 3: 29"}]),
    man("B30", "CATCH-UP",
        f"But look at the dates in their names. Only {w(N['in_week'])} are dated inside the week. "
        f"{w(N['earlier']).capitalize()} carry earlier dates, some from September: they reached main "
        "after the dates they carry. This video is the same kind of thing: a backfill, made on "
        "December seventh.",
        "B30_CatchUp",
        "Bars: new work folders by the date in their name (Sep, Oct, Nov 1-28, this week); the week's "
        "bar in teal, earlier ones in muted ink; split readout 40 in week / 102 earlier.",
        [{"at": "dates in their names", "event": "month bars grow"},
         {"at": "inside the week", "event": "the week's bar lights in teal: 40"},
         {"at": "carry earlier dates", "event": "earlier bars outlined: 102"},
         {"at": "backfill", "event": "tag: this video = backfill, made 7 Dec"}]),
    man("B40", "WEEKLY REPORTS",
        f"{w(N['weekly']).capitalize()} new folders, from {w(N['weekly_fellows'])} fellows, have week or "
        "report in their name. That's a name check, not a reading, so treat it as a rough count of "
        "weekly reports.",
        "B40_WeeklyReports",
        "A grid of 38 small folder tiles; the rule 'name has week or report' as a caption; a 'name "
        "check only' tag.",
        [{"at": "new folders", "event": "38 tiles fill in"},
         {"at": "name check", "event": "'name check, not a reading' tag"}]),
    man("B50", "THE SLIDES",
        f"Now the slides. Before December first that week, none arrived. From December first to the end "
        f"of the week, {w(N['slides'])} slides dot H T M L files reached main, from {w(N['slide_fellows'])} "
        f"fellows, and all {w(N['slides'])} came on Friday. One more deck was saved under another name, "
        f"so a strict check misses it. By Monday afternoon, {w(N['later'])} more had arrived.",
        "B50_Slides",
        "Seven day columns Sun-Sat; Sun/Mon greyed 'before the rule'; ten slide tiles stack on Friday; "
        "readouts: 10 files · 4 fellows (of 29 with new work); 'presentation-slides.html: not counted'; "
        "'+10 more by Mon 7 Dec'.",
        [{"at": "none arrived", "event": "Sun and Mon columns: 0"},
         {"at": "reached main", "event": "ten tiles drop onto Friday"},
         {"at": "another name", "event": "a hollow tile: presentation-slides.html, not counted"},
         {"at": "By Monday", "event": "+10 more by Mon 7 Dec"}]),
    man("B60", "MY WEEK",
        "My own week, as I reported it. I reviewed videos and code for the Raman Effect and AI plus one "
        "projects. I read back through my AI-in-finance papers, and planned the next one. There was no meeting with my "
        "project manager that week, so nothing was presented. All of that is my own account. I finished no video that week, "
        "and saved no slide deck.",
        "B60_MyWeek",
        "Three cards with an 'own account' tag: reviews (Raman Effect, AI+1), research and planning "
        "(AI-in-finance papers, the next one), and an outlined card: no meeting with my PM, nothing presented; then "
        "two outlined cards: no video finished, no deck saved.",
        [{"at": "I reviewed", "event": "card 1"},
         {"at": "I read back", "event": "card 2"},
         {"at": "no meeting", "event": "card 3 (outlined): no PM meeting, nothing presented"},
         {"at": "my own account", "event": "'own account' tag lights on all three"},
         {"at": "I finished no video", "event": "two hollow cards: no video, no deck"}]),
    man("B70", "TAKEAWAY",
        "So the takeaway. A rule shows up in the record only when the file does. In that first week, "
        f"{w(N['slides'])} decks did, and mine didn't. As my report says, from the week of December sixth, "
        "I log each week in the week itself.",
        "B70_Takeaway",
        "Dark takeaway: 'a rule shows up when the file does'; 10 slide tiles + one hollow tile (mine); "
        "the commitment line quoted from the weekly report.",
        [{"at": "only when the file does", "event": "headline"},
         {"at": "decks did", "event": "ten tiles, one hollow"},
         {"at": "As my report says", "event": "commitment line"}]),
    rem("B80", "YOUR TURN",
        "Your turn. Paste this into Claude inside your fellows folder. It lists every week since "
        "December first, and checks each one for a dated folder with slides dot H T M L and a "
        "frictional log. You get the missing weeks, by date.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Your turn.", command=TURN_CMD,
             runningText="paste this into Claude inside your own fellows folder…"),
        [{"at": 0.15, "event": "the suggested prompt types into the composer"},
         {"at": 0.6, "event": "the prompt holds while it is explained"}]),
    man("B90", "OUTRO",
        "I'm Boopesh M., a Humanitarians AI fellow on the Brutalist team. Thanks for watching, and "
        "please subscribe.",
        "B90_Outro",
        "Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits, narration and data lines.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "subscribe", "event": "SUBSCRIBE pill presses"}]),
]

SHORT = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about the week slides became required. This is an AI "
        "voice reading my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK, runningText="reading the git history…",
             output=ASK_OUT[1:], segment="Slides Became Required"),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "two result lines land"}]),
    man("B10", "THE SLIDES",
        f"From December first, fellows save each weekly deck as slides dot H T M L. In that first week, "
        f"{w(N['slides'])} arrived on main, from {w(N['slide_fellows'])} fellows, and all of them came "
        "on Friday.",
        "B10_Slides",
        "Portrait: seven day rows Sun-Sat, ten slide tiles land on Friday; 10 files · 4 fellows.",
        [{"at": "From December first", "event": "rule line"},
         {"at": "arrived", "event": "ten tiles land on Friday"}]),
    man("B20", "THE WEEK",
        f"The same week, {w(N['prs'])} pull requests merged, and {w(N['work'])} dated work folders "
        f"landed. But {w(N['earlier'])} of them carry dates from before the week.",
        "B20_Week",
        "Portrait: 40 PRs, 142 folders, a split bar 40 in week / 102 earlier.",
        [{"at": "pull requests", "event": "40"},
         {"at": "dated work folders", "event": "142"},
         {"at": "before the week", "event": "split bar: 102 earlier"}]),
    man("B30", "MY WEEK",
        "My own week, by my own account: reviews for Raman Effect and AI plus one, research on "
        "AI-in-finance papers. No meeting with my project manager, so nothing presented. No video finished, "
        "and no deck saved.",
        "B30_MyWeek",
        "Portrait: three 'own account' cards, two hollow cards.",
        [{"at": "reviews", "event": "three cards"},
         {"at": "No video finished", "event": "two hollow cards"}]),
    man("B90", "OUTRO",
        "I'm Boopesh M., a Humanitarians AI fellow. Thanks for watching, and please subscribe.",
        "B90_Outro",
        "Portrait Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "subscribe", "event": "SUBSCRIBE pill presses"}]),
]

# no fellow other than the narrator is named in any narration
FELLOW_DIRS = sorted({p["folder"].split("/")[1] for p in R["work_folders"]})
for b in LANDSCAPE + SHORT:
    low = b["narration_text"].lower()
    for f in FELLOW_DIRS:
        first = f.split("-")[0]
        assert not re.search(r"\b" + re.escape(first) + r"\b", low), (b["beat_id"], f)

KEEP_BEAT = ("actual_duration_s", "audio_file", "build", "render_duration_s")


def write(folder, beats, extra_meta):
    for b in beats:
        assert re.fullmatch(r"B[0-9]0", b["beat_id"]), b["beat_id"]
    path = folder / "beat_sheet.json"
    old = json.loads(path.read_text()) if path.exists() else {"metadata": {}, "beats": []}
    oldb = {b["beat_id"]: b for b in old.get("beats", [])}
    meta = dict(META, **extra_meta)
    for k in ("approvals", "build"):           # preserved, never created here
        if k in old.get("metadata", {}):
            meta[k] = old["metadata"][k]
    for b in beats:
        o = oldb.get(b["beat_id"])
        b["estimated_duration_s"] = round(len(b["narration_text"].split()) / 2.6 + 0.8, 1)
        if o and o.get("narration_text") == b["narration_text"]:
            for k in KEEP_BEAT:
                if k in o:
                    b[k] = o[k]
            orem = (o.get("shot") or {}).get("remotion") or {}
            if "rendered" in orem and (b["shot"].get("remotion") or {}).get("props") is not None:
                b["shot"]["remotion"]["rendered"] = orem["rendered"]
        rem_ = b["shot"].get("remotion")
        if rem_ is not None:
            d = b.get("actual_duration_s") or b["estimated_duration_s"]
            rem_["props"]["durationSeconds"] = float(d)
    total = sum(b.get("actual_duration_s") or b["estimated_duration_s"] for b in beats)
    meta["total_estimated_duration_seconds"] = round(total, 2)
    path.write_text(json.dumps({"metadata": meta, "beats": beats}, indent=2, ensure_ascii=False) + "\n")
    print(f"{path}: {len(beats)} beats, ~{total:.1f}s, "
          f"{sum(len(b['narration_text'].split()) for b in beats)} words")
    return total


if __name__ == "__main__":
    t1 = write(REEL, LANDSCAPE, {"aspect_ratio": "16:9", "resolution": "3840x2160"})
    t2 = write(REEL / "short", SHORT, {
        "aspect_ratio": "9:16", "resolution": "2160x3840", "slug": SLUG + "-short",
        "kind": "short", "derived_from": SLUG,
        "reformat": "native portrait: its own beat sheet and scenes, never a crop",
        "short_validation": {"status": "ready", "errors": []}})
    assert t1 < 180 and t2 < 180
