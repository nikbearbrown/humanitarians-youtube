#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16) for
"On Main, On Time" (Boopesh M., week 10 progress update).

Week covered: 13-19 Dec 2026. Built: 18-19 Dec 2026; corrected render 28 Dec 2026 (B60 and
Short B30 no longer say "I presented my work this week": he had not presented, and still has
not). The week was not over at build time, so every repository count is "so far", as of
Fri 18 Dec 2026, 9:23 pm New York time.

Every repository number spoken or shown comes from code/results.json (written by
code/week_stats.py) and is asserted here. Boopesh's own account of his week (reviews, slides
ready but not presented yet, no meeting with his new PM) comes from his chat answers relayed by
the coordinator on 18 Dec 2026, the correction relayed on 28 Dec 2026, and
../2026-12-19-weekly-report/README.md; it is labelled "my own account". No fellow other than Boopesh is named in any narration (asserted against
every fellow folder name on main).

Re-running preserves metadata.approvals / metadata.build and, per beat whose narration is
unchanged, the measured audio and render stamps. This script never writes an approval.
"""
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

REEL = Path(__file__).resolve().parent
R = json.loads((REEL / "code" / "results.json").read_text())
ME = R["me"]
REPORT10 = (REEL.parent / "2026-12-19-weekly-report" / "README.md").read_text()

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


def clock(s):
    """'Thu 2026-12-17 15:47 EST' -> ('Thu 17 Dec', '3:47 pm')"""
    dt = datetime.strptime(s[:20], "%a %Y-%m-%d %H:%M")
    return dt.strftime("%a ") + str(dt.day) + dt.strftime(" %b"), \
        f"{dt.hour % 12 or 12}:{dt.minute:02d} " + ("pm" if dt.hour >= 12 else "am")


N = {"prs": R["merged_prs"], "squash": R["squash_merges"], "work": R["new_work_folders"],
     "fellows": R["fellows_with_work"], "weekly": R["weekly_report_folders"],
     "weekly_fellows": R["weekly_report_fellows"], "slides": R["slides_new"],
     "slide_fellows": R["slides_new_fellows"], "mine": len(R["my_new_work_folders"])}
# ---- the story's claims, asserted against the run --------------------------------------
assert N == {"prs": 47, "squash": 2, "work": 183, "fellows": 42, "weekly": 96, "weekly_fellows": 20,
             "slides": 20, "slide_fellows": 15, "mine": 4}, ("results changed -- rewrite the narration", N)
P605, P650 = ME["605"], ME["650"]
D605, T605 = clock(P605["merged_ny"])
D650, T650 = clock(P650["merged_ny"])
assert (D605, T605) == ("Thu 17 Dec", "3:47 pm"), (D605, T605)       # "Thursday, December seventeenth, 3:47 pm"
assert (D650, T650) == ("Fri 18 Dec", "9:22 pm"), (D650, T650)       # "Friday, December eighteenth, 9:22 pm"
assert 4.5 <= P605["days_open"] < 5, P605["days_open"]               # "almost five days"
assert P605["commits"] == 13 and P605["changed_files"] == 119
assert ME["report_6_12_marked_backfill"] and ME["check_reads_main_in_record"]
assert P650["merged_in_window"] and R["as_of_label"] == "Fri 18 Dec 2026, 9:23 pm New York time"
assert sorted(f.split("/")[2] for f in R["my_new_work_folders"]) == [
    "2026-12-12-weekly-report", "2026-12-13-five-papers-one-lesson", "2026-12-13-the-1-n-surprise",
    "2026-12-19-weekly-report"]
# his own account: the phrases this film relies on are in his 13-19 Dec report
for phrase in ("Video and code review for Raman Effect and AI+1", "Presentation: not yet",
               "The slides below are ready", "I did not meet my new Project Manager",
               "Can AI Forecast Volatility?"):
    assert phrase in REPORT10, phrase

TITLE = "On Main, On Time"
SLUG = "on-main-on-time"
TOPIC = "Irreducibly Human"
COMPOSER = {"topic": TOPIC, "segment": TITLE, "folderLabel": "@HumanitariansAI", "modelLabel": "Claude"}

META = {
    "title": TITLE,
    "slug": SLUG,
    "skill": "ai-explainer",
    "kind_note": "weekly progress update (week 10); the week was not over at build time, counts are so far",
    "week": "Dec 13-19, 2026",
    "built": "2026-12-18..2026-12-19 (New York time), during the week covered; corrected render 2026-12-28",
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
    "pronounce": {"Kokoro": "kˈoʊkəɹoʊ", "Boopesh": "bˈuːpɛʃ", "Raman": "ɹˈɑːmən"},
    "date": "2026-12-19",
    "source": [
        "code/week_stats.py -> code/results.json + code/run.log (humanitarians-youtube main @ " + R["ref"][:8]
        + "; GitHub's main activity and merged-PR records saved as code/main_activity.json, code/github_prs.json; "
        "window Sun 13 Dec 2026 00:00 to Fri 18 Dec 21:23, America/New_York; run twice, identical)",
        "code/pr605.json, code/pr650.json (gh api pulls/605, pulls/650)",
        "fellows/boopesh-m/2026-12-12-weekly-report/README.md + FRICTIONAL.md on main (backfill label; "
        "'not on main, where the weekly check reads')",
        "fellows/boopesh-m/2026-12-19-weekly-report/README.md and Boopesh's chat answers of 18 Dec 2026 "
        "and the correction relayed on 28 Dec 2026 (his own account: reviews, slides ready but not presented "
        "yet, no meeting with his new PM)",
    ],
    "visual_policy": "Every repository number is read from code/results.json at render time. No fellow other "
                     "than Boopesh is named in narration or on screen (the new PM is not named). Boopesh's own "
                     "items carry a 'my own account' tag. The STEM video is named, with no numbers.",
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


ASK = 'claude "check main, not my branches: are my weekly reports there, and when did each one land?"'
ASK_OUT = [f"#605 merged into main · {D605}, {T605} New York",
           "6–12 Dec report on main · marked backfill",
           f"13–19 Dec report on main · {D650}, {T650} (#650)"]
TURN_CMD = ("In my copy of the fellows repository, check origin/main, not my branches. For every week since "
            "I joined (Sunday to Saturday, New York time), is there a dated weekly report folder for me on main, "
            "and when did it reach main? List first any week that is missing, or that reached main after the "
            "week ended.")
HW = {"text": "A report counts once it is written.", "face": "serif", "fontSize": 104, "lineSpacing": 1.3,
      "align": "center", "ink": "#2B2A26", "accent": "#A64B2A", "bg": "#FAF9F5",
      "triggerWords": "written", "replacementWords": "on main", "mistakeRate": 4, "charMs": 45,
      "hesitateBetween": 15, "seed": "boopesh-on-main", "yOffset": -40, "contextTitle": TITLE,
      "contextItems": [{"label": "Week 9 report", "detail": "open pull request, almost five days"},
                       {"label": "The weekly check", "detail": "reads main"},
                       {"label": "Week 10 report", "detail": f"on main {D650}"}]}

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about getting on main, on time: my week ten progress, for "
        "December thirteenth to nineteenth. This is an AI voice reading my script, and I asked Claude to check "
        "main, the repository's shared branch, for my weekly reports.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK, runningText="reading main…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    rem("B10", "OVERVIEW",
        "A report can be written, and still not count. It counts once it is on main, where the weekly check can see it.",
        "BrutalistHesitantWriter", HW,
        [{"at": 0.1, "event": "'A report counts once it is written.' types in"},
         {"at": 0.6, "event": "'written' turns accent and is replaced by 'on main'"}]),
    man("B20", "WEEK 9, OFF MAIN",
        "My week nine report, for December sixth to twelfth, was written, but it sat in an open pull request "
        "for almost five days. Professor Brown's weekly check reads main, so it could not see the report. On "
        "Thursday, December seventeenth, at three forty-seven in the afternoon, New York time, pull request six "
        "oh five merged into main.",
        "B20_OffMain",
        "Two lanes: 'pull request #605' (an open bar from Sat 12 Dec evening to Thu 17 Dec) and 'main' "
        "(the weekly check's eye on it); the merge arrow drops onto main at Thu 17 Dec 3:47 pm.",
        [{"at": "open pull request", "event": "PR lane bar grows: 4.8 days open"},
         {"at": "weekly check reads main", "event": "main lane lights; 'the weekly check reads main'"},
         {"at": "Thursday, December seventeenth", "event": "merge arrow to main: Thu 17 Dec, 3:47 pm"}]),
    man("B30", "WHAT IT CARRIED",
        "That one merge carried thirteen commits and one hundred and nineteen files: the report for December "
        "sixth to twelfth, the week nine slides, my two week nine videos, and the corrections to earlier weeks. "
        "The report is marked backfill, as Professor Brown asked.",
        "B30_Carried",
        "Four cards fill (report, slides, two videos, corrections) under '13 commits · 119 files'; the "
        "report's title line from main with '(backfill)' in accent.",
        [{"at": "thirteen commits", "event": "13 commits · 119 files"},
         {"at": "the report for", "event": "four cards fill"},
         {"at": "marked backfill", "event": "title line from main, '(backfill)' in accent"}]),
    man("B40", "THE LESSON",
        "So here is the lesson. A report counts only once it is on main. From this week, the report is "
        "posted and merged inside the week. This week's report reached main on Friday, December eighteenth, at "
        "nine twenty-two in the evening, a day before the week ends.",
        "B40_Lesson",
        "Dark beat: the headline; a week strip Sun 13 - Sat 19 with a marker at Fri 18 Dec 9:22 pm, "
        "'#650 merged into main', inside the week.",
        [{"at": "A report counts only", "event": "headline"},
         {"at": "From this week", "event": "week strip draws"},
         {"at": "This week's report", "event": "marker drops on Fri 9:22 pm, inside the week"}]),
    man("B50", "THE REPOSITORY SO FAR",
        f"The whole fellows repository, so far this week, as of Friday at nine twenty-three in the evening: "
        f"{w(N['prs'])} pull requests merged into main, {w(N['squash'])} of them as squash merges. "
        f"{w(N['work']).capitalize()} new dated work folders, from {w(N['fellows'])} fellows, and "
        f"{w(N['mine'])} of them are mine. {w(N['weekly']).capitalize()} new folders named for a week or a "
        f"report, from {w(N['weekly_fellows'])} fellows. And {w(N['slides'])} new slides dot H T M L files, "
        f"from {w(N['slide_fellows'])} fellows.",
        "B50_Repo",
        "Four number tiles from results.json: 47 merged PRs (2 squash), 183 dated work folders (42 fellows; "
        "4 mine), 96 week/report-named folders (20 fellows; a name check), 20 slides.html (15 fellows).",
        [{"at": "pull requests", "event": "tile 1"}, {"at": "new dated work folders", "event": "tile 2"},
         {"at": "are mine", "event": "'4 are mine'"}, {"at": "named for a week", "event": "tile 3"},
         {"at": "slides dot", "event": "tile 4"}]),
    man("B60", "MY WEEK",
        "The rest is my own account. I kept reviewing videos and code for the Raman Effect and AI plus one "
        "projects. My week ten slides are ready, but I have not presented them yet. I did not meet my new "
        "project manager this week. And this week's STEM video, on whether AI can forecast market volatility, "
        "is being built alongside this one.",
        "B60_MyWeek",
        "Three cards with a 'my own account' tag (reviews; slides ready, not presented yet; no meeting with "
        "my new PM, accent stripe); "
        "then a teal card: this week's STEM video 'Can AI Forecast Volatility?', being built.",
        [{"at": "my own account", "event": "tag"}, {"at": "I kept reviewing", "event": "card 1"},
         {"at": "My week ten slides", "event": "card 2"},
         {"at": "I did not meet", "event": "card 3 (accent stripe)"},
         {"at": "STEM video", "event": "STEM card"}]),
    rem("B80", "YOUR TURN",
        "Your turn. Paste this into Claude inside your copy of the fellows repository. It checks main, not your "
        "branches, for a dated report for every week, and says when each one reached main. Any week that is "
        "missing, or arrived late, comes first.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Your turn.", command=TURN_CMD,
             runningText="paste this into Claude inside your copy of the fellows repository…", output=[]),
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
        "Hi, I am Boopesh M., and this video is about getting my weekly report on main, on time. This is an "
        "AI voice reading my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK, runningText="reading main…",
             output=[ASK_OUT[0], ASK_OUT[2]]),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "two result lines land"}]),
    man("B10", "OFF MAIN",
        "My week nine report sat in an open pull request for almost five days, and the weekly check reads "
        "main. It merged on Thursday, December seventeenth, marked backfill.",
        "B10_OffMain",
        "Portrait: PR #605 bar, 4.8 days open; merge arrow onto main, Thu 17 Dec 3:47 pm; '(backfill)'.",
        [{"at": "open pull request", "event": "PR bar"}, {"at": "weekly check", "event": "main lane"},
         {"at": "It merged", "event": "merge arrow, date"}]),
    man("B20", "ON TIME",
        f"The lesson: a report counts only once it is on main. This week's report reached main on Friday "
        f"evening, inside the week. So far this week, {w(N['prs'])} pull requests merged into main.",
        "B20_OnTime",
        "Portrait, dark: headline; week strip Sun-Sat with the Fri 9:22 pm marker; '47 merged PRs so far'.",
        [{"at": "a report counts", "event": "headline"}, {"at": "This week's report", "event": "marker"},
         {"at": "So far", "event": "47 merged PRs so far"}]),
    man("B30", "MY WEEK",
        "By my own account, I kept up my video and code reviews. My week ten slides are ready, but I have not "
        "presented them yet. I did not meet my new project manager this week.",
        "B30_MyWeek",
        "Portrait: three 'my own account' cards (reviews; slides ready, not presented yet; outlined: no meeting "
        "with my new PM).",
        [{"at": "reviews", "event": "card 1"}, {"at": "My week ten slides", "event": "card 2"},
         {"at": "I did not meet", "event": "card 3 (outlined)"}]),
    man("B90", "OUTRO",
        "I'm Boopesh M., a Humanitarians AI fellow. Thanks for watching, and please subscribe.",
        "B90_Outro",
        "Portrait Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "subscribe", "event": "SUBSCRIBE pill presses"}]),
]

# no fellow other than the narrator is named in any narration (every fellow folder on main)
_repo = REEL.parents[2]
_names = subprocess.run(["git", "-C", str(_repo), "ls-tree", "--name-only", R["ref"], "fellows/"],
                        check=True, capture_output=True, text=True).stdout.split()
NOT_FELLOWS = {"boopesh", "chapter", "example", "project", "medhavy", "profiles", "status"}
FELLOW_FIRST = sorted({p.split("/")[1].split("-")[0].lower() for p in _names
                       if re.fullmatch(r"fellows/[a-z]+(-[a-z]+)+", p)} - NOT_FELLOWS)
assert "tanmay" in FELLOW_FIRST and len(FELLOW_FIRST) > 30
for b in LANDSCAPE + SHORT:
    low = b["narration_text"].lower()
    for f in FELLOW_FIRST:
        if len(f) >= 3:
            assert not re.search(r"\b" + re.escape(f) + r"\b", low), (b["beat_id"], f)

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
