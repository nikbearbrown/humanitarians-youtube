#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16).

Every number spoken or shown comes from code/results.json (written by
code/series_summary.py from the five earlier films' own results files). Spoken numbers
are spelled here from those results and asserted, so a changed result stops this script
instead of shipping a stale line.

Re-running is safe: metadata.approvals and metadata.build are carried over untouched,
and per beat (only while its narration is unchanged) actual_duration_s, audio_file,
render_duration_s, build and shot.remotion.rendered. This script NEVER writes a voice
approval: that record must come from Boopesh himself.

Usage: python3 make_sheet.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = json.loads((HERE / "code" / "results.json").read_text())
P, S, L, M = R["papers"], R["series"], R["lesson"], R["merge_check"]

ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen "
        "fourteen fifteen sixteen seventeen eighteen nineteen").split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
ORD = {22: "twenty-second", 24: "twenty-fourth"}
MONTH = {"10": "October", "11": "November"}


def w(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    if n < 1000:
        return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + w(n % 100))
    return w(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + w(n % 1000))


def say_date(iso):
    y, m, d = iso.split("-")
    return f"{MONTH[m]} {ORD[int(d)]}"


# ---- the story's claims, asserted against the run --------------------------------------
N = S["n_papers"]
assert N == 5 and S["main_sources_read_directly"] == 2 and S["all_seed_locked"] and S["all_scored_on_held_out_data"]
assert S["read_directly"] == ["credit", "execution"]
H = {k: P[k]["headline"] for k in P}
assert H["hedging"]["show"] == "42%" and w(round(H["hedging"]["value"])) == "forty-two"
assert P["hedging"]["caveat"]["spread_wider"] is True
assert H["fraud"]["show"] == "99.8%" and P["fraud"]["caught"] == 0
assert H["backtest"]["show"] == "−0.37" and P["backtest"]["n_rules"] == 10_000
assert H["credit"]["show"] == "2 of 3" and P["credit"]["auc_equal_to_3dp"]
assert H["execution"]["show"] == "18%" and w(round(H["execution"]["value"])) == "eighteen"
assert P["execution"]["caveat"]["average_cost_higher"] is True
assert M["pr"] == 446 and M["committer_date_new_york"] == "2026-11-24" and M["dated_work_folders_added"] == 10
FIRST, LAST = say_date(S["first_date"]), say_date(S["last_date"])
assert (FIRST, LAST) == ("October twenty-fourth", "November twenty-second")
MERGED = say_date(M["committer_date_new_york"])
PR_SAY = "four forty-six"
assert PR_SAY == f"{w(M['pr'] // 100)} {w(M['pr'] % 100)}"
NUMS = " · ".join(H[k]["show"] for k in ("hedging", "fraud", "backtest", "credit", "execution"))

TITLE = "Five Papers, One Lesson"
SLUG = "five-papers-one-lesson"
TOPIC = "Irreducibly Human"

COMMON_META = {
    "title": TITLE,
    "topic": TOPIC,
    "channel_title": "",
    "creator": "Boopesh M.",
    "fellow": "Boopesh M.",
    "brand": "claude-hai",
    "palette": "claude",
    "engine": "kokoro",
    "voice_kokoro": "am_onyx",
    "voice_policy": "persistent-fellow-selected",
    "folderLabel": "@HumanitariansAI",
    "audience": "Humanitarians AI",
    "register": "Plain",
    "date": "2026-12-13",
    "week": "Dec 6-12, 2026",
    "built": "started 2026-12-07 (code, script, narration), finished 2026-12-13 (renders), the day after the week ended",
    "kind_note": "weekly progress update: review of the AI-in-finance series so far",
    "pronounce": {"Kokoro": "kˈoʊkəɹoʊ", "Boopesh": "bˈuːpɛʃ", "Garlappi": "ɡɑːɹlˈɑːpi"},
    "data": "code/results.json (code/series_summary.py over the five AI-in-finance folders' own "
            "code/results.json; merge check by read-only git on humanitarians-youtube)",
    "source": [
        "Each paper's read status is copied from its own folder's FACTCHECK.md and asserted by "
        "code/series_summary.py; only Regulation B (eCFR mirror) and Almgren & Chriss were read directly.",
        "DeMiguel, Garlappi & Uppal (2009): named as this week's paper only; no result of theirs is shown "
        "(citation seen in search listings).",
    ],
    "visual_policy": "Every number is read from code/results.json at render time. One headline number per "
                     "paper. Read status shown beside each paper. No person icons; GitHub mark and HAI mark only. "
                     "B20 carries one on-screen note (no narration) that two backfill explainers made on "
                     "2026-12-07 are not in this review.",
}


def composer(pattern, greeting, command, running, output, segment=TITLE):
    return {"type": "REMOTION", "source": "own", "lane": "bookend", "motion": "fade",
            "remotion": {"pattern": pattern, "props": {
                "command": command, "topic": TOPIC, "segment": segment,
                "greeting": greeting, "runningText": running, "output": output,
                "folderLabel": "@HumanitariansAI", "modelLabel": "Claude"}}}


