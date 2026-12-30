#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16) for
"A Quiet Week, On the Record" (Boopesh M., week 11 progress update, BACKFILL).

Week covered: Sun 20 - Sat 26 Dec 2026 (New York time). Built: Mon 28 Dec 2026 (New York time), two
days after the week ended: no video was made during the week. The narration says "backfill" in its first
beat. At Boopesh's request (re-render, 28 Dec) the video itself never states the build date or the date
of the week 11 report merge; the dates stay in README.md, BUILD-LOG.md and this sheet's metadata.

Every number spoken or shown comes from code/results.json (written by code/week_stats.py) and is
asserted here. Boopesh's own account of his week (reviews, hours, no PM meeting, no presentation, what
is next from his PM's email of 28 Dec) is in results.json under "stated" and in his week 11 report on
main; it is labelled "my own account". No fellow other than Boopesh is named in any narration
(asserted against every fellow folder name on main); the makers of the reviewed videos are not named.

Re-running preserves metadata.approvals / metadata.build and, per beat whose narration is
unchanged, the measured audio and render stamps. This script never writes an approval.
"""
import json
import re
import subprocess
from datetime import date, datetime
from pathlib import Path

REEL = Path(__file__).resolve().parent
R = json.loads((REEL / "code" / "results.json").read_text())
ME, ST = R["me"], R["stated"]
NX = ST["next"]

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen " \
       "fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
ORD = {4: "fourth", 18: "eighteenth", 20: "twentieth", 26: "twenty-sixth"}


def w(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " and " + w(n % 100))


def clock(s):
    """'Mon 2026-12-28 17:34 EST' -> ('Mon 28 Dec', '5:34 pm')"""
    dt = datetime.strptime(s[:20], "%a %Y-%m-%d %H:%M")
    return dt.strftime("%a ") + str(dt.day) + dt.strftime(" %b"), \
        f"{dt.hour % 12 or 12}:{dt.minute:02d} " + ("pm" if dt.hour >= 12 else "am")


N = {"updates": R["main_updates_in_window"], "snaps": R["my_folder_snapshots_checked"],
     "my_changes": R["my_folder_changes_in_window"], "my_prs": len(R["my_prs_merged_in_window"]),
     "my_new": len(R["my_new_folders_in_window"]),
     "prs": R["merged_prs"], "squash": R["squash_merges"], "work": R["new_work_folders"],
     "fellows": R["fellows_with_work"], "weekly": R["weekly_report_folders"],
     "weekly_fellows": R["weekly_report_fellows"], "slides": R["slides_new"],
     "slide_fellows": R["slides_new_fellows"]}
# ---- the story's claims, asserted against the run --------------------------------------
assert N == {"updates": 43, "snaps": 44, "my_changes": 0, "my_prs": 0, "my_new": 0, "prs": 25, "squash": 0,
             "work": 90, "fellows": 30, "weekly": 19, "weekly_fellows": 14, "slides": 15,
             "slide_fellows": 12}, ("results changed -- rewrite the narration", N)
P650, P699 = ME["650"], ME["699"]
D650, T650 = clock(P650["merged_ny"])
D699, T699 = clock(P699["merged_ny"])
assert (D650, T650) == ("Fri 18 Dec", "9:22 pm") and P650["inside_its_week"]          # "inside its own week"
assert (D699, T699) == ("Mon 28 Dec", "5:34 pm") and not P699["inside_its_week"]      # "after the week ended" (date not said)
assert P699["calendar_days_after_last_day"] == 2                                     # record only; not said in the video
assert ME["report_20_26_marked_backfill"] and all(ME["report_phrases"].values()) \
    and all(ME["frictional_phrases"].values())
RV = ST["reviews"]
assert [(r["row"], r["title"], r["videos"]) for r in RV] == [
    (51, "STEM Week 1", 4), (52, "From Rules to RAG", 2), (53, "Why AI Can't Count Letters", 2)]
assert RV[0]["verdict"] == "Needs Modifications" and ST["review_videos_total"] == 8 and ST["hours"] == 20
assert not (ST["pm_meeting_in_week"] or ST["presented_in_week"] or ST["week10_slides_presented"]
            or ST["video_made_in_week"])
assert ST["videos_built_on"] == ST["toolkit_reinstalled_on"] == "2026-12-28"
assert (NX["standup_weekday"], NX["standup_time_eastern"], NX["standup_first"], NX["standup_postponed"],
        NX["report_max_words"], NX["this_week_videos"]) == ("Monday", "11:00", "2027-01-04", "2026-12-28", 200, 2)
assert NX["report_sections"] == ["what I shipped", "what didn't work", "what I'm doing next", "blockers"]
assert date(2027, 1, 4).weekday() == 0 and date(2026, 12, 20).weekday() == 6 and date(2026, 12, 26).weekday() == 5

TITLE = "A Quiet Week, On the Record"
SLUG = "a-quiet-week"
TOPIC = "Irreducibly Human"
WEEK = "Dec 20-26, 2026 (week 11)"
BUILT = "2026-12-28 (New York time), two days after the week ended -- BACKFILL"
COMPOSER = {"topic": TOPIC, "segment": TITLE, "folderLabel": "@HumanitariansAI", "modelLabel": "Claude"}

META = {
    "title": TITLE,
    "slug": SLUG,
    "skill": "ai-explainer",
    "kind_note": "weekly progress update (week 11), BACKFILL: built on Mon 28 Dec 2026 for 20-26 Dec 2026; "
                 "no video was made during the week",
    "week": "Dec 20-26, 2026",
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
    "pronounce": {"Kokoro": "kˈoʊkəɹoʊ", "Boopesh": "bˈuːpɛʃ", "Raman": "ɹˈɑːmən", "RAG": "ɹˈæɡ"},
    "date": "2026-12-28",
    "week_covered": WEEK,
    "built": BUILT,
    "backfill": True,
    "source": [
        "code/week_stats.py -> code/results.json + code/run.log (humanitarians-youtube origin/main @ " + R["ref"][:8]
        + ", read-only; GitHub's main activity and merged-PR records saved as code/main_activity.json, "
        "code/github_prs.json; window Sun 20 Dec 2026 00:00 to Sat 26 Dec 23:59:59, America/New_York; "
        "run twice, identical)",
        "code/pr650.json, code/pr699.json (gh api pulls/650, pulls/699); code/pr699_on_main.json (gh api: "
        "#699's merge commit 26322f05 = main, report blobs match)",
        "fellows/boopesh-m/2026-12-26-weekly-report-backfill/README.md + FRICTIONAL.md on main via #699 "
        "(review rows, hours, no PM meeting, slides not presented, toolkit reinstalled 28 Dec)",
        "Boopesh's chat answers and his project manager's email of 28 Dec 2026, relayed by the coordinator "
        "(his own account: results.json 'stated')",
    ],
    "visual_policy": "Every number is read from code/results.json at render time. No fellow other than Boopesh "
                     "is named in narration or on screen (his PM and the makers of the reviewed videos are not "
                     "named). Boopesh's own items carry a 'my own account' tag. Backfill is said in B00. At "
                     "Boopesh's request the video never states the build date (28 Dec) or the date of the week "
                     "11 report merge; those dates are kept in README.md, BUILD-LOG.md and this metadata.",
    "library_check": "./art scenes searched for an empty-week strip, a two-report on-time/late timeline, a "
                     "next-steps checklist and a review-log count: no data-bound match (hits were brand "
                     "timelines and install checklists). Bookends reuse ClaudeComposerAsk, "
                     "ClaudeComposerAsk916 and BrutalistHesitantWriter, as the week 10 reels did; body beats "
                     "are custom Manim drawn from results.json.",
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


ASK = 'claude "check main: did anything from my folder land during 20–26 Dec, New York time?"'
ASK_OUT = [f"20–26 Dec · {N['updates']} updates to main · my folder: {N['my_changes']} changes",
           "week 11 report on main · after the week (#699)",
           f"week 10 report on main · {D650}, {T650} (#650)"]
HW = {"text": "A quiet week can skip its report.", "face": "serif", "fontSize": 104, "lineSpacing": 1.3,
      "align": "center", "ink": "#2B2A26", "accent": "#A64B2A", "bg": "#FAF9F5",
      "triggerWords": "can skip", "replacementWords": "still needs", "mistakeRate": 4, "charMs": 45,
      "hesitateBetween": 15, "seed": "boopesh-quiet-week", "yOffset": -40, "contextTitle": TITLE,
      "contextItems": [{"label": "Week covered", "detail": "20–26 Dec 2026"},
                       {"label": "Backfill", "detail": "for week 11"},
                       {"label": "My folder on main", "detail": f"{N['my_changes']} changes that week"}]}

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M. This video is a backfill: my week eleven progress update, for December twentieth "
        "to twenty-sixth. This is an AI voice reading my script. I asked Claude to check main, the repository's shared branch, for that week.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK, runningText="reading main…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    rem("B10", "OVERVIEW",
        "A quiet week can feel like a week with nothing to report. It is not. A quiet week still needs its "
        "report, and on time.",
        "BrutalistHesitantWriter", HW,
        [{"at": 0.1, "event": "'A quiet week can skip its report.' types in"},
         {"at": 0.6, "event": "'can skip' turns accent and is replaced by 'still needs'"}]),
    man("B20", "NOTHING ON MAIN",
        f"First, the record. From Sunday, December twentieth, to Saturday, December twenty-sixth, New York "
        f"time, main changed {w(N['updates'])} times. Claude checked my folder after every one of those changes. "
        f"It did not change once. Nothing of mine reached main that week.",
        "B20_NothingOnMain",
        "Week strip Sun 20 - Sat 26 Dec: per-day pull requests merged into main for the whole repository "
        "(teal), a flat 'fellows/boopesh-m' lane underneath with '0 changes · checked after all 43 updates'.",
        [{"at": "main changed", "event": "per-day bars grow; '43 updates to main'"},
         {"at": "Claude checked my folder", "event": "my lane draws, flat"},
         {"at": "It did not change once", "event": "'0 changes' lands in accent"}]),
    man("B30", "MY WEEK",
        f"The work itself is my own account. It was Christmas week, and I reviewed videos: "
        f"{w(ST['review_videos_total'])} of them, logged in rows fifty-one to fifty-three of the team's review "
        f"log. {w(RV[0]['videos']).capitalize()} videos of STEM Week One, which I marked Needs Modifications, "
        f"{w(RV[1]['videos'])} of From Rules to RAG, and {w(RV[2]['videos'])} of Why AI Can't Count Letters. "
        f"In all, {w(ST['hours'])} hours, on video review and video work.",
        "B30_Reviews",
        "MY OWN ACCOUNT tag; three row cards (51 STEM Week 1 · 4 videos · Needs Modifications; 52 From Rules "
        "to RAG · 2; 53 Why AI Can't Count Letters · 2); totals '8 videos' and '20 hours'.",
        [{"at": "my own account", "event": "tag"}, {"at": "rows fifty-one", "event": "'8 videos · rows 51–53'"},
         {"at": "videos of STEM", "event": "row 51 card"}, {"at": "of From Rules", "event": "row 52 card"},
         {"at": "of Why AI", "event": "row 53 card"}, {"at": "In all", "event": "'20 hours' tile"}]),
    man("B40", "WHAT DID NOT HAPPEN",
        "Here is what did not happen. I did not meet my new project manager, and I did not present, so my week "
        "ten slides are still not presented. No video was made during the week.",
        "B40_NotDone",
        "Three cards with accent stripes (no meeting with my new PM; no presentation, week 10 slides still not "
        "presented; no video made during the week).",
        [{"at": "I did not meet", "event": "card 1"}, {"at": "I did not present", "event": "card 2"},
         {"at": "No video was made", "event": "card 3"}]),
    man("B50", "TWO REPORTS",
        "The difference shows on the record. My week ten report reached main on Friday, December eighteenth, "
        "inside its own week. My week eleven report reached main after the week ended. So it is labelled backfill, and so are "
        "these two videos.",
        "B50_TwoReports",
        "Two week strips: week 10 (13-19 Dec) with the #650 marker inside, Fri 9:22 pm; week 11 (20-26 Dec) "
        "with the #699 marker in one cell after the week, '#699 · after the week ended' (no date shown); a "
        "'(backfill)' tag.",
        [{"at": "My week ten report", "event": "week 10 strip + marker inside"},
         {"at": "My week eleven report", "event": "week 11 strip + marker outside"},
         {"at": "labelled backfill", "event": "'(backfill)' in accent"}]),
    man("B60", "THE REPOSITORY THAT WEEK",
        f"The rest of the fellows repository kept moving through the holiday. That week, {w(N['prs'])} pull "
        f"requests merged into main. {w(N['work']).capitalize()} new dated work folders arrived, from "
        f"{w(N['fellows'])} fellows. {w(N['weekly']).capitalize()} new folders were named for a week or a "
        f"report, from {w(N['weekly_fellows'])} fellows. And {w(N['slides'])} new slides dot H T M L files, from "
        f"{w(N['slide_fellows'])} fellows. None of them were mine.",
        "B60_Repo",
        "Four number tiles from results.json: 25 merged PRs, 90 dated work folders (30 fellows), 19 "
        "week/report-named folders (14 fellows; a name check), 15 slides.html (12 fellows); 'none of them mine'.",
        [{"at": "pull requests", "event": "tile 1"}, {"at": "new dated work folders", "event": "tile 2"},
         {"at": "named for a week", "event": "tile 3"}, {"at": "slides dot", "event": "tile 4"},
         {"at": "None of them", "event": "'none of them mine'"}]),
    man("B70", "THE LESSON",
        "The honest lesson. In a holiday week, work that is not recorded during the week has to be labelled "
        "backfill afterwards. So from now on, my report goes up before the Monday standup.",
        "B70_Lesson",
        "Dark beat: headline 'Record the week inside the week'; two rows (recorded during the week -> counts "
        "for that week; recorded after -> labelled backfill); rule box 'From now on: my report is up before the "
        "Monday standup'.",
        [{"at": "The honest lesson", "event": "headline"}, {"at": "In a holiday week", "event": "two rows"},
         {"at": "So from now on", "event": "rule box"}]),
    man("B80", "WHAT'S NEXT",
        "What is next, from my project manager's email. A weekly team standup, on "
        "Mondays at eleven A M Eastern, starts on January fourth. Before each call, my dated weekly report must "
        f"be live in my fellows folder, in under {w(NX['report_max_words'])} words: what I shipped, what didn't "
        "work, what I'm doing next, and blockers. This week there is also a short intro call with my project "
        f"manager, and this week's {w(NX['this_week_videos'])} videos, report and slides.",
        "B80_Next",
        "Standup card 'Mondays · 11 AM Eastern · from Mon 4 Jan'; four report headings with 'under 200 words'; "
        "'This week (27 Dec – 2 Jan)': intro call with my PM · 2 videos · report · slides. Tagged 'my own "
        "account of my PM's email'.",
        [{"at": "A weekly team standup", "event": "standup card"},
         {"at": "Before each call", "event": "four headings"},
         {"at": "This week there", "event": "this-week row"}]),
    man("B90", "OUTRO",
        "I'm Boopesh M., a Humanitarians AI fellow on the Brutalist team. Thanks for watching, and "
        "please subscribe.",
        "B90_Outro",
        "Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits, backfill and data lines.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "subscribe", "event": "SUBSCRIBE pill presses"}]),
]

SHORT = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M. This is a backfill for December twentieth to twenty-sixth, my week eleven. This is an AI voice reading my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK, runningText="reading main…",
             output=[ASK_OUT[0], ASK_OUT[1]]),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "two result lines land"}]),
    man("B10", "NOTHING ON MAIN",
        f"That week, main changed {w(N['updates'])} times, and nothing from my folder reached it. My week "
        "eleven report reached main after the week ended, so it is labelled backfill.",
        "B10_NothingOnMain",
        "Portrait: seven day rows Sun 20 - Sat 26 with per-day merged PR counts; 'my folder: 0 changes'; "
        "below the week, the #699 row 'after the week ended' (no date shown) with '(backfill)'.",
        [{"at": "main changed", "event": "day rows"}, {"at": "nothing from my folder", "event": "0 changes"},
         {"at": "My week", "event": "#699 row"}, {"at": "labelled backfill", "event": "(backfill)"}]),
    man("B20", "MY WEEK",
        f"By my own account, it was Christmas week. I reviewed {w(ST['review_videos_total'])} videos for the "
        f"team's review log, {w(ST['hours'])} hours in all. I did not meet my new project manager, and I did "
        "not present.",
        "B20_MyWeek",
        "Portrait: MY OWN ACCOUNT tag; '8 videos reviewed · rows 51–53'; '20 hours'; striped card 'no PM "
        "meeting, no presentation'.",
        [{"at": "I reviewed", "event": "8 videos"}, {"at": "hours in all", "event": "20 hours"},
         {"at": "I did not meet", "event": "striped card"}]),
    man("B30", "THE LESSON",
        "The lesson: in a holiday week, work not recorded during the week becomes a backfill. From now on, my "
        "report goes up before the Monday standup, starting January fourth.",
        "B30_Lesson",
        "Portrait, dark: headline; 'recorded after the week -> backfill'; 'Mon 4 Jan · 11 AM Eastern · report "
        "up before the call'.",
        [{"at": "The lesson", "event": "headline"}, {"at": "From now on", "event": "standup card"}]),
    man("B90", "OUTRO",
        "I'm Boopesh M., a Humanitarians AI fellow. Thanks for watching, and please subscribe.",
        "B90_Outro",
        "Portrait Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "subscribe", "event": "SUBSCRIBE pill presses"}]),
]

# backfill and the week covered are said in the first beat of both films
for beats in (LANDSCAPE, SHORT):
    t = beats[0]["narration_text"]
    assert "backfill" in t and "December twentieth to twenty-sixth" in t
# Boopesh's request (re-render, 28 Dec): the video never mentions 28 December -- not in narration, shots,
# Remotion props or scene files (code comments aside, scene text is checked as rendered strings below)
NO_28 = re.compile(r"twenty-eighth|\b28(th)? dec|dec(ember)? 28\b|\bmon 28\b|12-28|2026-12-28|five thirty-four|"
                   r"5:34|two days after", re.I)
for b in LANDSCAPE + SHORT:
    assert not NO_28.search(b["narration_text"]), (b["beat_id"], "narration mentions 28 Dec")
    assert not NO_28.search(json.dumps(b["shot"], ensure_ascii=False)), (b["beat_id"], "shot mentions 28 Dec")
    assert not NO_28.search(b.get("visual_intent", "")), (b["beat_id"], "visual_intent mentions 28 Dec")
for f in ("scenes.py", "short/scenes.py"):
    src = "\n".join(l for l in (REEL / f).read_text().splitlines() if not l.lstrip().startswith("#"))
    src = src.replace(str(REEL), "REEL")
    assert not NO_28.search(src.split('"""', 2)[-1]), (f, "scene text mentions 28 Dec")

