#!/usr/bin/env python3
"""make_sheet.py -- writes beat_sheet.json (16:9) and short/beat_sheet.json (9:16) for
"Catching the Odd Trade" (Boopesh M.). Backfill for the week of 22-28 Nov 2026, made on 7 Dec 2026.

Every number in the narration is derived from code/results.json and asserted here, so a
re-run of the experiment that changed a number stops this script instead of shipping a
stale line. Re-running preserves what the pipeline and the people wrote back:
metadata.approvals and metadata.build (never created here), and per beat (only while its
narration is unchanged) actual_duration_s / audio_file / build / render_duration_s /
shot.remotion.rendered. Remotion beats get props.durationSeconds from the measured audio.
"""
import json
import re
from pathlib import Path

REEL = Path(__file__).resolve().parent
R = json.loads((REEL / "code" / "results.json").read_text())
P, G, K, D = R["params"], R["groups"], R["top_k"], R["demo"]

ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
        "fifteen sixteen seventeen eighteen nineteen").split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    if n < 1000:
        return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + words(n % 100))
    return words(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + words(n % 1000))


# ---- the story's claims, asserted against the run --------------------------------
assert R["synthetic"] is True
N_TRADES, N_PLANT, N_BLOCK, N_LOUD, N_QUIET = (P["n_trades"], P["n_planted"], P["n_block"],
                                               P["n_loud"], P["n_quiet"])
assert (N_TRADES, N_PLANT, N_BLOCK, N_LOUD, N_QUIET) == (2000, 20, 20, 16, 4)
assert (P["n_trees"], P["psi"]) == (100, 256)
assert R["path_check_max_abs_diff"] < 1e-9
CUT_ODD, CUT_NORM = len(D["odd"]["cuts"]), len(D["normal"]["cuts"])
assert (CUT_ODD, CUT_NORM) == (7, 14), "demo tree changed -- rewrite B30"
LOUD_MEAN = round(G["loud_planted"]["mean_path"])          # 4.66 -> 5
EVERY_MEAN = round(G["everyday"]["mean_path"])             # 13.19 -> 13
assert (LOUD_MEAN, EVERY_MEAN) == (5, 13)
T20, T40 = K["20"], K["40"]
assert (T20["caught"], T20["false_alarms"]) == (14, 6), "top-20 changed -- rewrite B50"
assert (T40["caught_loud"], T40["false_alarms"], T40["false_alarms_block"]) == (16, 24, 19)
assert T40["caught_quiet"] == 0 and K["200"]["caught_quiet"] == 0
assert min(R["quiet_ranks"]) > 400                          # "none of them made the top four hundred"
assert R["all_loud_caught_at"] <= 40
assert R["groups"]["off_price"]["n"] == 8 and D["odd"]["trade"][1] > 0.8   # "far off the market price"

TITLE = "Catching the Odd Trade"
SLUG = "catching-the-odd-trade"
TOPIC = "Irreducibly Human"
LABEL = "Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026."
COMPOSER = {"topic": TOPIC, "segment": TITLE, "folderLabel": "@HumanitariansAI", "modelLabel": "Claude"}

