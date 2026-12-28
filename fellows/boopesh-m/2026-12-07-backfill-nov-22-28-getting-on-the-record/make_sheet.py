#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16) for
"Getting on the Record" (Boopesh M.). Backfill for the week of 22-28 Nov 2026, made on 7 Dec 2026.

Every number spoken or shown comes from code/results.json (code/week_stats.py over the
git history, plus the saved pull request record code/pr446.json) and is asserted here.
Facts about Boopesh's own week that have no file in a repository (his reviews) are spoken and
shown as his own account. 13 Dec: corrected at Boopesh's request: no PM meeting that week, so the
narration no longer says he presented at a team meeting.

Re-running preserves metadata.approvals and metadata.build (never created here), and per
beat (only while its narration is unchanged) the measured audio and render stamps.
"""
import json
import re
from pathlib import Path

REEL = Path(__file__).resolve().parent
R = json.loads((REEL / "code" / "results.json").read_text())
S, TW, ME, PW = R["summary"], R["this_week"], R["my_week"], R["week_before_recount"]

ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
        "fifteen sixteen seventeen eighteen nineteen").split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def w(n):
    assert isinstance(n, int) and 0 <= n < 100, n
    if n < 20:
        return ONES[n]
    t, o = divmod(n, 10)
    return TENS[t] + ("" if o == 0 else "-" + ONES[o])


N = {"prs": S["merged_prs"], "squash": S["squash_merges"], "folders": S["new_work_folders"],
     "fellows": S["fellows"], "fric": S["frictional_logs"], "before": S["name_dated_before_week"],
     "mine_before": ME["new_work_folders_this_week_by_name_date"]["before"],
     "mine_weekly": ME["n_weekly_folders"]}
# ---- the story's claims, asserted against the run ---------------------------------
assert R["ref"].startswith("48909251") and R["timezone"] == "America/New_York"
assert (N["prs"], N["squash"], N["folders"], N["fellows"], N["fric"]) == (28, 2, 77, 21, 68), \
    "results changed -- rewrite the narration numbers"
assert N["before"] == 52 and N["mine_before"] == 8 and N["mine_weekly"] == 10
assert S["name_dated_after_week"] == 0
assert ME["pr"] == 446 and ME["pr_author"] == "BoopeshMohanraj"
assert (ME["opened_utc"], ME["merged_utc"]) == ("2026-11-24 05:40", "2026-11-24 18:29")
assert ME["on_main_at_week_start"] is False
assert len(ME["new_work_folders_this_week"]) == 10
assert all("built 2026-11-23" in v for v in ME["build_log_first_lines"].values())
assert any("renewal" in f.lower() for f in ME["renewal_files"])
assert R["recount_minus_published"] == {"merged_prs": 0, "new_work_folders": 0, "fellows": 0, "frictional_logs": 0}

TITLE = "Getting on the Record"
SLUG = "getting-on-the-record"
TOPIC = "Irreducibly Human"
LABEL = "Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026."
COMPOSER = {"topic": TOPIC, "segment": TITLE, "folderLabel": "@HumanitariansAI", "modelLabel": "Claude"}

META = {
    "title": TITLE,
    "slug": SLUG,
    "skill": "ai-explainer",
    "kind_note": "progress update -- " + LABEL,
    "backfill": {"covers_week": "2026-11-22/2026-11-28", "made_on": "2026-12-07", "label": LABEL},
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
        + R["ref"][:8] + ", window Sun 22 Nov 00:00 to Sat 28 Nov 23:59:59 2026, America/New_York; run twice, identical)",
        "code/pr446.json: gh api repos/nikbearbrown/humanitarians-youtube/pulls/446, saved 2026-12-07",
        "fellows/boopesh-m: BUILD-LOG.md of the two 2026-11-22 folders (built 2026-11-23), "
        "renewal-requests/, weekly-hours/, 2026-11-28-weekly-report-backfill/ (reviews: "
        "Boopesh's own account). 13 Dec: corrected at Boopesh's request: no PM meeting that week",
    ],
    "visual_policy": "Every number is drawn from code/results.json at render time. No fellow other than "
                     "Boopesh is named in the narration; folders are counted, not named. Items with no "
                     "file in a repository are labelled 'my own account'.",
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


ASK = 'claude "what went on the record for me, Nov 22-28?"'
ASK_OUT = ["Nov 23: last week's two videos built",
           f"Nov 24: PR #{ME['pr']} opened and merged",
           f"Nov 22-28: {N['prs']} PRs merged on main"]
TURN_CMD = ("In this git repo, count the pull requests merged into main from Sun Nov 22 to Sat Nov 28 "
            "in New York time, including squash merges. Then list the new dated folders whose name "
            "carries an earlier date.")

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about getting my work on the record, in the week of "
        "November twenty-second to twenty-eighth. This is an AI voice reading my script.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK, runningText="reading the git history…",
             output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    rem("B10", "OVERVIEW",
        "Here's the lesson of that week. Work that lives on one machine can vanish. It only counts once "
        "it's on the record, where other people can open it and check it.",
        "BrutalistHesitantWriter",
        {"text": "Work counts when it is finished.", "face": "serif", "fontSize": 104,
         "lineSpacing": 1.3, "align": "center", "ink": "#2B2A26", "accent": "#A64B2A",
         "bg": "#FAF9F5", "triggerWords": "finished", "replacementWords": "on the record",
         "mistakeRate": 4, "charMs": 45, "hesitateBetween": 15, "seed": "boopesh-on-the-record",
         "yOffset": -40, "contextTitle": TITLE,
         "contextItems": [{"label": "Nov 23", "detail": "two videos built and checked"},
                          {"label": "Nov 24", "detail": "my folder reached main"},
                          {"label": "The repo", "detail": "what every fellow added"}]},
        [{"at": 0.05, "event": "'Work counts when it is finished.' types in the serif"},
         {"at": 0.3, "event": "'finished' turns accent, pauses, deletes; 'on the record' types in"},
         {"at": 0.6, "event": "the corrected line holds above three cards"}]),
    man("B20", "MONDAY 23 NOV",
        "On Monday the twenty-third, the cloud build machine had been wiped, so the toolkit was "
        "reinstalled first. Then both videos for the week before were built and checked: How an AI Sells "
        "a Big Order, and What a Finished Folder Looks Like. Each is a 4K film with its own Short.",
        "B20_Monday",
        "A Sun-Sat day strip for 22-28 Nov with Monday lit; a 'machine wiped, toolkit reinstalled' card; "
        "two film cards (16:9 + 9:16 Short) with their build-log line.",
        [{"at": "Monday the twenty-third", "event": "Mon 23 lights on the day strip"},
         {"at": "reinstalled", "event": "the wipe card lands"},
         {"at": "How an AI Sells", "event": "film card 1 lands"},
         {"at": "What a Finished", "event": "film card 2 lands"}]),
    man("B30", "TUESDAY 24 NOV",
        "On Tuesday the twenty-fourth, my fellows folder went into the main repository. Pull request four "
        "forty-six opened at five-forty in the morning, UTC, and was merged at six twenty-nine that "
        f"evening. It carried {w(N['mine_weekly'])} weekly folders, two a week from late October, plus my "
        "hours table.",
        "B30_Tuesday",
        "Tue 24 lit; a 24-hour UTC bar with 'opened 05:40' and 'merged 18:29' ticks; ten folder chips in "
        "a 5 x 2 grid (weeks x STEM/progress) turn teal; PR facts: 6 commits, 360 files.",
        [{"at": "Tuesday the twenty-fourth", "event": "Tue 24 lights"},
         {"at": "opened at", "event": "the opened tick lands on the UTC bar"},
         {"at": "was merged", "event": "the merged tick lands; the span fills teal"},
         {"at": "It carried", "event": "ten folder chips fill"}]),
    man("B40", "RENEWAL AND MY OWN ACCOUNT",
        "Between the twenty-fourth and the twenty-fifth, I wrote my renewal report, with an hours table: "
        "twenty hours for each week, my own figures. My video and code reviews for Raman Effect and AI plus "
        "one rest on my own account, with no file in the repository. And there was no meeting with my "
        "project manager that week, so nothing was presented.",
        "B40_Renewal",
        "Left: a solid card 'Renewal report, 24-25 Nov' with its file path and the hours line; right: a "
        "dashed card 'my own account, no file in the repository' with the reviews, then 'No meeting with my "
        "PM this week · nothing presented' (13 Dec correction).",
        [{"at": "I wrote my renewal", "event": "the renewal card fills"},
         {"at": "My video and code", "event": "the dashed card appears with the review line"},
         {"at": "no meeting with my", "event": "'No meeting with my PM this week · nothing presented' lands"}]),
    man("B50", "THE REPO THAT WEEK",
        f"Now the whole fellows repository that week, in New York time. {w(N['prs']).capitalize()} pull "
        f"requests merged into main, {w(N['squash'])} of them as squash merges. "
        f"{w(N['folders']).capitalize()} new dated work folders landed, from {w(N['fellows'])} fellows, and "
        f"{w(N['fric'])} of them carry a frictional log.",
        "B50_Repo",
        "Three big number cards: 28 merged PRs (2 squash), 77 new work folders (21 fellows), 68 with a "
        "frictional log; the method line underneath.",
        [{"at": "pull requests merged", "event": "card 1 fills"},
         {"at": "new dated work folders", "event": "card 2 fills"},
         {"at": "frictional log", "event": "card 3 fills"}]),
    man("B60", "LATE ARRIVALS",
        f"One more count: the date in each folder's name. {w(N['before']).capitalize()} of the "
        f"{w(N['folders'])} carry a date from before the week. So a lot of work reaches main after the "
        f"date it was named for. {w(N['mine_before']).capitalize()} of those {w(N['before'])} are mine.",
        "B60_Dates",
        "77 squares in date order: 52 accent (dated before the week), 25 teal (dated inside); 8 of the "
        "accent ones outlined as mine; footnote with the count without my folders and the week before.",
        [{"at": "the date in each", "event": "77 ghost squares"},
         {"at": "carry a date from before", "event": "52 squares turn accent"},
         {"at": "are mine", "event": "8 squares get the 'mine' outline"}]),
    man("B70", "TAKEAWAY",
        "So, the takeaway. A finished video on one machine is easy to lose. A dated folder, a pull "
        "request and a log put it on the record, where anyone can check it. The sooner, the better: this "
        "video itself is a backfill, made in December.",
        "B70_Takeaway",
        "Dark takeaway beat: a laptop-shaped card fading out vs three solid record cards (folder, PR, log); "
        "a line stating this video is a backfill made on 7 Dec.",
        [{"at": "easy to lose", "event": "the 'one machine' card fades"},
         {"at": "A dated folder", "event": "three record cards land"},
         {"at": "this video itself", "event": "the backfill line lands"}]),
    rem("B80", "YOUR TURN",
        "Your turn. Paste this into Claude, inside any git repository. It counts one week's merged pull "
        "requests in New York time, squash merges included, then lists the new dated folders whose date "
        "comes from before the week. Guess first: how many of your own folders arrived late?",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Your turn.", command=TURN_CMD, runningText="guess first, then run it…"),
        [{"at": 0.15, "event": "the suggested prompt types into the composer"},
         {"at": 0.6, "event": "the prompt holds while the voice explains the guess-first task"}]),
    man("B90", "OUTRO",
        f"{TITLE}. I'm Boopesh M., a Humanitarians AI fellow on the Brutalist team. Thanks for watching, "
        "and please subscribe.",
        "B90_Outro",
        "Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits, narration and data lines.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "please subscribe", "event": "SUBSCRIBE pill presses"}]),
]

SHORT = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about getting my work on the record, from November "
        "twenty-second to twenty-eighth. This is an AI voice reading my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK, runningText="reading the git history…",
             output=ASK_OUT[1:]),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "two result lines land"}]),
    man("B20", "TWO DAYS",
        "On the twenty-third, after the build machine was wiped, both videos for the week before were "
        f"built and checked. On the twenty-fourth, my pull request put {w(N['mine_weekly'])} weekly folders "
        "on main, opened and merged the same day.",
        "B20_TwoDays",
        "Portrait: Mon 23 card (two films built); Tue 24 card (PR #446, opened 05:40, merged 18:29 UTC, "
        "10 folders).",
        [{"at": "twenty-third", "event": "card 1 lands"},
         {"at": "twenty-fourth", "event": "card 2 lands; ten chips fill"}]),
    man("B30", "THE REPO",
        f"Across the fellows repository that week, {w(N['prs'])} pull requests merged, and "
        f"{w(N['folders'])} new work folders landed. {w(N['fric']).capitalize()} carry a frictional log, "
        f"and {w(N['before'])} carry a date from before the week.",
        "B30_Repo",
        "Portrait: three stacked number rows: 28 PRs, 77 folders, 68 logs; then 52 dated before the week.",
        [{"at": "pull requests merged", "event": "row 1"},
         {"at": "new work folders", "event": "row 2"},
         {"at": "frictional log", "event": "row 3"},
         {"at": "from before the week", "event": "the 52 row lands in accent"}]),
    man("B40", "TAKEAWAY",
        "Work that lives on one machine can vanish. Put it on the record: a dated folder, a pull request, "
        "a log. The sooner, the better.",
        "B40_Takeaway",
        "Dark portrait takeaway: three record cards; 'the sooner, the better'.",
        [{"at": "Put it on the record", "event": "three cards land"},
         {"at": "The sooner", "event": "closing line"}]),
    man("B90", "OUTRO",
        f"{TITLE}. Subscribe to Humanitarians AI.",
        "B90_Outro",
        "Portrait Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

KEEP_BEAT = ("actual_duration_s", "audio_file", "build", "render_duration_s")


def write(folder, beats, extra_meta):
    for b in beats:
        assert re.fullmatch(r"B[0-9]0", b["beat_id"]), b["beat_id"]
    path = folder / "beat_sheet.json"
    old = json.loads(path.read_text()) if path.exists() else {"metadata": {}, "beats": []}
    oldb = {b["beat_id"]: b for b in old.get("beats", [])}
    meta = dict(META, **extra_meta)
    for k in ("approvals", "build"):            # preserved, never created here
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