def writer(props):
    return {"type": "REMOTION", "source": "own", "lane": "bookend", "motion": "illustrate",
            "remotion": {"pattern": "BrutalistHesitantWriter", "props": props}}


def manim(scene):
    return {"type": "GRAPHIC", "source": "manim", "lane": "manim", "motion": "manim",
            "manim": {"scene_class": scene, "file": "scenes.py"}}


ASK = 'claude "read the results.json of my five AI-in-finance videos and pull one number from each"'
ASK_OUT = [
    f"{N} papers · {N} seed-locked replications, all on synthetic data",
    f"one number each: {NUMS}",
    f"main sources read directly: {S['main_sources_read_directly']} of {N}",
]

TURN_CMD = ("Here is one result from my model: [paste it]. Check it four ways. Was it scored on data the "
            "model never trained on? How many versions did I try first? What does each kind of mistake "
            "cost, and what happens on a bad day? Can I name the reasons behind one decision? Mark each "
            "pass or fail, then tell me the one fix to make first.")

LANDSCAPE = [
    ("B00", "INTRO",
     "Hi, I am Boopesh M., and this video is about five papers and one lesson: a look back at my "
     "AI-in-finance series so far. This is an AI voice reading my script, and I asked Claude to pull "
     "one number from each video's own results file.",
     composer("ClaudeComposerAsk", "Hi, Boopesh", ASK, "reading five results files…", ASK_OUT)),
    ("B10", "OVERVIEW",
     "Five papers, on five different problems in finance. You might expect five different lessons. "
     "Look closer, and it is one lesson.",
     writer({"text": "Five papers taught five lessons.", "face": "serif", "fontSize": 104,
             "lineSpacing": 1.3, "align": "center", "ink": "#2B2A26", "accent": "#A64B2A",
             "bg": "#FAF9F5", "triggerWords": "five lessons", "replacementWords": "one lesson",
             "mistakeRate": 4, "charMs": 45, "hesitateBetween": 15, "seed": "boopesh-five-papers",
             "yOffset": -40, "contextTitle": TITLE,
             "contextItems": [{"label": "Five papers", "detail": "five weeks of AI in finance"},
                              {"label": "Five replications", "detail": "seed-locked, synthetic data"},
                              {"label": "One lesson", "detail": "four checks, every time"}]})),
    ("B20", "THE SERIES",
     f"From {FIRST} to {LAST}, I made {w(N)} explainers on AI in finance. Each took one paper or rule, "
     "and tested its idea in a small Python experiment, with a fixed seed and synthetic data. "
     f"Only {w(S['main_sources_read_directly'])} of the {w(N)} main sources could be read directly "
     "from the build machine.",
     manim("B20_TheSeries")),
    ("B30", "WHAT THEY ARGUED",
     "Here is what each one argued. Deep hedging: let a neural network learn the hedge, fees included. "
     "The card-fraud data: in real card transactions, fraud is very rare. Bailey and colleagues: test "
     "enough strategies, and one looks great by luck. Regulation B: a denied applicant is owed specific "
     "reasons. And Almgren and Chriss: selling fast costs impact, selling slowly carries risk. "
     "Where a paper was not read directly, the row says so.",
     manim("B30_Argued")),
    ("B40", "ONE NUMBER EACH",
     f"Now one number from each replication. The learned hedge paid {H['hedging']['say']} less in fees "
     "than the textbook hedge, though its results spread wider. A model that always says legit was "
     f"{H['fraud']['say']} accurate, and caught no fraud. The best of {w(P['backtest']['n_rules'])} rules "
     f"on pure noise scored a Sharpe of {H['backtest']['say']} on years it never saw. Two equally good "
     f"credit models shared only {H['credit']['say']} reasons. And the learned seller cut its bad-day "
     f"cost by {H['execution']['say']}, at a slightly higher average cost.",
     manim("B40_Numbers")),
    ("B50", "THE SHARED LESSON",
     "Put together, they teach one lesson. In finance, data are noisy and scarce, so a model can "
     f"overfit, or mislead you. {w(len(L['habits'])).capitalize()} habits guard against that. Hold data "
     f"out: all {w(N)} were scored on data their models never trained on. Count your trials. Judge by "
     "cost and risk, not by accuracy alone. And be able to explain each decision.",
     manim("B50_Lesson")),
    ("B60", "MY PART, AND NEXT",
     "My own news is short: my fellows folder, with the source folders of all "
     f"{w(M['dated_work_folders_added'])} earlier videos, was merged into the main repository on "
     f"{MERGED}, in pull request {PR_SAY}. And this week's paper is DeMiguel, Garlappi and Uppal, "
     "from two thousand nine, on one-over-N portfolios. It is being built this week, so its results "
     "are not shown here.",
     manim("B60_Next")),
    ("B80", "YOUR TURN",
     "Your turn. Paste this into Claude, with one result from your own model. It checks that result "
     "four ways: held-out data, the number of tries, cost and risk, and the reasons behind one "
     "decision. It marks each one pass or fail, then names the one fix to make first.",
     composer("ClaudeComposerAsk", "Your turn.", TURN_CMD,
              "paste this into Claude with one of your own results…", [])),
    ("B90", "OUTRO", "I'm Boopesh M., a Humanitarians AI fellow on the Brutalist team. "
     "Thanks for watching, and please subscribe.", manim("B90_Outro")),
]