META = {
    "title": TITLE,
    "slug": SLUG,
    "skill": "ai-explainer",
    "kind_note": "STEM explainer (AI in finance) -- " + LABEL,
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
    "pronounce": {"Kokoro": "kˈoʊkəɹoʊ", "Liu": "ljˈuː", "Zhou": "dʒˈoʊ"},
    "date": "2026-12-07",
    "source": [
        "code/isolation_forest.py -> code/results.json + code/run.log (numpy + scikit-learn 1.9.1, seed "
        f"{P['seed']}; SYNTHETIC trades, run twice, identical)",
        "Liu FT, Ting KM, Zhou Z-H. Isolation Forest. Proc. 8th IEEE ICDM, 2008, pp. 413-422, "
        "doi 10.1109/ICDM.2008.17 (NOT READ: every host tried was blocked from this machine; "
        "cited as the origin of the method only, nothing quoted).",
        "scikit-learn 1.9.1 sklearn/ensemble/_iforest.py (read): score s = 2^(-E[h(x)]/c(n)) and "
        "c(n) = 2(ln(n-1) + Euler gamma) - 2(n-1)/n, as computed by the model that was run.",
    ],
    "visual_policy": "Every chart and number is drawn from code/results.json at render time. "
                     "'Synthetic trades' is said in the narration and shown on every data beat. "
                     "No logos except the HAI mark on the outro; no person icons.",
    "library_check": "ClaudeComposerAsk, ClaudeComposerAsk916, BrutalistHesitantWriter (as in the "
                     "2026-11-22 reels). Body beats are custom Manim drawn from results.json.",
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


ASK = "How can an AI spot an odd trade without being told what fraud looks like?"
ASK_OUT = ["odd trades get cut off in a few random cuts",
           f"flag the 20 shortest paths: {T20['caught']} planted, {T20['false_alarms']} false alarms",
           "unusual is not the same as wrong"]
TURN_CMD = ("Write Python with scikit-learn: make 2,000 synthetic trades (size, price gap), plant 20 odd "
            "ones, fit an Isolation Forest and flag the 20 shortest paths. Then add a third column, "
            "trade hour, and plant odd trades at 3 a.m. Does the forest catch them now?")

LANDSCAPE = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about catching the odd trade, with an Isolation "
        "Forest. This is an AI voice reading my script.",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="cutting 2,000 synthetic trades at random…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the composer under 'Hi, Boopesh'"},
         {"at": 0.45, "event": "three result lines land"},
         {"at": 0.8, "event": "the AI-voice disclosure is spoken over the answered composer"}]),
    rem("B10", "OVERVIEW",
        "Here's the idea. You don't have to describe what fraud looks like. Cut the data at random "
        "instead. An odd trade gets separated from the crowd in just a few cuts.",
        "BrutalistHesitantWriter",
        {"text": "Catch odd trades by describing fraud.", "face": "serif", "fontSize": 104,
         "lineSpacing": 1.3, "align": "center", "ink": "#2B2A26", "accent": "#A64B2A",
         "bg": "#FAF9F5", "triggerWords": "describing fraud", "replacementWords": "isolating them",
         "mistakeRate": 4, "charMs": 45, "hesitateBetween": 15, "seed": "boopesh-odd-trade",
         "yOffset": -40, "contextTitle": TITLE,
         "contextItems": [{"label": "Random cuts", "detail": "split the data at random points"},
                          {"label": "Path length", "detail": "count the cuts to isolate a trade"},
                          {"label": "Short path", "detail": "few cuts means an odd trade"}]},
        [{"at": 0.05, "event": "'Catch odd trades by describing fraud.' types in the serif"},
         {"at": 0.3, "event": "'describing fraud' turns accent, pauses, deletes; 'isolating them' types in"},
         {"at": 0.6, "event": "the corrected line holds above three cards"}]),
    man("B20", "THE DATA",
        f"I made {words(N_TRADES)} synthetic trades. This is not real market data. Each trade has a "
        "size, and a price gap: how far it traded from the market price. Most sit in one big cloud. "
        f"{words(N_BLOCK).capitalize()} are big block trades, rare but legitimate. And I planted "
        f"{words(N_PLANT)} odd ones, without telling the model which.",
        "B20_Trades",
        "Scatter of 2,000 synthetic trades: x = trade size (log scale, $100 to $10M), y = price gap vs "
        "the market (%). Everyday cloud in teal; block trades ring on the right; planted odd trades in "
        "accent appear last. Tag: SYNTHETIC TRADES.",
        [{"at": "two thousand synthetic trades", "event": "the empty axes are ghosts; the dots fade in"},
         {"at": "a price gap", "event": "the y axis label lights"},
         {"at": "block trades", "event": "the 20 block trades are ringed"},
         {"at": "I planted", "event": "the 20 planted trades turn accent"}]),
    man("B30", "ONE RANDOM TREE",
        "Now cut at random. Pick size or price gap, then a random point between the lowest and highest "
        "value. Keep the side with your trade, and cut again, until it stands alone. In this random "
        f"tree, a planted trade far off the market price was alone after {words(CUT_ODD)} cuts. A trade "
        f"from the middle of the cloud took {words(CUT_NORM)}.",
        "B30_OneTree",
        "Two panels from one random isolation tree (256 trades): left, cuts close in on a planted "
        "off-price trade (7 cuts); right, on a central everyday trade (14 cuts). Cut counters.",
        [{"at": "Now cut at random", "event": "the first cut line sweeps across the left panel"},
         {"at": "In this random tree", "event": "left: the box closes on the odd trade, counter 7"},
         {"at": "A trade from the middle", "event": "right: 14 cuts close in on the central trade"}]),
    man("B40", "THE FOREST",
        f"One tree is luck, so build a forest: a hundred trees, each cut from {words(P['psi'])} random "
        "trades. Average the cuts, and you get the path length. The planted trades that sit off the "
        f"cloud average about {words(LOUD_MEAN)}. Everyday trades average about {words(EVERY_MEAN)}. "
        "A short path means an odd trade.",
        "B40_Forest",
        "Average path length per group as a dot strip (2 to 16 cuts): everyday trades a teal band near 13, "
        "block trades near 6, planted off-cloud trades in accent near 5. The score formula below.",
        [{"at": "build a forest", "event": "a hundred tree glyphs tile in"},
         {"at": "Average the cuts", "event": "the path-length axis appears"},
         {"at": "sit off the", "event": "accent dots land near 5"},
         {"at": "Everyday trades", "event": "the teal band lands near 13; the formula appears"}]),
    man("B50", "CATCH VS FALSE ALARMS",
        f"So flag the shortest paths. Flag twenty, as many as I planted: {words(T20['caught'])} are "
        f"planted trades, and {words(T20['false_alarms'])} are false alarms. Flag forty, and all "
        f"{words(N_LOUD)} planted trades that sit off the cloud are caught. But now there are "
        f"{words(T40['false_alarms'])} false alarms, and {words(T40['false_alarms_block'])} of them are "
        "those big, honest block trades.",
        "B50_Catch",
        "Two rows (flag 20, flag 40): each a strip of squares, accent = planted caught, outline = false "
        "alarm, with block trades marked. Counts beside each row.",
        [{"at": "Flag twenty", "event": "row 1 fills: 14 accent, 6 outlined"},
         {"at": "Flag forty", "event": "row 2 fills: 16 accent, 24 outlined"},
         {"at": "honest block trades", "event": "19 of the outlines get the block mark"}]),
    man("B60", "THE LIMIT",
        f"Here's the honest limit. {words(N_QUIET).capitalize()} planted trades look ordinary in size and "
        "price; what makes them odd isn't in these two columns. None of them made the top four hundred. "
        "The forest can only isolate what looks different in the data you give it.",
        "B60_Limit",
        "The ranking as one long bar (1 to 2,000); the four quiet planted trades marked at their ranks "
        "(483, 1372, 1629, 1841); the scatter inset shows them inside the cloud.",
        [{"at": "look ordinary", "event": "the four quiet trades light up inside the cloud"},
         {"at": "None of them", "event": "their rank markers drop onto the long bar"},
         {"at": "The forest can only", "event": "caption: only what the columns show"}]),
    man("B70", "TAKEAWAY",
        "So, the takeaway. An Isolation Forest finds trades that look different, fast, and without "
        "labels. But different isn't the same as wrong. It flags rare, honest trades, and it misses odd "
        "trades that look ordinary. A person still checks the list. The method comes from Liu, Ting and "
        "Zhou, in twenty oh-eight.",
        "B70_Takeaway",
        "Dark takeaway beat: 'different' vs 'wrong' as two overlapping circles; three short lines; "
        "a further-reading line.",
        [{"at": "different isn't", "event": "two circles separate: different / wrong"},
         {"at": "It flags rare", "event": "the two failure lines land"},
         {"at": "The method comes from", "event": "the reading line lands"}]),
    rem("B80", "YOUR TURN",
        "Your turn. Paste this into Claude: Python that makes two thousand synthetic trades, plants "
        "twenty odd ones, and flags the twenty shortest isolation paths. Then add a third column, the "
        "hour of the trade, and plant odd trades at three in the morning. Before you run it, guess: does "
        "the new column help the forest catch them?",
        "ClaudeComposerAsk",
        dict(COMPOSER, greeting="Your turn.", command=TURN_CMD, runningText="guess first, then run it…"),
        [{"at": 0.15, "event": "the suggested prompt types into the composer"},
         {"at": 0.6, "event": "the prompt holds while the voice explains the guess-first task"}]),
    man("B90", "OUTRO",
        f"{TITLE}. Built with Claude, for Humanitarians AI. Subscribe for the next video.",
        "B90_Outro",
        "Manim outro: title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits, narration and data lines.",
        [{"at": 0.1, "event": "title and HAI mark land"},
         {"at": "Subscribe", "event": "SUBSCRIBE pill presses"}]),
]