# no fellow other than the narrator is named in any narration or on-screen string (every fellow folder on main)
_repo = REEL.parents[2]
_names = subprocess.run(["git", "-C", str(_repo), "ls-tree", "--name-only", R["ref"], "fellows/"],
                        check=True, capture_output=True, text=True).stdout.split()
NOT_FELLOWS = {"boopesh", "chapter", "example", "project", "medhavy", "profiles", "status"}
FELLOW_FIRST = sorted({p.split("/")[1].split("-")[0].lower() for p in _names
                       if re.fullmatch(r"fellows/[a-z]+(-[a-z]+)+", p)} - NOT_FELLOWS)
assert len(FELLOW_FIRST) > 30
_screen = [json.dumps(b["shot"], ensure_ascii=False) for b in LANDSCAPE + SHORT] + \
    [(REEL / f).read_text() for f in ("scenes.py", "short/scenes.py") if (REEL / f).exists()]
for b in LANDSCAPE + SHORT:
    low = b["narration_text"].lower()
    for f in FELLOW_FIRST:
        if len(f) >= 3:
            assert not re.search(r"\b" + re.escape(f) + r"\b", low), (b["beat_id"], f)
for s in _screen:
    for f in FELLOW_FIRST:
        if len(f) >= 3:
            assert not re.search(r"\b" + re.escape(f) + r"\b", s.lower()), ("on screen", f)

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
        b["estimated_duration_s"] = round(len(b["narration_text"].split()) / 3.1 + 0.6, 1)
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
    assert t1 < 180 and t2 < 60