SHORT = [
    ("B00", "INTRO",
     "Hi, I am Boopesh M., and this video is about five papers and one lesson, from my AI-in-finance "
     "series. This is an AI voice reading my script.",
     composer("ClaudeComposerAsk916", "Hi, Boopesh", ASK, "reading five results files…", ASK_OUT[1:])),
    ("B10", "ONE NUMBER EACH",
     "One number from each paper. A learned hedge paid "
     f"{H['hedging']['say']} less in fees. A fraud model was {H['fraud']['say']} accurate, and caught "
     f"no fraud. The best backtest scored {H['backtest']['say']} on new data. Two equally good credit "
     f"models shared two of three reasons. And a learned seller cut its bad-day cost by "
     f"{H['execution']['say']}.",
     manim("B10_Numbers")),
    ("B20", "ONE LESSON",
     f"One lesson runs through all {w(N)}. Financial data are noisy and scarce. So hold data out, count "
     "your trials, judge by cost and risk, and be able to explain each decision.",
     manim("B20_Lesson")),
    ("B30", "SOURCES, AND NEXT",
     f"Only {w(S['main_sources_read_directly'])} of the {w(N)} main sources could be read directly: "
     "Regulation B, and Almgren and Chriss. Next up: DeMiguel, Garlappi and Uppal, on one-over-N "
     "portfolios.",
     manim("B30_Next")),
    ("B90", "OUTRO", "I'm Boopesh M., a Humanitarians AI fellow. Thanks for watching, and please subscribe.",
     manim("B90_Outro")),
]


def check_ids(beats):
    for bid, *_ in beats:
        assert re.fullmatch(r"B[0-9]0", bid), bid       # B00, B10 ... B90 only
        assert bid not in ("B04", "B05", "B06"), bid
    assert [b[0] for b in beats] == sorted(b[0] for b in beats)


SPEED = 0.94
KEEP_BEAT = ("actual_duration_s", "audio_file", "render_duration_s", "build")


def build(path, beats, extra_meta):
    check_ids(beats)
    old = json.loads(path.read_text()) if path.exists() else {"metadata": {}, "beats": []}
    old_beats = {b["beat_id"]: b for b in old.get("beats", [])}
    meta = dict(COMMON_META)
    meta.update(extra_meta)
    for k in ("approvals", "build", "total_render_duration_s"):   # preserved, never authored here
        if k in old.get("metadata", {}):
            meta[k] = old["metadata"][k]
    out = []
    for bid, act, text, shot in beats:
        b = {"beat_id": bid, "act": act, "narration_text": text, "engine": "kokoro", "speed": SPEED,
             "lane": shot["lane"], "shot": shot,
             "estimated_duration_s": round(len(text.split()) / 3.1 + 0.4, 1)}
        ob = old_beats.get(bid)
        if ob and ob.get("narration_text") == text and ob.get("speed") == SPEED:
            for k in KEEP_BEAT:
                if k in ob:
                    b[k] = ob[k]
            rem_old = (ob.get("shot") or {}).get("remotion") or {}
            rem_new = shot.get("remotion")
            if rem_new and rem_old.get("rendered") and rem_old.get("props", {}) == {
                    **rem_new["props"], **{"durationSeconds": rem_old.get("props", {}).get("durationSeconds")}}:
                rem_new["rendered"] = rem_old["rendered"]
        rem = shot.get("remotion")
        if rem is not None and b.get("actual_duration_s"):
            # composers size themselves from durationSeconds (default 30 s)
            rem["props"]["durationSeconds"] = round(float(b["actual_duration_s"]) + 0.5, 2)
        out.append(b)
    total = sum(float(b.get("actual_duration_s") or b["estimated_duration_s"]) for b in out)
    meta["total_estimated_duration_seconds"] = round(total, 2)
    if meta.get("kind") == "short":
        meta["short_validation"] = {"status": "ready" if total < 180 else "blocked",
                                    "errors": [] if total < 180 else [f"{total:.1f}s >= 180s"]}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"metadata": meta, "beats": out}, indent=2, ensure_ascii=False) + "\n")
    words = sum(len(b["narration_text"].split()) for b in out)
    print(f"{path.relative_to(HERE)}: {len(out)} beats, ~{total:.1f}s ({words} words)"
          f"{'' if 'voice' in meta.get('approvals', {}) else '  [no voice approval recorded]'}")
    return total


t1 = build(HERE / "beat_sheet.json", LANDSCAPE,
           {"slug": SLUG + "-master", "aspect_ratio": "16:9", "resolution": "3840x2160"})
t2 = build(HERE / "short" / "beat_sheet.json", SHORT,
           {"slug": SLUG + "-short-master", "aspect_ratio": "9:16", "resolution": "2160x3840",
            "kind": "short", "fit": "pad", "derived_from": SLUG + "-master",
            "reformat": "native portrait beat sheet and scenes (not a crop of the landscape master)"})
assert t1 < 180 and t2 < 180
