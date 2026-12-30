#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16) for
"Can AI Find a Market's Hidden Drivers?" (Boopesh M.).
BACKFILL: week covered 20-26 Dec 2026 (week 11); built 28 Dec 2026, New York time.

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
H = M["hedge"]
DROP = H["risk_drop"]
NZ = R["main_noise_x2"]
S1 = R["markets_noise1"]["summary"]
S2 = R["markets_noise2"]["summary"]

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
    """0.9746, 2 -> 'point nine seven'; 0.076, 2 -> 'point zero eight'."""
    s = f"{abs(x):.{nd}f}"
    whole, frac = s.split(".")
    head = "" if whole == "0" else words(int(whole)) + " "
    return ("minus " if x < 0 else "") + head + "point " + " ".join(ONES[int(c)] for c in frac)


def pc(x):
    """0.6659 -> 67 (whole percent, half up)."""
    return int(x * 100 + 0.5)


# ---- the story's claims, asserted against the run --------------------------------------
assert R["synthetic"] is True
assert P["stocks"] == 50 and P["learn_years"] == 5 and P["test_years"] == 5 and P["days_per_year"] == 252
assert P["drivers"] == ["the whole market", "a sector", "interest rates"]       # "three hidden drivers"
assert P["factor_sd"] == [1.0, 0.7, 0.5]                                       # rates = the weakest
assert P["portfolio_stocks"] == 10 and P["markets"] == 200
SH, TRUE = pc(M["top3_share_learn"]), pc(M["true_share"])
assert (SH, TRUE) == (40, 35), (SH, TRUE)                                      # "forty" / "thirty-five"
assert M["top3_share_learn"] > M["true_share"]                                  # "overstates it a little"
assert max(M["share_learn"][3:10]) < 0.025 < M["share_learn"][2]                 # after the third: small, flat
C = M["corr"]
CD = [round(C[i][i], 2) for i in range(3)]
assert CD == [0.97, 0.92, 0.71], CD
assert all(C[i][i] == max(C[i]) for i in range(3))                              # each matches its own driver
LL2 = M["picture"]["learned_loadings"][1]
assert all(v > 0 for v in LL2[:25]) and all(v < 0 for v in LL2[25:])            # "split into my two groups"
MKT, PCA3, TRU = pc(DROP["market_only"]), pc(DROP["pca3"]), pc(DROP["true_exposure"])
assert (MKT, PCA3, TRU) == (40, 67, 66), (MKT, PCA3, TRU)
assert abs(DROP["pca3"] - DROP["true_exposure"]) < 0.02                         # "about the same"
assert S1["best_driver_is_own"] == [200, 200, 200]                              # "all two hundred"
assert S1["pca3_beats_market_only"] == 200                                       # "every time"
assert (pc(S1["drop_mean"]["pca3"]), pc(S1["drop_mean"]["market_only"])) == (69, 42)
assert round(NZ["corr_diag"][2], 2) == 0.08                                      # "point zero eight"
STAB = M["stability"]
assert min(STAB[:3]) > 0.9 and STAB[3] < 0.6                                     # "the fourth comes back different"
W21 = M["windows"]["21"]
assert W21["corr_diag"][2] < 0.2 and W21["corr_diag"][0] > 0.95                  # B80 answer: mostly no

TITLE = "Can AI Find a Market's Hidden Drivers?"
SLUG = "can-ai-find-hidden-drivers"
TOPIC = "Irreducibly Human"
WEEK = "20–26 Dec 2026 (week 11)"
BUILT = "28 Dec 2026, New York time (backfill)"
COMPOSER = {"topic": TOPIC, "segment": TITLE, "folderLabel": "@HumanitariansAI",
            "modelLabel": "Claude"}

