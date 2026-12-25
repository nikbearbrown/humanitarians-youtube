#!/usr/bin/env python3
"""Author beat_sheet.json for hai-guessing-what-comes-next — kid-friendly
speculative decoding cut.

Subject: a from-scratch speculative decoding notebook. A small draft model
guesses the next few tokens, the big target model checks all of them in ONE
forward pass, and an accept/reject test plus a leftover distribution makes the
output provably identical to what the target would have written alone.
This reel TEACHES.

The spine is the exactness claim and the notebook's proof of it. The notebook
stress-tests the algorithm with a DELIBERATELY BAD guesser whose own writing is
visibly different from the target's, and shows that used as a guesser inside the
trick its output sits as close to the target as two honest batches of the
target's own writing sit to each other. A bad guesser costs speed, never
correctness.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\files\speculative_decoding_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidOneWordAtATime", "KidGuessAndCheck", "KidLeftoverJar",
         "KidBadGuesserProof", "KidSpeedBoard", "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])


def one(pattern, name, cast=str):
    m = re.search(pattern, ALL, re.M)
    assert m, f"could not parse {name}"
    return cast(m.group(1).replace(",", ""))


# ── the models ────────────────────────────────────────────────────────────
T_PARAMS = one(r"^target: ([\d,]+) params", "target params", int)
T_LOSS = one(r"^target: [\d,]+ params, val loss ([\d.]+)", "target loss", float)
D_PARAMS = one(r"^small draft: ([\d,]+) params", "draft params", int)
D_SHRINK = one(r"^small draft: [\d,]+ params \((\d+)x smaller", "draft shrink", int)
D_LOSS = one(r"^small draft: .*val loss ([\d.]+)", "draft loss", float)
BG_LOSS = one(r"^bigram draft: val loss ([\d.]+)", "bigram loss", float)
BAD_LOSS = one(r"^deliberately bad draft: val loss ([\d.]+)", "bad draft loss", float)

# ── the worked round (the notebook's own trace) ───────────────────────────
ROUNDS = re.findall(
    r"^round (\d+): draft guessed \[(.+?)\]\s+->\s+kept (\d+) token\(s\), (.+)$", ALL, re.M)
assert len(ROUNDS) >= 3, ROUNDS


def parse_round(idx):
    _, body, kept, tail = ROUNDS[idx]
    marks = body.split()
    guesses = [w[1:] for w in marks]
    n_ok = sum(1 for w in marks if w.startswith("\u2713"))
    m = re.search(r"'([^']+)'", tail)
    kind = "fix" if "resamples" in tail else "bonus" if "bonus" in tail else "end"
    return dict(guesses=guesses, n_ok=n_ok, kept=int(kept),
                extra=(m.group(1) if m else ""), kind=kind)


R_ALL = parse_round(0)          # every guess accepted, plus a free bonus word
R_MIX = parse_round(2)          # a rejection partway through
TOTAL_TOK = one(r"^(\d+) tokens with \d+ target passes", "trace tokens", int)
TOTAL_PASS = one(r"^\d+ tokens with (\d+) target passes", "trace passes", int)

# ── the distribution stress test ──────────────────────────────────────────
def tv(label):
    m = re.search(rf"^{re.escape(label)}\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$", ALL, re.M)
    assert m, f"could not parse total-variation row {label!r}"
    return dict(words=float(m.group(1)), length=float(m.group(2)), first=float(m.group(3)))


NOISE = tv("another plain batch (noise floor)")
SPEC = tv("speculative, with the bad draft")
BADONLY = tv("the bad draft alone")

# ── acceptance rate and tokens per pass ───────────────────────────────────
def accept(label):
    m = re.search(rf"^{re.escape(label)}\s+acceptance rate \u2248 ([\d.]+)\s+"
                  rf"tokens per target pass: (.+)$", ALL, re.M)
    assert m, f"could not parse acceptance row {label!r}"
    pairs = re.findall(r"k=(\d+): ([\d.]+)", m.group(2))
    assert pairs, m.group(2)
    return dict(alpha=float(m.group(1)),
                ks=[int(k) for k, _ in pairs],
                vals=[float(v) for _, v in pairs])


A_GOOD = accept("small GPT draft")
A_BIGRAM = accept("bigram draft")
A_BAD = accept("bad draft")

# ── greedy decoding ───────────────────────────────────────────────────────
G_CALLS = one(r"^greedy target:\s+'.*'\s+\((\d+) target passes\)", "greedy passes", int)
G_SPEC = one(r"^greedy speculative:\s+'.*'\s+\((\d+) target passes\)", "greedy spec passes", int)
G_SAME = one(r"^identical output: (\w+)", "identical flag") == "True"
G_TEXT = one(r"^greedy target:\s+'(.*?)'\s+\(", "greedy text")

# ── assertions that encode the ARGUMENT, not just the values ──────────────
assert SPEC["words"] <= NOISE["words"] * 1.5, (NOISE, SPEC)
#      ^ speculative output is as close to the target as the target is to itself
assert BADONLY["words"] > 4 * SPEC["words"], (SPEC, BADONLY)
assert BADONLY["length"] > 2 * SPEC["length"], (SPEC, BADONLY)
assert BADONLY["first"] > 5 * SPEC["first"], (SPEC, BADONLY)
#      ^ ...even though that same draft, left to write alone, is visibly different
assert BAD_LOSS > BG_LOSS > D_LOSS, (D_LOSS, BG_LOSS, BAD_LOSS)   # the drafts rank as intended
assert A_GOOD["alpha"] > A_BAD["alpha"], (A_GOOD, A_BAD)          # a better draft is kept more often
assert A_GOOD["vals"][-1] > 1.9 * A_BAD["vals"][-1], (A_GOOD, A_BAD)
#      ^ and that difference compounds: at the largest k it is nearly twice the tokens per pass
assert A_GOOD["vals"] == sorted(A_GOOD["vals"]), A_GOOD          # more guesses never hurts
assert G_SPEC < G_CALLS, (G_CALLS, G_SPEC)                        # greedy really is fewer passes
assert G_SAME, "greedy speculative output was NOT identical to greedy target output"
#      ^ the whole claim of the reel, asserted

print(f"[nb] target {T_PARAMS:,} params loss {T_LOSS} · draft {D_PARAMS:,} ({D_SHRINK}x) loss {D_LOSS}")
print(f"[nb] bigram {BG_LOSS} · deliberately bad {BAD_LOSS}")
print(f"[nb] trace: {TOTAL_TOK} tokens in {TOTAL_PASS} target passes")
print(f"[nb] round all-accepted {R_ALL} ")
print(f"[nb] round with a rejection {R_MIX}")
print(f"[nb] TV noise {NOISE} · spec {SPEC} · bad-alone {BADONLY}")
for n, a in [("good", A_GOOD), ("bigram", A_BIGRAM), ("bad", A_BAD)]:
    print(f"[nb] {n:6s} alpha {a['alpha']} · k{a['ks']} -> {a['vals']}")
print(f"[nb] greedy {G_CALLS} passes -> {G_SPEC}, identical={G_SAME}")

B = []


def add(bid, act, text, pattern, props, motion="illustrate"):
    B.append({
        "beat_id": bid, "act": act, "narration_text": text,
        "shot": {"type": "GRAPHIC", "source": "remotion", "motion": motion,
                 "remotion": {"pattern": pattern, "props": props}},
        "estimated_duration_s": round(len(text.split()) / WPS, 1),
        "audio_file": f"mp3/beat-{bid}.mp3",
    })


def stmt(bid, act, text, eyebrow, headline, kicker="", motion="fade"):
    add(bid, act, text, "IdxStatement",
        {"eyebrow": eyebrow, "headline": headline, "kicker": kicker}, motion)


add("B00", "ASK",
    "Here is a trick that makes a big machine write faster without changing one single word "
    "of what it would have written. This is Humanitarians AI. Not nearly the same words. "
    "The same words. And the way it works is that a much smaller machine does the guessing.",
    "ClaudeComposerAsk",
    {"greeting": "Make it faster, change nothing.", "topic": "GUESSING WHAT COMES NEXT",
     "segment": "Guessing What Comes Next",
     "command": ("Explain speculative decoding for children. Show me why writing is slow, how the "
                 "guessing works, and then prove the output really is unchanged \u2014 "
                 "including with a deliberately terrible guesser."),
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["a small one guesses the next few words",
                "the big one checks them all in one go",
                "a bad guesser costs speed, never correctness"]},
    "type-on")

add("B01", "SLOW",
    "First, why writing is slow. The machine makes one word, stops, and starts again from the "
    "beginning for the next one. Each word has to wait for the one in front of it. "
    f"That is why a short review of {TOTAL_TOK} words takes {TOTAL_TOK} separate goes. "
    "And the surprising part is that the thinking is not what takes the time.",
    "KidOneWordAtATime",
    {"sentence": ["the", "pasta", "was", "lovely", "and", "the", "coffee", "was"],
     "trips": str(TOTAL_TOK)},
    "stagger")

stmt("B02", "WHY",
     "What takes the time is fetching. Before it can choose even one word, the machine has to read "
     "everything it knows, all of it, from one end to the other. For a really big one that is more "
     "reading than your whole computer could hold. "
     "So picture a librarian who has to walk the entire library before writing down a single word.",
     "IT IS THE FETCHING, NOT THE THINKING", "Walk the whole library. Write one word. Walk it again.",
     "the walk costs the same whatever you came for")

stmt("B03", "IDEA",
     "Which hands you the trick, because here is the thing about that walk. "
     "Fetching everything to choose one word, and fetching everything to check five words, "
     "cost almost exactly the same. The walk is the expense, not what you do when you get there. "
     "So let something small and fast guess the next few words, and check all of them in one walk.",
     "ONE WALK, FIVE WORDS", "Checking five costs about what choosing one costs.",
     "so the only waste left is guessing badly")

add("B04", "ROUND",
    "Here is one round of it. The small guesser writes four words. The big one looks at all four "
    "at once, in a single go, and marks them left to right. "
    f"These two it agrees with. This one it does not, so that guess and everything behind it "
    f"is thrown away \u2014 and the big one writes the next word, \u201c{R_MIX['extra']}\u201d, itself. "
    f"Which still leaves {R_MIX['kept']} words out of one walk instead of one. "
    "And when it agrees with every guess, you get all of them plus a free word on top.",
    "KidGuessAndCheck",
    {"guesses": R_MIX["guesses"], "nOk": R_MIX["n_ok"],
     "extra": R_MIX["extra"], "extraKind": R_MIX["kind"], "kept": str(R_MIX["kept"])},
    "stagger")

stmt("B05", "TALLY",
     f"Across the whole review that is {TOTAL_TOK} words from {TOTAL_PASS} walks, "
     f"where writing it the ordinary way would have taken {TOTAL_TOK}. "
     "And notice it can never be worse. Even a round where the very first guess is wrong "
     "still produces one word, which is exactly what you would have got anyway.",
     "NEVER WORSE, OFTEN BETTER", f"{TOTAL_TOK} words from {TOTAL_PASS} walks.",
     "a wrong guess wastes guessing, not walking")

add("B06", "RULE",
    "But hold on. If a cheap fast guesser is picking the words, surely the writing comes out "
    "a bit worse? It does not. Here is the rule that stops it. "
    "When the big one is at least as keen on a guessed word as the guesser was, it keeps it, always. "
    "And when the guesser was over-confident, it keeps that word only sometimes.",
    "KidLeftoverJar",
    {"word": R_MIX["guesses"][R_MIX["n_ok"]] if len(R_MIX["guesses"]) > R_MIX["n_ok"] else ".",
     "qPct": 0.74, "pPct": 0.21},
    "stagger")

stmt("B07", "EXACT",
     "How often is sometimes? Exactly as often as the big one would have picked that word by itself. "
     "And when a guess is thrown out, the replacement is drawn only from the words the big one "
     "wanted and the guesser was not offering. "
     "Add those two pieces together and you get precisely what the big machine would have "
     "written on its own. Not close to it. It.",
     "THE WHOLE POINT", "The guesser changes the speed. Never the destination.",
     "which is why this is safe to switch on")

stmt("B08", "DOUBT",
     "Now, you should not believe that just because I said it. So the notebook does something "
     "I liked a lot. It builds a deliberately terrible guesser \u2014 one that spreads its guesses far "
     "too thinly and writes noticeably worse than the big machine does \u2014 "
     "and puts that in charge of the guessing.",
     "SO TEST IT PROPERLY", "Hand the job to the worst guesser you can build.",
     "if the rule works, even this cannot change the writing")

add("B09", "PROOF",
    "And to judge it you need to know what close even means, because two batches of writing from "
    "the very same machine are never identical either. So that is the yardstick: the top row is the "
    "big machine measured against itself, a second helping of its own writing. "
    "That is as close as anything can get. "
    "The bad guesser writing on its own is the bottom row, and you can see it is nowhere near. "
    "The middle row is that same bad guesser used inside the trick.",
    "KidBadGuesserProof",
    {"rows": [
        {"label": "the big one measured against itself",
         "words": f"{NOISE['words']:.3f}", "wordsN": NOISE["words"],
         "length": f"{NOISE['length']:.3f}", "first": f"{NOISE['first']:.3f}",
         "hero": False, "floor": True, "delay": 15},
        {"label": "the trick, using the terrible guesser",
         "words": f"{SPEC['words']:.3f}", "wordsN": SPEC["words"],
         "length": f"{SPEC['length']:.3f}", "first": f"{SPEC['first']:.3f}",
         "hero": True, "floor": False, "delay": 430},
        {"label": "the terrible guesser writing on its own",
         "words": f"{BADONLY['words']:.3f}", "wordsN": BADONLY["words"],
         "length": f"{BADONLY['length']:.3f}", "first": f"{BADONLY['first']:.3f}",
         "hero": False, "floor": False, "delay": 230}]},
    "stagger")

stmt("B10", "VERDICT1",
     f"The middle row is {SPEC['words']}. The yardstick is {NOISE['words']}. "
     "The trick using the worst guesser available is as close to the big machine's writing "
     f"as the big machine is to itself. The same guesser, left to write alone, is {BADONLY['words']} \u2014 "
     "six times further away, with visibly different lengths and different opening words. "
     "A bad guesser makes it slower. It does not make it different.",
     "SLOWER, NEVER DIFFERENT", f"{SPEC['words']} against a yardstick of {NOISE['words']}.",
     "every one of that guesser's habits got corrected away")

add("B11", "SPEED",
    "So if correctness is settled, the only question left is speed, and that comes down to one number: "
    "how often a guess gets kept. "
    f"The small trained guesser gets kept {int(A_GOOD['alpha'] * 100)} times out of a hundred, "
    f"and climbs to {A_GOOD['vals'][-1]} words per walk. "
    f"The terrible one is kept only {int(A_BAD['alpha'] * 100)} times out of a hundred, "
    f"and flattens out below {A_BAD['vals'][-1] + 0.3:.0f} no matter how many guesses you let it make.",
    "KidSpeedBoard",
    {"ks": A_GOOD["ks"],
     "series": [
         {"label": "a small trained guesser", "alpha": f"{int(A_GOOD['alpha'] * 100)}%",
          "vals": A_GOOD["vals"], "hero": True},
         {"label": "a plain word-pair table", "alpha": f"{int(A_BIGRAM['alpha'] * 100)}%",
          "vals": A_BIGRAM["vals"], "hero": False},
         {"label": "the terrible guesser", "alpha": f"{int(A_BAD['alpha'] * 100)}%",
          "vals": A_BAD["vals"], "hero": False}],
     "maxVal": 6},
    "stagger")

stmt("B12", "DIMINISH",
     "And look at how the lines bend over. Guess after guess, each one helps a little less. "
     "That is because a guess only counts if every guess in front of it was kept first \u2014 "
     "but you pay for making it either way. "
     "So the answer is almost never more guesses. It is a better guesser.",
     "WHY MORE STOPS HELPING", "A late guess needs every earlier one to survive.",
     "and you pay for it whether it survives or not")

stmt("B13", "GREEDY",
     "One last check, and it is my favourite because you can see it rather than take it on trust. "
     "Make the machine always pick its single best word, so there is no randomness left anywhere. "
     f"On its own it takes {G_CALLS} walks to write the sentence. With the guesser it takes {G_SPEC}. "
     "And the sentence that comes out is the same sentence. Word for word, both times.",
     "THE SAME SENTENCE, IN HALF THE WALKS", f"{G_CALLS} walks becomes {G_SPEC}.",
     "nothing about the writing changed, only the waiting")

add("B14", "VERDICT",
    "So here is the whole thing on one card. A big machine that is slow for a reason that has "
    "nothing to do with being clever, a small one that guesses ahead, and a rule that quietly "
    "repairs every mistake the guesser makes. "
    "The thing I want you to keep is not the speed. It is that somebody proved it changes nothing, "
    "and then went looking for the worst case on purpose instead of waiting for it to turn up.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "Guessing what comes next",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The problem: one word at a time, and each word needs the machine to read all {T_PARAMS:,} of its numbers again.",
         "The idea: a small guesser writes the next few words; the big one checks them all in a single pass.",
         f"One round: {R_MIX['n_ok']} guesses kept, the rest thrown out, and the big one writes \u201c{R_MIX['extra']}\u201d \u2014 {R_MIX['kept']} words from one pass.",
         "The rule: keep a guess as often as the big one would have said it anyway; otherwise draw from what is left over.",
         f"The proof: with a deliberately terrible guesser the output sits {SPEC['words']} from the target's own writing. Two honest batches sit {NOISE['words']} apart.",
         f"That same guesser alone: {BADONLY['words']} away \u2014 different words, different lengths, different openings. The rule corrected all of it.",
         f"The speed: kept {int(A_GOOD['alpha'] * 100)}% of the time, {A_GOOD['vals'][-1]} words per pass. Greedy writing: {G_CALLS} passes became {G_SPEC}, same sentence."]},
    "stagger")

add("B15", "YOURTURN",
    "Your turn, and it is about the shape of the argument rather than the machine. "
    "Somebody claimed this changes nothing, and then went and built the worst guesser they could "
    "to try to break their own claim. That is the move. "
    "Next time you are sure of something, do not go looking for the case that proves you right. "
    "Go and build the one most likely to prove you wrong, and see if it does.",
    "ClaudeComposerAsk",
    {"greeting": "Go and break your own claim.", "topic": "BUILD THE WORST CASE YOURSELF",
     "segment": "Your turn",
     "command": "What is the worst case for the thing I just claimed? Build that, not the easy one.",
     "runningText": "the move worth copying…",
     "folderLabel": "@HumanitariansAI",
     "output": ["claim it changes nothing",
                "build the worst guesser you can",
                "measure, and report what you find"]},
    "type-on")

add("B16", "OUTRO",
    "Guessing what comes next. If you like a trick whose whole point is that nothing about the "
    "answer changes, subscribe. Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "Guessing What Comes Next", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "Guessing What Comes Next",
        "slug": "hai-guessing-what-comes-next",
        "topic": "GUESSING WHAT COMES NEXT",
        "register": "Teardown",
        "audience": "HAI",
        "brand": "claude",
        "voice": "HumanitariansAI",
        "engine": "kokoro",
        "palette": "claude",
        "style_preset": "claude",
        "ground": "#FAF9F5",
        "voice_kokoro": "af_bella",
        "channel": "humanitarians-ai",
        "handle": "@HumanitariansAI",
        "note": ("KID-FRIENDLY explainer of a from-scratch speculative decoding notebook. "
                 "TEACHES — the notebook proves the output distribution is unchanged by running "
                 "the algorithm with a DELIBERATELY BAD draft and comparing against a noise floor "
                 "of the target measured against itself. 10 assertions, eight of which encode the "
                 "argument; one asserts the greedy outputs are byte-identical. The leftover-rule "
                 "scene is explicitly labelled as drawn to explain the rule, not measured. "
                 "Cast: the Grader is the big machine, Robo is the guesser. "
                 "NO INDIVIDUAL NAMED. Bella."),
        "tags": ["speculative decoding", "speculative sampling", "draft model",
                 "LLM inference", "acceptance rate", "exact sampling",
                 "explain like I'm ten", "kids", "Humanitarians AI"],
    },
    "beats": B,
}
OUT.write_text(json.dumps(sheet, indent=2, ensure_ascii=False), encoding="utf-8")

words = sum(len(b["narration_text"].split()) for b in B)
print(f"\nwrote {OUT}")
print(f"{len(B)} beats · {words} words · projected {words/WPS:.0f}s = {int(words/WPS)//60}m{int(words/WPS)%60:02d}s")
banned = ["chinmay", "chinmai", "chinme", "sawant", "savant"]
hits = [x for x in banned if x in json.dumps(sheet, ensure_ascii=False).lower()]
assert not hits, f"NAME CHECK FAILED: {hits}"
print("NAME CHECK: CLEAN")
print("animated scenes:", sum(1 for b in B if b["shot"]["remotion"]["pattern"].startswith("Kid")), "of", len(B))
