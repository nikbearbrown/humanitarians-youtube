#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16) for
"Can AI Forecast Volatility?" (Boopesh M.). Week covered 13-19 Dec 2026; built 18-19 Dec 2026.

Every number in the narration is derived from code/results.json and asserted here, so a
re-run of the simulation that changed a number stops this script instead of shipping a
stale line. Re-running preserves what the pipeline wrote back: metadata.approvals and
metadata.build, and per beat (when its narration is unchanged) actual_duration_s /
audio_file / build / render_duration_s / shot.remotion.rendered. Remotion beats get
props.durationSeconds from the measured audio. This script never writes an approval:
the voice approval must come from Boopesh.
"""
import json
import re
from pathlib import Path

REEL = Path(__file__).resolve().parent
R = json.loads((REEL / "code" / "results.json").read_text())
P = R["params"]
M = R["main"]
SC, DR = M["scores"], M["direction"]
M10, M2, M40 = (R[f"markets_train{k}"]["summary"] for k in (10, 2, 40))

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen " \
       "fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    if n < 1000:
        return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " and " + words(n % 100))
    return words(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + words(n % 1000))


def point(x, nd):
    """49.56, 1 -> 'forty-nine point six'; 0.15, 2 -> 'point one five'."""
    s = f"{abs(x):.{nd}f}"
    whole, frac = s.split(".")
    head = "" if whole == "0" else words(int(whole)) + " "
    return ("minus " if x < 0 else "") + head + "point " + " ".join(ONES[int(c)] for c in frac)


def pc(x):
    """0.894 -> 89 (whole percent, half up)."""
    return int(x * 100 + 0.5)


# ---- the story's claims, asserted against the run --------------------------------------
assert R["synthetic"] is True
assert (P["omega"], P["alpha"], P["beta"]) == (0.02, 0.08, 0.90) and round(P["longrun_vol"], 6) == 1.0
assert P["train_years"] == 10 and P["test_years"] == 10                          # "twenty years", "ten ... ten"
assert P["rolling_days"] == 20 and P["ridge_lags"] == 20 and P["markets"] == 200
CUT = {k: pc(SC[k]["rmse_sigma_cut_vs_longrun"]) for k in ("rolling", "garch", "ridge")}
assert CUT == {"rolling": 54, "garch": 89, "ridge": 35}, CUT
assert SC["ridge"]["rmse_sigma_vs_true"] > SC["rolling"]["rmse_sigma_vs_true"]      # main market: worse than rolling
assert SC["garch"]["rmse_sigma_vs_true"] < SC["rolling"]["rmse_sigma_vs_true"]
by = M["by_regime"]["stormiest_10pct"]
assert by["ridge_mae"] > 5 * by["garch_mae"]                                         # "reacts too slowly in storms"
DIRP = round(DR["learned_logistic"] * 100, 1)
assert DIRP == 49.6 and DR["coin_flip_95_band"][0] < DR["learned_logistic"] < DR["coin_flip_95_band"][1]
assert abs(DR["same_as_today"] - 0.5) < 0.02
AC_R1, AC_S1 = M["acf_returns"][0], M["acf_size"][0]
assert abs(AC_R1) < 0.03 and round(AC_S1, 2) == 0.15                               # "about zero" / "point one five"
assert min(M["acf_size"]) > 0.08 and max(abs(v) for v in M["acf_returns"]) < 0.035  # "day after day"
assert M10["ridge_beats_garch"] == 0 and M10["ridge_beats_rolling"] == 127
assert M10["beats_longrun"] == {"rolling": 200, "garch": 200, "ridge": 200}
assert 0.49 < M10["dir_learned_mean"] < 0.51
REAL = {k: SC[k]["mse_var_cut_vs_longrun"] for k in ("rolling", "garch", "ridge")}
assert max(REAL.values()) < 0.07 and min(REAL.values()) > 0.04                       # "under seven percent"
assert pc(M40["mean_cut"]["ridge"]) == 74 and pc(M40["mean_cut"]["garch"]) == 96 and M40["ridge_beats_garch"] == 0

TITLE = "Can AI Forecast Volatility?"
SLUG = "can-ai-forecast-volatility"
TOPIC = "Irreducibly Human"
WEEK = "13–19 Dec 2026"
BUILT = "18–19 Dec 2026"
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
    "pronounce": {"Kokoro": "kˈoʊkəɹoʊ"},
    "date": "2026-12-19",
    "week_covered": WEEK,
    "built": BUILT,
    "source": [
        "code/volatility.py -> code/results.json + code/run.log (numpy simulation, seed "
        f"{R['seed']}; SYNTHETIC GARCH(1,1) market, 20 years, plus 200 more markets; run twice, identical)",
        "Engle RF. Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United "
        "Kingdom Inflation. Econometrica 50(4), 1982 (NOT READ: JSTOR, the Econometric Society and RePEc are "
        "blocked from this machine; cited as the origin of the ARCH idea only, nothing quoted).",
        "Bollerslev T. Generalized Autoregressive Conditional Heteroskedasticity. Journal of Econometrics "
        "31(3), 1986 (NOT READ: publisher, RePEc and the EERI working-paper host are blocked; cited as the "
        "origin of the GARCH idea only, nothing quoted).",
    ],
    "visual_policy": "Every chart and number is drawn from code/results.json at render time. "
                     "'Synthetic market' is said in the narration and shown on every data beat. "
                     "No logos except the HAI mark on the outro; no person icons.",
    "library_check": "ClaudeComposerAsk, ClaudeComposerAsk916, BrutalistHesitantWriter (the same patterns "
                     "the 13 Dec reel rendered with this toolkit commit). Body beats are custom Manim drawn "
                     "from results.json.",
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


ASK = "Can a model forecast how much prices will move tomorrow, even if it can't call the direction?"
ASK_OUT = [f"direction: {DIRP}% of days right, a coin flip",
           f"GARCH: {CUT['garch']}% less error than the long-run average",
           f"learned ridge model: {CUT['ridge']}% less, never beats GARCH"]

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about whether AI can forecast volatility: how much "
        "prices will move tomorrow. This is an AI voice reading my script.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="forecasting tomorrow's volatility on a synthetic market…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land: direction, GARCH, learned model"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    rem("B10", "OVERVIEW",
        "Here's the idea. Nobody can reliably say which way prices move tomorrow. But how much they "
        "move is a different story. Big moves bunch together: calm follows calm, and storms follow storms.",
        "BrutalistHesitantWriter",
        {"text": "Forecast which way prices move.", "face": "serif", "fontSize": 104,
         "lineSpacing": 1.3, "align": "center", "ink": "#2B2A26", "accent": "#A64B2A",
         "bg": "#FAF9F5", "triggerWords": "which way", "replacementWords": "how much",
         "mistakeRate": 4, "charMs": 45, "hesitateBetween": 15, "seed": "boopesh-volatility",
         "yOffset": -40, "contextTitle": TITLE,
         "contextItems": [{"label": "Direction", "detail": "about a coin flip"},
                          {"label": "Size", "detail": "big moves bunch together"},
                          {"label": "The test", "detail": "three forecasts of tomorrow"}]},
        [{"at": 0.05, "event": "'Forecast which way prices move.' types in the serif"},
         {"at": 0.3, "event": "'which way' turns accent, pauses, deletes; 'how much' types in"},
         {"at": 0.6, "event": "the corrected line holds above three cards: direction, size, the test"}]),
    man("B20", "THE DATA",
        "To test it honestly, I built the market myself, with a GARCH model: twenty years of synthetic "
        "daily returns, moving about one percent a day in the long run. Because I built it, I know the "
        "true volatility of every single day. Ten years train the models; the other ten test them.",
        "B20_Data",
        "250 test days of synthetic returns as thin teal spikes with the TRUE volatility drawn above in "
        "accent (±1 sigma envelope); a 20-year timeline bar split train 10 | test 10. Tag: SYNTHETIC MARKET.",
        [{"at": "twenty years", "event": "the return spikes draw left to right"},
         {"at": "I know the", "event": "the true-volatility envelope draws in accent"},
         {"at": "Ten years train", "event": "the timeline bar: train 10 years | test 10 years"}]),
    man("B30", "DIRECTION VS SIZE",
        f"First, direction. Today's return says almost nothing about tomorrow's: their correlation is "
        f"about zero. A learned model calling up or down got {point(DIRP, 1)} percent of test days right. "
        f"That's a coin flip. But the size of today's move does carry over: a correlation of about "
        f"{point(AC_S1, 2)}, day after day.",
        "B30_DirectionSize",
        "Left: one bar 49.6% against a 50% line and the coin-flip band (48–52%). Right: correlation with "
        "the next days, lags 1–20: returns (ghost bars at ~0) vs size (teal bars ~0.13–0.16).",
        [{"at": "almost nothing", "event": "return-correlation bars (flat at zero)"},
         {"at": "A learned model", "event": "the 49.6% bar against the coin-flip band"},
         {"at": "the size of", "event": "size-correlation bars rise in teal"}]),
    man("B40", "THREE FORECASTS",
        "So I compared three forecasts of tomorrow's volatility. One: the average of the last twenty "
        "days. Two: GARCH, fitted by maximum likelihood. Tomorrow's variance is a floor, plus a share of "
        "today's squared move, plus a share of today's variance. Three: a small learned model, a ridge "
        "regression that picks its own weights for the last twenty squared moves.",
        "B40_Forecasts",
        "Three cards across the top (20-day average, GARCH, learned ridge); the GARCH formula in its card; "
        "below, the weight each one gives to the squared move k days back: flat 1/20, smooth GARCH decay "
        "out past 60 days, the ridge's learned 20 weights.",
        [{"at": "One: the average", "event": "card 1 + flat weights"},
         {"at": "Two: GARCH", "event": "card 2 + the formula"},
         {"at": "plus a share of today's variance", "event": "GARCH's decaying weights"},
         {"at": "Three: a small", "event": "card 3 + the ridge's learned weights"}]),
    man("B50", "THE SCORE",
        f"Scored against the true volatility, and compared with just using the long-run average: the "
        f"twenty-day average cuts the error by {words(CUT['rolling'])} percent. GARCH cuts it by "
        f"{words(CUT['garch'])}. The learned model, only {words(CUT['ridge'])}. In storms, it reacts too "
        f"slowly.",
        "B50_Score",
        "Left: one stormy stretch of the test years: true volatility (ink), GARCH (teal, on top of it), "
        "20-day average (ghost), learned ridge (accent, too low in the storm). Right: three bars, error "
        "cut vs the long-run average: 54%, 89%, 35%.",
        [{"at": "Scored against", "event": "the true-volatility line draws"},
         {"at": "twenty-day average cuts", "event": "rolling line + bar 54%"},
         {"at": "GARCH cuts", "event": "GARCH line + bar 89%"},
         {"at": "The learned model", "event": "ridge line + bar 35%"},
         {"at": "In storms", "event": "the storm peak is marked"}]),
    man("B60", "200 MARKETS",
        f"Was that one unlucky market? I ran two hundred more. The learned model beat the twenty-day "
        f"average in {words(M10['ridge_beats_rolling'])} of them. But it never beat GARCH: zero out of two "
        f"hundred. Of course, these markets were built by GARCH, so GARCH has home advantage.",
        "B60_Markets",
        "Two grids of 200 small squares: 'learned beats 20-day average' 127 filled; 'learned beats GARCH' "
        "0 filled; a 'home advantage' caveat chip.",
        [{"at": "two hundred more", "event": "two ghost grids of 200"},
         {"at": "beat the twenty-day", "event": "grid 1 fills 127"},
         {"at": "never beat GARCH", "event": "grid 2 stays empty; '0 of 200'"},
         {"at": "home advantage", "event": "caveat chip"}]),
    man("B70", "TAKEAWAY",
        "So, can AI forecast volatility? Partly. The size of a move is forecastable; its direction "
        "isn't. The honest limits: this is a synthetic market, and in real data you never see the true "
        "volatility. Scored against actual squared returns, every gain shrinks to under seven percent. "
        "The ideas come from Robert Engle's ARCH paper, from nineteen eighty-two, and Tim Bollerslev's "
        "GARCH, from nineteen eighty-six.",
        "B70_Takeaway",
        "Dark takeaway: 'Size, yes. Direction, no.'; limitation card: real data has no true volatility; "
        "scored on squared returns the cuts are 5% / 7% / 4%; read-more line with Engle (1982), "
        "Bollerslev (1986).",
        [{"at": "Partly", "event": "headline lands"},
         {"at": "The honest limits", "event": "limitation card lights"},
         {"at": "Scored against actual", "event": "the small cuts: 5%, 7%, 4%"},
         {"at": "The ideas come", "event": "read-more line lands"}]),
    rem("B80", "YOUR TURN",
        "Your turn. Paste this into Claude: numpy code for a synthetic GARCH market, with a twenty-day "
        "average, a fitted GARCH, and a ridge model. Before you run it, guess: with forty years of "
        "training data instead of ten, does the learned model catch GARCH?",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Your turn.",
             command="Write numpy code: simulate a GARCH(1,1) market, then forecast tomorrow's volatility "
                     "with a 20-day average, a GARCH fitted by maximum likelihood, and ridge regression on "
                     "the last 20 squared returns. Score each against the true volatility. Guess first: "
                     "with 40 years of training data instead of 10, does ridge catch GARCH?",
             runningText="guess first, then run it…"),
        [{"at": 0.15, "event": "the suggested prompt types into the composer"},
         {"at": 0.6, "event": "the prompt holds while the voice explains the guess-first task"}]),
    man("B90", "OUTRO",
        f"{TITLE} Built with Claude, for Humanitarians AI. Subscribe for the next video.",
        "B90_Outro",
        "Manim outro: film title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credit lines, narration "
        "and data-source lines.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

SHORT = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about whether AI can forecast volatility. This is an AI "
        "voice reading my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="forecasting tomorrow's volatility…", output=ASK_OUT[:2], segment="Forecasting Volatility"),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "two result lines land"}]),
    man("B20", "DIRECTION",
        f"In a synthetic market I built, a learned model called tomorrow's direction right on "
        f"{point(DIRP, 1)} percent of days. A coin flip. But big moves bunch together, so the size of "
        f"tomorrow's move can be forecast.",
        "B20_Direction",
        "Portrait: the 49.6% bar against the 50% coin-flip line; below, synthetic return spikes with the "
        "true volatility envelope: storms bunch together.",
        [{"at": "called tomorrow's", "event": "the 49.6% bar lands"},
         {"at": "big moves bunch", "event": "spikes + volatility envelope draw"}]),
    man("B30", "THE SCORE",
        f"Against the true volatility, a twenty-day average cut the error by {words(CUT['rolling'])} "
        f"percent, GARCH by {words(CUT['garch'])}, and a learned ridge model by just "
        f"{words(CUT['ridge'])}.",
        "B30_Score",
        "Portrait: three bars, error cut vs the long-run average: 54%, 89% (GARCH, teal), 35% (ridge, accent).",
        [{"at": "twenty-day average", "event": "bar 54%"},
         {"at": "GARCH by", "event": "bar 89%"},
         {"at": "learned ridge", "event": "bar 35%"}]),
    man("B40", "200 MARKETS",
        "Across two hundred more markets, the learned model never beat GARCH. Zero out of two hundred.",
        "B40_Markets",
        "Portrait: a grid of 200 hollow squares, '0 of 200'.",
        [{"at": "two hundred more", "event": "the grid of 200 lands"},
         {"at": "Zero out of", "event": "'0 of 200' lands"}]),
    man("B50", "TAKEAWAY",
        "So size is forecastable, and direction isn't. And remember, this is a synthetic market, built "
        "by GARCH, so GARCH had home advantage.",
        "B50_Takeaway",
        "Dark portrait takeaway: 'Size, yes. Direction, no.'; 'synthetic market, built by GARCH' caveat card.",
        [{"at": "size is", "event": "headline lands"},
         {"at": "synthetic market", "event": "caveat card lights"}]),
    man("B90", "OUTRO",
        f"{TITLE} Subscribe to Humanitarians AI.",
        "B90_Outro",
        "Portrait Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

KEEP_BEAT = ("actual_duration_s", "audio_file", "build", "render_duration_s")


def check_ids(beats):
    for b in beats:
        assert re.fullmatch(r"B[0-9]0", b["beat_id"]), b["beat_id"]


def write(folder, beats, extra_meta):
    check_ids(beats)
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