SHORT = [
    rem("B00", "INTRO",
        "Hi, I am Boopesh M., and this video is about catching the odd trade with an Isolation Forest. "
        "This is an AI voice reading my script.",
        "ClaudeComposerAsk916",
        dict(COMPOSER, greeting="Hi, Boopesh", command=ASK,
             runningText="cutting 2,000 synthetic trades…", output=ASK_OUT),
        [{"at": 0.1, "event": "the ask types into the portrait composer"},
         {"at": 0.5, "event": "three result lines land"}]),
    man("B20", "RANDOM CUTS",
        f"I made {words(N_TRADES)} synthetic trades and planted {words(N_PLANT)} odd ones. Then I cut "
        "the data at random, again and again. A planted trade far off the market price was alone after "
        f"{words(CUT_ODD)} cuts. A trade from the middle took {words(CUT_NORM)}.",
        "B20_Cuts",
        "Portrait: the scatter on top; below, the two cut sequences from one random tree with counters 7 and 14.",
        [{"at": "synthetic trades", "event": "the cloud fades in"},
         {"at": "cut", "event": "cut lines close in on the odd trade"},
         {"at": "from the middle", "event": "14 cuts close in on the central trade"}]),
    man("B30", "WHAT IT CATCHES",
        "A forest of a hundred random trees averages those cuts. Flag the twenty shortest paths, and "
        f"{words(T20['caught'])} are my planted trades. Flag forty, and all {words(N_LOUD)} that sit off "
        "the cloud are caught.",
        "B30_Flag",
        "Portrait: two rows of squares (flag 20, flag 40), accent = planted caught, outline = false alarm.",
        [{"at": "Flag the twenty", "event": "row 1 fills"},
         {"at": "Flag forty", "event": "row 2 fills"}]),
    man("B40", "TAKEAWAY",
        f"But {words(T40['false_alarms_block'])} of the false alarms are honest block trades, and the "
        f"{words(N_QUIET)} planted trades that look ordinary rank far down the list. Different isn't the "
        "same as wrong, so a person still checks the list.",
        "B40_Takeaway",
        "Dark portrait takeaway: different vs wrong; two failure lines.",
        [{"at": "honest block trades", "event": "line 1 lands"},
         {"at": "look ordinary", "event": "line 2 lands"},
         {"at": "Different isn't", "event": "the two circles separate"}]),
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
        assert re.fullmatch(r"B[0-9]0", b["beat_id"]), b["beat_id"]   # B00, B10 ... B90 only
    path = folder / "beat_sheet.json"
    old = json.loads(path.read_text()) if path.exists() else {"metadata": {}, "beats": []}
    oldb = {b["beat_id"]: b for b in old.get("beats", [])}
    meta = dict(META, **extra_meta)
    for k in ("approvals", "build"):            # preserved, never created here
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
