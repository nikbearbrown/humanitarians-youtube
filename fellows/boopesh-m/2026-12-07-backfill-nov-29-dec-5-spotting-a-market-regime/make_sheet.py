#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16) for
"Spotting a Market Regime" (Boopesh M.). Backfill for the week of 29 Nov - 5 Dec 2026,
made on 7 Dec 2026.

Every number in the narration is derived from code/results.json and asserted here, so
a re-run of the simulation that changed a number stops this script instead of shipping
a stale line. Re-running preserves what the pipeline wrote back: metadata.approvals and
metadata.build, and per beat (when its narration is unchanged) actual_duration_s /
audio_file / build / render_duration_s / shot.remotion.rendered. This script never
writes an approval itself: the voice approval must come from Boopesh.
"""
import json
import re
from pathlib import Path

REEL = Path(__file__).resolve().parent
R = json.loads((REEL / "code" / "results.json").read_text())
TR, L, TE, EX = R["true"], R["learned"], R["test"], R["example"]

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


def pct(x):
    """0.8925 -> 'eighty-nine percent' (rounded to a whole percent)."""
    return words(round(x * 100)) + " percent"


def point(x, nd):
    """0.813, 2 -> 'point eight one'; 1.56, 2 -> 'one point five six'."""
    s = f"{abs(x):.{nd}f}"
    whole, frac = s.split(".")
    head = "" if whole == "0" else words(int(whole)) + " "
    return ("minus " if x < 0 else "") + head + "point " + " ".join(ONES[int(c)] for c in frac)


# ---- the story's claims, asserted against the run --------------------------------------
assert R["synthetic"] is True
P = R["params"]
YEARS = P["days_per_series"] / 252
assert YEARS == 10, "narration says ten years"
assert TR["sigma"] == [0.8, 1.6] and TR["sigma"][1] == 2 * TR["sigma"][0]       # "twice as much"
assert TR["mu"][1] < 0 < TR["mu"][0]                                             # stormy drifts down
assert (round(L["sigma"][0], 2), round(L["sigma"][1], 2)) == (0.81, 1.56)
assert round(L["stay_stormy"] * 100) == 95 and round(TR["A"][1][1] * 100) == 96
assert round(L["mu"][1], 1) == -0.2 and TR["mu"][1] == -0.1                      # drift is harder
assert R["em"]["monotone"] and R["em"]["iterations"] == 143
ACC_H, ACC_R, ACC_C = round(TE["acc_hindsight"] * 100), round(TE["acc_realtime"] * 100), \
    round(TE["acc_always_calm"] * 100)
assert (ACC_H, ACC_R, ACC_C) == (94, 89, 76), "results changed -- rewrite the narration numbers"
assert TE["lag_on_median"] == 2.0 and TE["lag_on_max"] == 11
assert TE["storms"] == 27 and TE["caught"] == 21 and TE["missed"] == 6
assert (TE["short_storms"], TE["short_missed"]) == (8, 5) and P["short_storm_days"] == 5
assert EX["lag"] == 2 == TE["lag_on_median"]                                     # the example is a median case
p_ex = EX["p_realtime"][15:15 + EX["days"]]
first_sure = next(i for i in range(len(p_ex)) if all(v > 0.5 for v in p_ex[i:]))
assert first_sure == 15                                                          # "wobbles for about two weeks"
SENS = {round(s["sigma_storm"], 2): s for s in R["sensitivity"]}
assert SENS[1.2]["lag_on_median"] > SENS[1.6]["lag_on_median"]                  # B80 answer: later

TITLE = "Spotting a Market Regime"
SLUG = "spotting-a-market-regime"
TOPIC = "Irreducibly Human"
LABEL = "Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026."
COMPOSER = {"topic": TOPIC, "segment": TITLE, "folderLabel": "@HumanitariansAI",
            "modelLabel": "Claude"}

META = {
    "title": TITLE,
    "slug": SLUG,
    "skill": "ai-explainer",
    "kind_note": "STEM explainer (AI in finance); " + LABEL,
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
    "pronounce": {"Kokoro": "kˈoʊkəɹoʊ"},
    "date": "2026-12-07",
    "source": [
        "code/regime_hmm.py -> code/results.json + code/run.log (numpy only, seeds "
        f"{P['seed_train']} train / {P['seed_test']} held-out; SYNTHETIC returns, run twice, identical)",
        "Hamilton JD. A New Approach to the Economic Analysis of Nonstationary Time Series and the "
        "Business Cycle. Econometrica 57(2), 1989 (NOT READ: JSTOR, the Econometric Society and "
        "RePEc are blocked from this machine; cited as the origin of the regime-switching idea only, "
        "nothing quoted).",
    ],
    "visual_policy": "Every chart and number is drawn from code/results.json at render time. "
                     "'Synthetic market' is said in the narration and shown on every data beat. "
                     "No logos except the HAI mark on the outro; no person icons.",
    "library_check": "ClaudeComposerAsk, ClaudeComposerAsk916, BrutalistHesitantWriter (the same "
                     "patterns the 22 Nov reel rendered with this toolkit commit). Body beats are "
                     "custom Manim drawn from results.json.",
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


ASK = "Can a model tell a calm market from a stormy one, and how late does it notice a switch?"
ASK_OUT = [f"real time: {ACC_R}% of days labelled right",
           f"a new storm noticed a median {int(TE['lag_on_median'])} days late",
           f"short storms: {TE['short_missed']} of {TE['short_storms']} missed"]

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about spotting a market regime with a hidden "
        "Markov model. This is an AI voice reading my script.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="fitting a two-state model to synthetic returns…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land: accuracy, delay, short storms"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    rem("B10", "OVERVIEW",
        "Here's the idea. Markets seem to switch moods, between calm stretches and stormy ones. "
        "A model can't see a storm coming. But it can notice one, a few days in.",
        "BrutalistHesitantWriter",
        {"text": "Spot a storm before it starts.", "face": "serif", "fontSize": 104,
         "lineSpacing": 1.3, "align": "center", "ink": "#2B2A26", "accent": "#A64B2A",
         "bg": "#FAF9F5", "triggerWords": "before it starts", "replacementWords": "a few days in",
         "mistakeRate": 4, "charMs": 45, "hesitateBetween": 15, "seed": "boopesh-regime",
         "yOffset": -40, "contextTitle": TITLE,
         "contextItems": [{"label": "Calm", "detail": "small daily moves"},
                          {"label": "Stormy", "detail": "big daily moves"},
                          {"label": "The model", "detail": "guesses which one we're in"}]},
        [{"at": 0.05, "event": "'Spot a storm before it starts.' types in the serif"},
         {"at": 0.3, "event": "'before it starts' turns accent, pauses, deletes; 'a few days in' types in"},
         {"at": 0.6, "event": "the corrected line holds above three cards: calm, stormy, the model"}]),
    man("B20", "THE DATA",
        f"To test it honestly, I built the market myself: {words(YEARS)} years of synthetic daily "
        f"returns. Calm days move about {point(TR['sigma'][0], 1)} percent. Stormy days move twice as "
        f"much, and drift down. Because I built it, I know exactly when every storm began.",
        "B20_Data",
        "500 held-out days of synthetic returns as thin spikes; stormy stretches shaded in accent "
        "(the truth the model never sees); two chips: calm ~0.8%/day, stormy ~1.6%/day and drifting down. "
        "Tag: SYNTHETIC MARKET.",
        [{"at": "synthetic daily", "event": "the return spikes draw left to right"},
         {"at": "Calm days", "event": "calm chip lights"},
         {"at": "twice as much", "event": "stormy chip lights; the stormy stretches shade"},
         {"at": "I know exactly", "event": "'hidden truth' label on the shading"}]),
    man("B30", "THE MODEL",
        "The model is a two-state hidden Markov model. Each day the market is calm or stormy, and "
        "it tends to stay where it is. We never see the state, only the return. So each day the model "
        "updates its belief: yesterday's belief, times the odds of switching, times how well today's "
        "return fits.",
        "B30_Model",
        "Two state cards (calm, stormy) with 'stays' and 'switches' arrows; a curtain 'hidden' over them; "
        "below, one day's return dropping in; the one formula, the forward update, with three plain labels.",
        [{"at": "calm or stormy", "event": "the two state cards land"},
         {"at": "tends to stay", "event": "stay / switch odds appear on the arrows"},
         {"at": "We never see", "event": "'hidden' bar covers the states; only the return is visible"},
         {"at": "updates its belief", "event": "the formula appears with three labels"}]),
    man("B40", "WHAT IT LEARNED",
        f"It starts from a vague guess and learns from one ten-year series, with the Baum-Welch "
        f"algorithm. It found calm days moving {point(L['sigma'][0], 2)} percent, and stormy days "
        f"{point(L['sigma'][1], 2)}; the truth was {point(TR['sigma'][0], 1)} and "
        f"{point(TR['sigma'][1], 1)}. A storm lasts another day {pct(L['stay_stormy'])} of the time; "
        f"truly, {words(round(TR['A'][1][1] * 100))}. The drift was harder: {point(L['mu'][1], 1)} "
        f"percent a day, against a true {point(TR['mu'][1], 1)}. Volatility is what gives a regime away.",
        "B40_Learned",
        "A three-row table, true vs learned: calm move, stormy move, odds a storm lasts another day "
        "(learned values in teal, close to the truth); a fourth row, stormy drift, in accent: the miss.",
        [{"at": "vague guess", "event": "the guess column shows, then rows fill"},
         {"at": "It found calm", "event": "rows 1-2: 0.81 vs 0.80, 1.56 vs 1.60"},
         {"at": "lasts another day", "event": "row 3: 95% vs 96%"},
         {"at": "The drift was harder", "event": "row 4 in accent: -0.2 vs -0.1"}]),
    man("B50", "HOW WELL",
        f"Then the test, on a second ten-year series it never saw. With hindsight, using later days "
        f"too, it labels {pct(TE['acc_hindsight'])} of days right. In real time, using only the past, "
        f"{words(ACC_R)}. Calling every day calm would score {words(ACC_C)}, since most days are "
        f"calm.",
        "B50_Accuracy",
        "Three strips over the same 500 held-out days: true regime, hindsight flags, real-time flags; "
        "beside them three bars: always calm 76%, real time 89%, hindsight 94% (accent).",
        [{"at": "never saw", "event": "the true-regime strip draws"},
         {"at": "With hindsight", "event": "hindsight strip + bar 94%"},
         {"at": "In real time", "event": "real-time strip + bar 89%"},
         {"at": "every day calm", "event": "baseline bar 76%"}]),
    man("B60", "THE DELAY",
        f"How late is it? Here's one storm. In real time, the model's belief crosses fifty percent "
        f"{words(EX['lag'])} days in, then wobbles for about two weeks before it's sure. Across the "
        f"{words(TE['caught'])} storms it caught, the median delay was {words(TE['lag_on_median'])} "
        f"days; the worst, {words(TE['lag_on_max'])}.",
        "B60_Delay",
        "45 held-out days around one storm: the true storm as a shaded band; the real-time P(stormy) "
        "line in accent crossing the 50% line two days in, wobbling, then holding; the hindsight line "
        "in teal, clean; chips: median delay 2 days, worst 11, caught 21 of 27.",
        [{"at": "Here's one storm", "event": "the storm band appears with 'storm starts'"},
         {"at": "crosses", "event": "the real-time line draws; a marker at day 2"},
         {"at": "wobbles", "event": "the line dips back under 50%, then holds above"},
         {"at": "Across the", "event": "chips: median 2 days, worst 11"}]),
    man("B70", "TAKEAWAY",
        f"So the model confirms a storm; it doesn't predict one. The honest limitation: it needs a few "
        f"days of evidence. {words(TE['short_storms']).capitalize()} storms lasted five days or less, "
        f"and in real time it missed {words(TE['short_missed'])} of them. This market also had exactly "
        f"two regimes, by design. The idea goes back to James Hamilton's paper on regime switching, "
        f"from nineteen eighty-nine.",
        "B70_Takeaway",
        "Dark takeaway: 'confirms, doesn't predict'; limitation card: 5 of 8 short storms missed in "
        "real time (eight small tiles, five hollow); caveat: synthetic, exactly two regimes; read-more line.",
        [{"at": "confirms a storm", "event": "headline lands"},
         {"at": "honest limitation", "event": "limitation card lights; eight tiles, five hollow"},
         {"at": "exactly two regimes", "event": "caveat line"},
         {"at": "The idea goes back", "event": "read-more line lands"}]),
    rem("B80", "YOUR TURN",
        "Your turn. Paste this into Claude: numpy code for a two-state hidden Markov model on synthetic "
        "returns. Before you run it, guess: if stormy days are only one and a half times as volatile, "
        "does the delay get longer or shorter?",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Your turn.",
             command="Write numpy code for a 2-state Gaussian hidden Markov model (forward-backward + "
                     "Baum-Welch) on synthetic calm and stormy daily returns. Measure how many days "
                     "late it flags each storm. Then make stormy days only 1.5x as volatile: longer "
                     "or shorter delay?",
             runningText="guess first, then run it…"),
        [{"at": 0.15, "event": "the suggested prompt types into the composer"},
         {"at": 0.6, "event": "the prompt holds while the voice explains the guess-first task"}]),
    man("B90", "OUTRO",
        f"{TITLE}. Built with Claude, for Humanitarians AI. Subscribe for the next video.",
        "B90_Outro",
        "Manim outro: film title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credit lines, narration "
        "and data-source lines.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

SHORT = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about spotting a market regime. This is an AI voice "
        "reading my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="fitting a two-state model…", output=ASK_OUT[:2], segment="Spotting a Regime"),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "two result lines land"}]),
    man("B20", "THE SETUP",
        "I built a synthetic market that switches between calm days and stormy days, which move twice "
        "as much. A two-state hidden Markov model only sees the returns, and has to guess which "
        "regime we're in.",
        "B20_Setup",
        "Portrait: synthetic return spikes with stormy stretches shaded; calm and stormy chips; "
        "'the model only sees the spikes'.",
        [{"at": "synthetic market", "event": "spikes draw; stormy stretches shade"},
         {"at": "only sees the returns", "event": "the shading fades to a ghost: hidden"}]),
    man("B30", "HOW WELL",
        f"On ten years it never saw, it labelled {pct(TE['acc_realtime'])} of days right in real time, "
        f"and {pct(TE['acc_hindsight'])} with hindsight. Calling every day calm scores "
        f"{words(ACC_C)}.",
        "B30_Accuracy",
        "Portrait: three accuracy bars, always calm 76, real time 89, hindsight 94.",
        [{"at": "in real time", "event": "real-time bar"},
         {"at": "with hindsight", "event": "hindsight bar"},
         {"at": "every day calm", "event": "baseline bar"}]),
    man("B40", "THE DELAY",
        f"It noticed a new storm a median {words(TE['lag_on_median'])} days late. And storms of five "
        f"days or less? It missed {words(TE['short_missed'])} of {words(TE['short_storms'])}.",
        "B40_Delay",
        "Portrait: one storm band, the real-time belief line crossing 50% two days in; eight short-storm "
        "tiles, five hollow.",
        [{"at": "days late", "event": "the line crosses 50%"},
         {"at": "It missed", "event": "eight tiles, five hollow"}]),
    man("B50", "TAKEAWAY",
        "So it confirms a storm. It doesn't predict one. And remember, this is a synthetic market, "
        "not a real one.",
        "B50_Takeaway",
        "Dark portrait takeaway: 'confirms, doesn't predict', 'synthetic market' caveat card.",
        [{"at": "confirms", "event": "headline lands"},
         {"at": "synthetic market", "event": "caveat card lights"}]),
    man("B90", "OUTRO",
        f"{TITLE}. Subscribe to Humanitarians AI.",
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
