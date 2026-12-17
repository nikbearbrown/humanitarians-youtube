#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16).

Every number in the narration is derived from code/results.json and asserted here, so
a re-run of the simulation that changed a number stops this script instead of
shipping a stale line. Re-running preserves what the pipeline wrote back:
metadata.approvals, metadata.build, and per beat (when its narration is unchanged)
actual_duration_s / audio_file / build / render_duration_s / shot.remotion.rendered.
Remotion beats get props.durationSeconds from the measured audio.
"""
import json
from pathlib import Path

REEL = Path(__file__).resolve().parent
R = json.loads((REEL / "code" / "results.json").read_text())
P = R["params"]
MAIN = R["scenarios"]["main"]
SMALL = R["scenarios"]["smaller_edge"]
W = {w["months"]: w for w in MAIN["windows"]}
EX = MAIN["example_60"]
ERR = MAIN["mu_error_60"]

# ---- every spoken number, asserted against results.json ----------------------------
assert R["synthetic"] is True
assert P["N"] == 10 and P["histories"] == 1000 and P["vol_annual"] == 0.20 and P["rho"] == 0.5
assert MAIN["mu_annual"] == [k / 100 for k in range(1, 11)]          # "one to ten percent a year"
assert P["windows_months"][0] == 60                                  # "five years of history"
assert MAIN["edge_ratio"] == 2.0                                     # "twice as good"
assert round(MAIN["sharpe_opt"], 2) == 0.74                          # "zero point seven four"
assert round(MAIN["sharpe_ew"], 2) == 0.37                           # "zero point three seven"
assert round(W[60]["mean"], 2) == 0.32                               # "zero point three two"
assert W[60]["mean"] < MAIN["sharpe_ew"]                             # below the equal split
assert W[60]["beat_ew"] < 0.5                                        # "less than half the time"
assert MAIN["crossover"]["nine_in_ten_months"] == 240                # "twenty years"
assert SMALL["crossover"]["nine_in_ten_months"] == 1320              # on screen: "110 years"
SW = {w["months"]: w for w in SMALL["windows"]}
assert SW[1200]["beat_ew"] < 0.9 <= SW[1320]["beat_ew"]              # "more than a hundred years"
assert [round(b - a, 4) for a, b in zip(SMALL["mu_annual"], SMALL["mu_annual"][1:])] == [0.005] * 9  # "halve"
assert round(ERR["mean_abs_error_annual"] * 100) == 7                # "about seven points a year"
assert ERR["gap_between_neighbours_annual"] == 0.01                  # "neighbouring assets differ by one"
est = EX["est_mu_annual"]
assert sorted(range(10), key=lambda j: -est[j]).index(0) <= 2        # "worst asset looks like one of the best"
assert EX["weights"][0] > 0 > MAIN["true_weights"][0]                # "buys the worst asset"
assert any(t > 0 > e for t, e in zip(MAIN["true_weights"], EX["weights"]))   # "shorts ones it should own"
# the paper (read: RFS 22(5) 2009, abstract): 14 models, 7 datasets, ~3000 months for 25 assets
assert R["prop1_check"]["E"]["computed"]["25"] >= 3000               # recomputed: 3239 ("more than 3000")
assert 3000 // 12 == 250                                             # "two hundred and fifty years"

TITLE = "The 1/N Surprise"
SPOKEN_TITLE = "The one-over-N surprise"
SLUG = "the-1-n-surprise"
TOPIC = "Irreducibly Human"
COMPOSER = {"topic": TOPIC, "segment": TITLE, "folderLabel": "@HumanitariansAI",
            "modelLabel": "Claude"}

META = {
    "title": TITLE,
    "slug": SLUG,
    "skill": "ai-explainer",
    "kind_note": "weekly STEM explainer (AI in finance)",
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
    "pronounce": {"Kokoro": "kˈoʊkəɹoʊ", "Garlappi": "ɡɑːɹlˈæpi"},
    "date": "2026-12-13",
    "week_covered": "6–12 Dec 2026",
    "built": "started 7 Dec 2026 (code, script, narration), finished 13 Dec 2026 (renders), the day after the week ended",
    "source": [
        "code/one_over_n.py -> code/results.json + code/run.log (numpy only, seed "
        f"{R['seed']}; SYNTHETIC market of 10 assets, 1,000 simulated histories per window; run twice, identical)",
        "DeMiguel V, Garlappi L, Uppal R. Optimal Versus Naive Diversification: How Inefficient Is the 1/N "
        "Portfolio Strategy? Review of Financial Studies 22(5):1915-1953, 2009, doi:10.1093/rfs/hhm075 "
        "(published PDF read: abstract, introduction, sections 1.1-1.2, 2, 3.1, 4 with Proposition 1, 5; "
        "copy found in a public GitHub replication repository; Proposition 1 recomputed in code).",
    ],
    "visual_policy": "Every chart and number is drawn from code/results.json at render time. "
                     "'Synthetic market' is said in the narration and shown on every data beat. "
                     "No logos except the HAI mark on the outro; no person icons.",
    "library_check": "./art scenes --check: ClaudeComposerAsk, ClaudeComposerAsk916, "
                     "BrutalistHesitantWriter all RENDERABLE. Body beats are custom Manim (true-vs-estimated "
                     "means, weights, Sharpe bars, histogram, window curve) drawn from results.json.",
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


ASK = "Why does a portfolio optimiser that learns from data often lose to splitting money equally?"
ASK_OUT = ["equal split: 10% in every asset",
           "optimiser: weights estimated from 5 years",
           "the catch: those estimates are mostly noise"]

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about the one-over-N surprise: why a portfolio optimiser "
        "that learns from data often loses to splitting money equally. This is an AI voice reading my script.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="simulating a synthetic market…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land: equal split, optimiser, the catch"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    rem("B10", "OVERVIEW",
        "Here's the idea. An optimiser learns smart weights from past data. But the data is noisy, so "
        "smart weights often lose to equal ones. The culprit is estimation error.",
        "BrutalistHesitantWriter",
        {"text": "Smart weights beat equal weights.", "face": "serif", "fontSize": 104,
         "lineSpacing": 1.3, "align": "center", "ink": "#2B2A26", "accent": "#A64B2A",
         "bg": "#FAF9F5", "triggerWords": "beat", "replacementWords": "often lose to",
         "mistakeRate": 4, "charMs": 45, "hesitateBetween": 15, "seed": "boopesh-one-over-n",
         "yOffset": -40, "contextTitle": TITLE,
         "contextItems": [{"label": "Equal split", "detail": "10% in every asset"},
                          {"label": "Optimiser", "detail": "weights learned from data"},
                          {"label": "The catch", "detail": "five years is mostly noise"}]},
        [{"at": 0.05, "event": "'Smart weights beat equal weights.' types in the serif"},
         {"at": 0.3, "event": "'beat' turns accent, pauses, deletes; 'often lose to' types in"},
         {"at": 0.6, "event": "the corrected line holds above three cards: equal split, optimiser, the catch"}]),
    man("B20", "THE SETUP",
        "To see why, I built a synthetic market: ten assets with true average returns from one to ten "
        "percent a year, all equally risky. One investor splits the money equally. One knows the true "
        "numbers and holds the best mix. The optimiser sees only five years of history and must estimate them.",
        "B20_Setup",
        "Ten teal bars = the true average return of each asset (1%..10% a year); caption: risk 20% a year "
        "each, correlation 0.5. Three cards with mini weight strips: equal split (flat 10%), knows the truth "
        "(the -80%..+100% ramp), the optimiser (5 years of data, weights unknown yet). Tag: SYNTHETIC MARKET.",
        [{"at": "ten assets", "event": "the ten true-return bars grow from a ghost axis"},
         {"at": "One investor splits", "event": "card 1: ten equal mini bars"},
         {"at": "One knows", "event": "card 2: the true best-mix ramp"},
         {"at": "The optimiser", "event": "card 3 lights in accent: 5 years of data"}]),
    man("B30", "NOISY ESTIMATES",
        "Here's one typical history. Bars are the truth, dots are the estimates. Each estimate is off by "
        "about seven points a year, while neighbouring assets differ by one. The worst asset looks like one "
        "of the best. The optimiser trusts these numbers, so it buys the worst asset and shorts ones it should own.",
        "B30_Estimates",
        "Left chart: true average returns (teal bars) and the 60-month estimates (accent dots) of the "
        "median history; error chip '±7 pts a year vs 1 pt between neighbours'. Right chart: that "
        "history's optimiser weights (teal) against ghost outlines of the true best mix; asset 1 called out.",
        [{"at": "Bars are the truth", "event": "true bars hold; the estimated dots drop in"},
         {"at": "off by", "event": "error chip lands"},
         {"at": "The worst asset", "event": "asset 1 is ringed: true 1%, estimated ~20%"},
         {"at": "buys the worst asset", "event": "weights chart grows; asset 1 +52% vs truth -80%"}]),
    man("B40", "THE SCORE",
        "Now score them on new months, with the Sharpe ratio: average return divided by risk. Knowing the "
        "truth earns zero point seven four. Equal split, zero point three seven. The optimiser, across a "
        "thousand histories, averages zero point three two, and beats the equal split less than half the time.",
        "B40_Score",
        "The one formula (Sharpe ratio = average return / risk). Three bars on one Sharpe axis: knows the "
        "truth 0.74, equal split 0.37, optimiser 0.32 (accent, average of 1,000). Under it, a histogram of "
        "the 1,000 optimiser scores with the equal-split line through it: '45% beat the equal split'.",
        [{"at": "Sharpe ratio", "event": "formula card lands"},
         {"at": "Knowing the", "event": "truth bar 0.74"},
         {"at": "Equal split", "event": "equal-split bar 0.37 and its dashed line"},
         {"at": "The optimiser", "event": "optimiser bar 0.32 (accent); histogram fills"},
         {"at": "less than half", "event": "45% label"}]),
    man("B50", "MORE DATA",
        "More data helps, slowly. The optimiser needs twenty years of history to beat the equal split nine "
        "times out of ten. And I made its job easy: the best mix is twice as good as the equal split. Halve "
        "the differences between assets, and it needs more than a hundred years.",
        "B50_MoreData",
        "Share of 1,000 histories where the optimiser beats the equal split, against years of data (log axis, "
        "5 to 500). 90% dashed line. Teal curve (best mix 2x) crosses at 20 years; muted curve (differences "
        "halved) at 110 years (87% at 100 years).",
        [{"at": "More data helps", "event": "the main curve draws left to right"},
         {"at": "twenty years", "event": "marker + label at 20 years on the 90% line"},
         {"at": "twice as good", "event": "chip: best mix 0.74 vs equal 0.37"},
         {"at": "Halve the differences", "event": "second curve draws; marker at 110 years"}]),
    man("B60", "REAL DATA",
        "Real data agree. In 2009, DeMiguel, Garlappi and Uppal tested fourteen optimising models on seven "
        "real datasets. None was consistently better than one over N. Calibrated to US stocks, their formula "
        "needs about three thousand months of data for twenty-five assets: two hundred and fifty years.",
        "B60_Paper",
        "A 14 x 7 grid of small cells (models x datasets) with 'none consistently better than 1/N'. Then two "
        "bars to scale: 120 months (what such models typically use) vs about 3,000 months needed for 25 assets.",
        [{"at": "fourteen optimising models", "event": "the 14 x 7 grid fills"},
         {"at": "None was", "event": "verdict line lands"},
         {"at": "three thousand months", "event": "the long bar runs out to 3,000 months"},
         {"at": "two hundred and fifty years", "event": "label: 250 years (accent)"}]),
    man("B70", "TAKEAWAY",
        "So equal weights aren't clever. Estimation error eats the optimiser's edge. And this was a synthetic "
        "market with stable, normal returns, which is kinder to the optimiser than real markets. The lesson: a "
        "model that learns from data must beat the simple rule out of sample before you trust it.",
        "B70_Takeaway",
        "Dark beat: an 'edge' bar from the equal split (0.37) to the true best mix (0.74) gets eaten down to "
        "the optimiser's 0.32; caveat card 'This was a synthetic market'; the rule line.",
        [{"at": "Estimation error eats", "event": "the edge bar is eaten back to 0.32"},
         {"at": "synthetic", "event": "caveat card lights"},
         {"at": "The lesson", "event": "rule line lands"}]),
    rem("B80", "YOUR TURN",
        "Your turn. Paste this into Claude: numpy code for a synthetic market of ten assets, comparing equal "
        "weights with a mean-variance optimiser estimated from sixty months. Before you run it, guess: with "
        "fifty assets, does the optimiser need more data or less?",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Your turn.",
             command="Write numpy code for a synthetic market of 10 assets. Compare equal weights with a "
                     "mean-variance optimiser estimated from 60 months, scored on the true parameters. "
                     "Guess first: with 50 assets, does the optimiser need more data or less?",
             runningText="guess first, then run it…"),
        [{"at": 0.15, "event": "the suggested prompt types into the composer"},
         {"at": 0.6, "event": "the prompt holds while the voice explains the guess-first task"}]),
    man("B90", "OUTRO",
        f"{SPOKEN_TITLE}. Built with Claude, for Humanitarians AI. Subscribe for next week's video.",
        "B90_Outro",
        "Manim outro: film title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credit lines, narration "
        "and data-source lines.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

SHORT = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about the one-over-N surprise. This is an AI voice reading "
        "my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="simulating a synthetic market…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "three result lines land"}]),
    man("B20", "NOISY ESTIMATES",
        "In my synthetic market, ten assets have true average returns from one to ten percent a year. An "
        "optimiser sees five years of data, and its estimates are off by about seven points a year.",
        "B20_Noise",
        "Portrait: ten teal bars (true 1%..10%) and the median history's 60-month estimates as accent dots; "
        "error chip '±7 pts a year'.",
        [{"at": "ten assets", "event": "true bars grow"},
         {"at": "five years", "event": "estimate dots drop in"},
         {"at": "off by", "event": "error chip lands"}]),
    man("B30", "THE SCORE",
        "So it chases noise. Scored on new months, knowing the truth earns a Sharpe ratio of zero point seven "
        "four, equal weights zero point three seven, and the optimiser just zero point three two.",
        "B30_Score",
        "Portrait: the formula card; three Sharpe bars: truth 0.74, equal 0.37, optimiser 0.32 (accent).",
        [{"at": "Sharpe ratio", "event": "formula + truth bar"},
         {"at": "equal weights", "event": "equal bar"},
         {"at": "the optimiser", "event": "optimiser bar (accent)"}]),
    man("B40", "MORE DATA",
        "It needs twenty years of data to beat equal weights nine times out of ten. DeMiguel, Garlappi and "
        "Uppal found the same pattern in real data, in 2009.",
        "B40_MoreData",
        "Portrait: share of histories beating the equal split vs years of data; 90% line; marker at 20 years; "
        "paper credit line.",
        [{"at": "twenty years", "event": "curve draws, marker at 20 years"},
         {"at": "DeMiguel", "event": "paper line lands"}]),
    man("B50", "TAKEAWAY",
        "Estimation error eats the optimiser's edge. And remember, this is a synthetic market, not a real one.",
        "B50_Takeaway",
        "Dark portrait takeaway: the edge bar eaten from 0.74 to 0.32; 'Synthetic market only' card.",
        [{"at": "Estimation error", "event": "edge bar is eaten"},
         {"at": "synthetic market", "event": "caveat card lights"}]),
    man("B90", "OUTRO",
        f"{SPOKEN_TITLE}. Subscribe to Humanitarians AI.",
        "B90_Outro",
        "Portrait Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

KEEP_BEAT = ("actual_duration_s", "audio_file", "build", "render_duration_s")


def write(folder, beats, extra_meta):
    path = folder / "beat_sheet.json"
    old = json.loads(path.read_text()) if path.exists() else {"metadata": {}, "beats": []}
    oldb = {b["beat_id"]: b for b in old.get("beats", [])}
    meta = dict(META, **extra_meta)
    for k in ("approvals", "build"):
        if k in old.get("metadata", {}):
            meta[k] = old["metadata"][k]
    for b in beats:
        o = oldb.get(b["beat_id"])
        words_n = len(b["narration_text"].split())
        b["estimated_duration_s"] = round(words_n / 2.6 + 0.8, 1)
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
    words_total = sum(len(b["narration_text"].split()) for b in beats)
    print(f"{path}: {len(beats)} beats, {words_total} words, ~{total:.1f}s")
    return total


if __name__ == "__main__":
    t1 = write(REEL, LANDSCAPE, {"aspect_ratio": "16:9", "resolution": "3840x2160"})
    t2 = write(REEL / "short", SHORT, {
        "aspect_ratio": "9:16", "resolution": "2160x3840", "slug": SLUG + "-short",
        "kind": "short", "derived_from": SLUG,
        "reformat": "native portrait: its own beat sheet and scenes, never a crop",
        "short_validation": {"status": "ready", "errors": []}})
    assert t1 < 180 and t2 < 180