META = {
    "title": TITLE,
    "slug": SLUG,
    "skill": "ai-explainer",
    "kind_note": "weekly STEM explainer (AI in finance), backfill",
    "backfill": True,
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
    "pronounce": {"Boopesh": "bˈuːpɛʃ", "Raman": "ɹˈɑːmən", "Kokoro": "kˈoʊkəɹoʊ"},
    "date": "2026-12-28",
    "week_covered": WEEK,
    "built": BUILT,
    "source": [
        "code/hidden_drivers.py -> code/results.json + code/run.log (numpy simulation, seed "
        f"{R['seed']}; SYNTHETIC market of 50 stocks driven by 3 hidden drivers plus noise, 10 years, plus "
        "200 more markets; run twice, identical)",
        "Connor G, Korajczyk RA. Performance measurement with the arbitrage pricing theory: A new framework "
        "for analysis. Journal of Financial Economics 15(3):373-394, 1986 (NOT READ: the publisher and the "
        "university repository copy are blocked from this machine; cited for the idea of estimating "
        "hidden market factors with principal components only, nothing quoted).",
        "Avellaneda M, Lee J-H. Statistical arbitrage in the US equities market. Quantitative Finance "
        "10(7):761-782, 2010 (NOT READ: the publisher, SSRN and the authors' and other hosts' copies are "
        "blocked from this machine; cited for the idea of using PCA factors in trading only, nothing quoted).",
    ],
    "visual_policy": "Every chart and number is drawn from code/results.json at render time. "
                     "'Synthetic market' is said in the narration and shown on every data beat. "
                     "No logos except the HAI mark on the outro; no person icons.",
    "library_check": "./art scenes searched for 'principal component analysis scree', 'factor loadings bar "
                     "chart' and 'portfolio hedge risk bars' (28 Dec): no fitting component. Bookends: "
                     "ClaudeComposerAsk, ClaudeComposerAsk916, BrutalistHesitantWriter (as the week 10 reels). "
                     "Body beats are custom Manim drawn from results.json.",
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


ASK = "Can PCA find the hidden forces that move a market, from the returns alone?"
ASK_OUT = [f"component 1 vs the true market: correlation {CD[0]:.2f}",
           f"3-component hedge: {PCA3}% less risk (market only: {MKT}%)",
           f"weakest driver, interest rates: only {CD[2]:.2f}"]

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M. This is a backfill for the week of December twentieth to twenty-sixth. "
        "Can AI find a market's hidden drivers? This is an AI voice reading my script.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="finding hidden drivers in a synthetic market…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land: market match, hedge, weakest driver"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    rem("B10", "OVERVIEW",
        "Here's the idea. Fifty stocks can look like fifty separate stories. But they move together, "
        "because a few hidden forces push many at once: the whole market, a sector, interest rates.",
        "BrutalistHesitantWriter",
        {"text": "Fifty stocks, fifty stories.", "face": "serif", "fontSize": 104,
         "lineSpacing": 1.3, "align": "center", "ink": "#2B2A26", "accent": "#A64B2A",
         "bg": "#FAF9F5", "triggerWords": "fifty stories", "replacementWords": "a few drivers",
         "mistakeRate": 4, "charMs": 45, "hesitateBetween": 15, "seed": "boopesh-hidden-drivers",
         "yOffset": -40, "contextTitle": TITLE,
         "contextItems": [{"label": "Stocks", "detail": "move together"},
                          {"label": "Drivers", "detail": "hidden, never labelled"},
                          {"label": "The test", "detail": "PCA on a synthetic market"}]},
        [{"at": 0.05, "event": "'Fifty stocks, fifty stories.' types in the serif"},
         {"at": 0.3, "event": "'fifty stories' turns accent, pauses, deletes; 'a few drivers' types in"},
         {"at": 0.6, "event": "the corrected line holds above three cards: stocks, drivers, the test"}]),
    man("B20", "THE DATA",
        "To test this, I built a synthetic market: fifty stocks, ten years of daily returns. Each stock is "
        "pushed by three hidden drivers I chose, plus its own noise. Because I built it, I know the truth. "
        "Five years are for learning; five for testing.",
        "B20_Data",
        "50 synthetic price paths (cumulative daily moves) drawn as thin lines over 10 years, moving "
        "together; a card with the market formula r = b1 f1 + b2 f2 + b3 f3 + e and the three driver names; "
        "a 10-year bar split learn 5 | test 5. Tag: SYNTHETIC MARKET.",
        [{"at": "fifty stocks", "event": "the 50 paths draw left to right"},
         {"at": "three hidden drivers", "event": "formula card + driver chips"},
         {"at": "I know the truth", "event": "'truth known' chip"},
         {"at": "Five years are", "event": "the timeline bar: learn 5 years | test 5 years"}]),
    man("B30", "PCA",
        f"The method is principal component analysis, or PCA. It's unsupervised: nobody tells it what the "
        f"drivers are. It finds the directions in which stocks move together most. Its top three components "
        f"explain {words(SH)} percent of the day-to-day movement. The true share is {words(TRUE)}; PCA "
        f"overstates it a little, because it also soaks up noise.",
        "B30_PCA",
        "Scree chart: share of movement explained by components 1-10 (learning years); bars 1-3 teal, 4-10 "
        "ghost and flat; right: a stacked bar 'top 3: 40%' against a marker 'true: 35%'.",
        [{"at": "nobody tells it", "event": "'no labels' chip"},
         {"at": "It finds the directions", "event": "the ten bars grow"},
         {"at": "Its top three", "event": "bars 1-3 turn teal; 'top 3: 40%'"},
         {"at": "The true share", "event": "true 35% marker"},
         {"at": "soaks up noise", "event": "the flat tail is bracketed 'noise'"}]),
    man("B40", "THE MATCH",
        f"Did it find the right drivers? I checked on the test years. Component one tracks the true market "
        f"with a correlation of {point(C[0][0], 2)}. Component two tracks the sector at {point(C[1][1], 2)}: "
        f"it split the stocks into my two groups. Component three, interest rates, the weakest driver, only "
        f"{point(C[2][2], 2)}.",
        "B40_Match",
        "Three rows, one per component: the true exposures of the 50 stocks as ghost bars with the learned "
        "loadings over them in teal; the correlation on the test years at the right of each row "
        "(0.97, 0.92, 0.71 in accent).",
        [{"at": "Component one", "event": "row 1 + 0.97"},
         {"at": "Component two", "event": "row 2 + 0.92"},
         {"at": "split the stocks", "event": "the two groups bracketed"},
         {"at": "Component three", "event": "row 3 + 0.71 in accent"}]),
    man("B50", "A HEDGE",
        f"Now a practical use: a portfolio of ten stocks, all from one sector. On the test years, hedging with "
        f"the market alone cuts its daily risk by {words(MKT)} percent. Hedging with the three learned "
        f"components cuts it by {words(PCA3)}, about the same as a hedge built from the true drivers.",
        "B50_Hedge",
        "Four horizontal bars of daily risk on the test years (% a day): unhedged 1.13, market only 0.68 "
        "(-40%), three components 0.38 (-67%), true drivers 0.38 (-66%, ghost).",
        [{"at": "a portfolio of ten", "event": "unhedged bar"},
         {"at": "hedging with the market", "event": "market-only bar, -40%"},
         {"at": "Hedging with the three", "event": "components bar, -67%"},
         {"at": "about the same", "event": "true-drivers bar, -66%"}]),
    man("B60", "200 MARKETS",
        f"Was that one lucky market? I built two hundred more. Each component matched its own driver in all "
        f"two hundred, and the component hedge beat the market-only hedge every time: {words(pc(S1['drop_mean']['pca3']))} "
        f"percent less risk on average, against {words(pc(S1['drop_mean']['market_only']))}.",
        "B60_Markets",
        "Two grids of 200 small squares: 'each component matches its own driver' 200 filled; 'components "
        "beat market-only hedge' 200 filled; average risk cut 69% vs 42%.",
        [{"at": "two hundred more", "event": "two ghost grids of 200"},
         {"at": "Each component matched", "event": "grid 1 fills 200"},
         {"at": "the component hedge", "event": "grid 2 fills 200"},
         {"at": "percent less risk", "event": "69% vs 42% chip"}]),
    man("B70", "TAKEAWAY",
        f"So, can AI find a market's hidden drivers? The strong ones, yes. The limits: with twice the noise, "
        f"the rates component is lost, at a correlation of {point(NZ['corr_diag'][2], 2)}. Components after "
        f"the third are noise; learned again, the fourth comes back different. And PCA can't name what it "
        f"finds: I could check only because this market is synthetic. The ideas come from the two papers "
        f"on screen.",
        "B70_Takeaway",
        "Dark takeaway: 'Strong drivers, yes. Weak ones blur.'; limits card: twice the noise -> rates 0.08; "
        "re-learned similarity 1.00 / 0.99 / 0.94 then 0.52; PCA can't name what it finds; read-more lines "
        "Connor & Korajczyk (1986), Avellaneda & Lee (2010).",
        [{"at": "The strong ones", "event": "headline rule draws"},
         {"at": "The limits", "event": "limits card lights: noise x2, rates 0.08"},
         {"at": "Components after", "event": "re-learned similarity row"},
         {"at": "can't name", "event": "'can't name' line"},
         {"at": "The ideas come", "event": "read-more lines land"}]),
    rem("B80", "YOUR TURN",
        "Your turn. Paste this into Claude: numpy code for a synthetic market with three hidden drivers, and "
        "PCA on the returns. Before you run it, guess: with only one month of data to learn from, does PCA "
        "still find the interest-rate driver?",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Your turn.",
             command="Write numpy code: simulate 50 stocks driven by 3 hidden factors (market, sector, rates) "
                     "plus noise, 10 years of daily returns. Fit PCA on the first 5 years and correlate the top "
                     "3 components with the true factors on the last 5. Guess first: learning from only 21 "
                     "days, does PCA still find the rates factor?",
             runningText="guess first, then run it…"),
        [{"at": 0.15, "event": "the suggested prompt types into the composer"},
         {"at": 0.6, "event": "the prompt holds while the voice explains the guess-first task"}]),
    man("B90", "OUTRO",
        f"{TITLE} Built with Claude, for Humanitarians AI. Subscribe for the next video.",
        "B90_Outro",
        "Manim outro: film title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credit lines, narration, "
        "data and ideas lines, 'Backfill: week of 20–26 Dec 2026'.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

SHORT = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M. This backfill covers December twentieth to twenty-sixth: "
        "can AI find a market's hidden drivers? This is an AI voice reading my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="finding hidden drivers…", output=ASK_OUT[:2], segment="Hidden Drivers"),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "two result lines land"}]),
    man("B20", "THE DATA",
        "I built a synthetic market: fifty stocks pushed by three hidden drivers. PCA, an unsupervised "
        "method, saw only the returns.",
        "B20_Data",
        "Portrait: 50 synthetic price paths moving together; three driver chips (market, sector, rates) "
        "marked hidden; 'PCA sees only the returns'.",
        [{"at": "fifty stocks", "event": "the paths draw"},
         {"at": "PCA, an", "event": "'PCA sees only returns' card"}]),
    man("B30", "THE MATCH",
        f"On the test years, its first component tracked the true market at {point(C[0][0], 2)}, the second "
        f"the sector at {point(C[1][1], 2)}, but the weakest, interest rates, only {point(C[2][2], 2)}.",
        "B30_Match",
        "Portrait: three bars of correlation with the true driver: 0.97, 0.92 (teal), 0.71 (accent).",
        [{"at": "first component", "event": "bar 0.97"},
         {"at": "the second", "event": "bar 0.92"},
         {"at": "the weakest", "event": "bar 0.71"}]),
    man("B40", "A HEDGE",
        f"As a hedge for a ten-stock portfolio, the three components cut risk by {words(PCA3)} percent; the "
        f"market alone, {words(MKT)}.",
        "B40_Hedge",
        "Portrait: daily-risk bars: unhedged 1.13%, market only -40%, three components -67%.",
        [{"at": "As a hedge", "event": "unhedged bar"},
         {"at": "the three components", "event": "components bar -67%"},
         {"at": "market alone", "event": "market-only bar -40%"}]),
    man("B50", "TAKEAWAY",
        "So the strong drivers, it finds. Weak ones get muddled. And remember: this market is synthetic.",
        "B50_Takeaway",
        "Dark portrait takeaway: 'Strong drivers: found. Weak ones: muddled.'; 'synthetic market' caveat card.",
        [{"at": "strong drivers", "event": "headline card"},
         {"at": "this market is synthetic", "event": "caveat card lights"}]),
    man("B90", "OUTRO",
        f"{TITLE} Subscribe to Humanitarians AI.",
        "B90_Outro",
        "Portrait Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

# Boopesh (29 Dec): the video must not say when it was made. The build date stays in the records
# (README, BUILD-LOG, FACTCHECK, metadata "built") only. Keep "backfill" and the week covered.
for _beats in (LANDSCAPE, SHORT):
    _all = " ".join(b["narration_text"] for b in _beats).lower()
    assert "twenty-eighth" not in _all and "28" not in _all and "made on" not in _all, "build date in narration"
    assert "backfill" in _beats[0]["narration_text"].lower()
    assert "december twentieth to twenty-sixth" in _beats[0]["narration_text"].lower()
    for _b in _beats:
        _props = json.dumps((_b["shot"].get("remotion") or {}).get("props", {}), ensure_ascii=False).lower()
        assert "28 dec" not in _props and "twenty-eighth" not in _props, _b["beat_id"]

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
