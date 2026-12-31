#!/usr/bin/env python3
"""Author beat_sheet.json for hai-more-ideas-than-room — kid-friendly
superposition and sparse-autoencoder cut.

Subject: a from-scratch reproduction of Toy Models of Superposition plus a
sparse autoencoder trained on the toy model's own activations. Twenty
features, five hidden dimensions, and a sparsity dial. This reel TEACHES.

The spine is three findings, the last of which is uncomfortable:

  1. The SAME architecture keeps 5 features when every feature is always on,
     and all 20 when each is on 1% of the time. Nothing changed but the data.
  2. From the inside that looks like nonsense: each of the 5 slots responds
     to 10-14 unrelated things. The features are real and cleanly stored as
     directions; they just do not line up with the slots.
  3. A sparse autoencoder recovers all 20 — but the sweep shows the setting
     that RECONSTRUCTS BEST is not the setting that finds the true features.
     At the smallest penalty it leaves 0.1% unexplained and recovers 30%. At
     the penalty that recovers 100%, 14.5% goes unexplained. Faithful and
     interpretable pull in different directions, and the reel leads with that
     rather than with the 100%.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\sssss\superposition_sparse_autoencoders_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidShelfOfFive", "KidSparsityDial", "KidMessyNeuron",
         "KidUntangler", "KidTidyVsTrue", "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])
SRC = "\n".join("".join(c.get("source", [])) for c in nb["cells"])


def one(pattern, name, cast=str, hay=None):
    m = re.search(pattern, hay if hay is not None else ALL, re.M)
    assert m, f"could not parse {name}"
    return cast(m.group(1).replace(",", ""))


N_FEAT = one(r"^N_FEAT, M_DIM = (\d+), \d+", "n features", int, SRC)
M_DIM = one(r"^N_FEAT, M_DIM = \d+, (\d+)", "n dims", int, SRC)

# ── the sparsity sweep: how many features survive ─────────────────────────
KEPT = []
for m in re.finditer(r"^\s+([\d.]+)\s+(\d+)%\s+(\d+)\s*$", ALL, re.M):
    KEPT.append((float(m.group(1)), int(m.group(2)), int(m.group(3))))
assert len(KEPT) == 5, KEPT
DENSE_ROW = KEPT[0]
SPARSE_ROW = KEPT[-1]

# ── polysemanticity: how many things drive each slot ──────────────────────
NEURONS = []
for m in re.finditer(r"^neuron (\d+) responds strongly to (\d+) features: \[([\d,\s]+)\]", ALL, re.M):
    NEURONS.append({"id": int(m.group(1)), "count": int(m.group(2)),
                    "feats": [int(x) for x in m.group(3).split(",")]})
assert len(NEURONS) == M_DIM, NEURONS

# ── the sparse autoencoder ────────────────────────────────────────────────
REPRESENTED = one(r"^the toy model represents (\d+) of \d+ features", "represented", int)
RECOVERED = one(r"^recovered \(cosine > 0\.9\) by an SAE direction: (\d+) of \d+", "recovered", int)
ACTIVE_PER = one(r"^average number of active SAE features per input: ([\d.]+)", "active/input", float)
DICT_SIZE = one(r"^average number of active SAE features per input: [\d.]+ \(out of (\d+)\)",
                "dictionary size", int)
TRUE_PER = one(r"^average number of truly active features per input: ([\d.]+)", "true/input", float)
CORR_MED = one(r"median ([\d.]+), min [\d.]+", "median correlation", float)
CORR_MIN = one(r"median [\d.]+, min ([\d.]+)", "min correlation", float)

# ── the penalty sweep: tidiness against truth ─────────────────────────────
SWEEP = []
for m in re.finditer(r"^lambda\s+([\d.]+) \| active features per input\s+([\d.]+) \| "
                     r"unexplained variance\s+([\d.]+)% \| features recovered\s+(\d+)%", ALL, re.M):
    SWEEP.append({"lam": float(m.group(1)), "drawers": float(m.group(2)),
                  "missed": float(m.group(3)), "found": int(m.group(4))})
assert len(SWEEP) >= 5, SWEEP
TIDIEST = min(SWEEP, key=lambda r: r["missed"])          # explains the most variance
TRUEST = max(SWEEP, key=lambda r: (r["found"], -r["missed"]))   # recovers the most features
WORST = max(SWEEP, key=lambda r: r["lam"])               # pushed too far

# ── assertions that encode the ARGUMENT, not just the values ─────────────
assert DENSE_ROW[2] == M_DIM, DENSE_ROW          # dense: it keeps exactly as many as it has room for
assert SPARSE_ROW[2] == N_FEAT, SPARSE_ROW       # sparse: ALL of them, in far fewer dimensions
assert SPARSE_ROW[2] > 3 * M_DIM, SPARSE_ROW     # that is genuine over-packing, not rounding
assert all(a[2] <= b[2] for a, b in zip(KEPT, KEPT[1:]))   # sparser never keeps fewer
assert all(n["count"] > 1 for n in NEURONS), NEURONS       # no slot means one thing
assert min(n["count"] for n in NEURONS) >= M_DIM * 2       # every slot is thoroughly mixed
assert RECOVERED == REPRESENTED == N_FEAT, (RECOVERED, REPRESENTED)
assert ACTIVE_PER < DICT_SIZE / 10, (ACTIVE_PER, DICT_SIZE)   # the dictionary really is sparse
assert CORR_MIN > 0.85, CORR_MIN
assert TIDIEST["found"] < TRUEST["found"] / 2, (TIDIEST, TRUEST)
#      ^ THE UNCOMFORTABLE ONE: the best reconstruction finds the fewest true features
assert TRUEST["missed"] > 10 * TIDIEST["missed"], (TIDIEST, TRUEST)
assert WORST["found"] <= TRUEST["found"], (WORST, TRUEST)     # and pushing further is worse again

print(f"[nb] {N_FEAT} features into {M_DIM} dimensions")
for s, act, kept in KEPT:
    print(f"[nb] active {act:3d}% -> keeps {kept:2d}")
for n in NEURONS:
    print(f"[nb] slot {n['id']}: {n['count']} things")
print(f"[nb] SAE recovered {RECOVERED}/{REPRESENTED}, {ACTIVE_PER} of {DICT_SIZE} drawers per input "
      f"(truly {TRUE_PER}), corr median {CORR_MED} min {CORR_MIN}")
for r in SWEEP:
    print(f"[nb] lambda {r['lam']:>6}: {r['drawers']:>5} drawers, {r['missed']:>5}% unexplained, "
          f"{r['found']:>3}% found")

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
    "If you open up one of these machines and look at one little part of it, "
    "it almost never means one clean thing. This is Humanitarians AI. "
    "The same part lights up for poems, and for computer errors, and for one particular language. "
    "Today, why that happens on purpose, and how you pull the meanings back apart.",
    "ClaudeComposerAsk",
    {"greeting": "Why one part means six things.", "topic": "MORE IDEAS THAN ROOM",
     "segment": "More Ideas Than Room",
     "command": ("Explain superposition and sparse autoencoders for children. Show me why a "
                 "machine crams more ideas than it has room for, and what it costs to untangle "
                 "them again."),
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["more things to say than slots to say them with",
                "so it overlaps them, and that is the right move",
                "untangling them is a trade, not a solve"]},
    "type-on")

add("B01", "SQUEEZE",
    f"Here is the toy. {N_FEAT} different things the machine might need to notice, "
    f"and only {M_DIM} slots to keep them in. "
    "You can see the problem. There is no neat way to do that. "
    f"Four things have to share each slot, at least. "
    "So the question is not whether it makes a mess. "
    "It is what kind of mess is the clever one.",
    "KidShelfOfFive",
    {"eyebrow": "TWENTY THINGS, FIVE SLOTS", "nFeat": N_FEAT, "nDim": M_DIM},
    "illustrate")

add("B02", "DIAL",
    "And the answer turns out to depend on something that has nothing to do with the machine at all. "
    "It depends on how often those things actually come up. "
    "Train it where all twenty are needed at once, every single time, "
    f"and it keeps exactly {DENSE_ROW[2]}. The five most important ones, one per slot, clean and tidy, "
    "and it throws the other fifteen straight in the bin. "
    f"Now train the very same machine where each thing is only needed {SPARSE_ROW[1]} percent of the time. "
    f"It keeps all {SPARSE_ROW[2]}. "
    "Nothing about the machine changed. Not one part. Only how often things came up. "
    "And in between, the count climbs: ten, then fourteen, then sixteen.",
    "KidSparsityDial",
    {"eyebrow": "ONLY THE DATA CHANGED", "nDim": M_DIM, "nFeat": N_FEAT,
     "rows": [{"active": f"{act}%", "kept": kept, "delay": 60 + i * 110}
              for i, (s, act, kept) in enumerate(KEPT)]},
    "stagger")

stmt("B03", "WHY",
     "And the reason is a gamble, which is the bit I find genuinely lovely. "
     "If two things share a slot, they trip over each other whenever both turn up at once. "
     "But if each one only turns up rarely, then both turning up together is rarer still. "
     "So the machine takes the bet. "
     "It accepts a small mess, occasionally, in exchange for being able to notice "
     "far more things than it has room for. "
     "That is not a flaw in the machine. It is the best available move.",
     "A BET ON THINGS BEING RARE", "A collision you almost never have beats a thing you can never say.",
     "and the real world is full of rare things")

add("B04", "MESSY",
    "But look at what that does to anyone trying to understand it from the inside. "
    f"Here are the {M_DIM} slots of the crammed one, and what sets each one going. "
    f"This slot answers to {NEURONS[0]['count']} different things. "
    f"This one, {NEURONS[1]['count']}. "
    f"This one, {NEURONS[2]['count']}. "
    "None of them is about anything. "
    "If you went in and tried to give these slots names, you would fail, "
    "and you would be right to fail, because there is no name. "
    "The things it knows are really in there. They are just smeared across all the slots at once, "
    "and not one slot is holding a whole one.",
    "KidMessyNeuron",
    {"eyebrow": "SO WHAT IS ONE SLOT FOR?", "nFeat": N_FEAT,
     "neurons": [{"id": f"slot {n['id']}", "count": n["count"], "feats": n["feats"],
                  "delay": 60 + i * 95} for i, n in enumerate(NEURONS)]},
    "stagger")

add("B05", "UNTANGLE",
    "So here is how you get them back, and the trick is counter-intuitive. "
    f"You build something with far more drawers than the machine had slots. "
    f"{DICT_SIZE} drawers for {M_DIM} slots. "
    "Then you ask it to explain what the machine was doing, with two rules. "
    "Rule one: whatever you say has to add back up to what was really in there. "
    "Rule two, and this is the important one: you get charged for every drawer you open. "
    "So the laziest honest explanation wins. "
    f"And when you do that, it finds all {RECOVERED} of the hidden things, "
    f"each one pointing almost exactly the right way. "
    f"It opens about {ACTIVE_PER} drawers per input, "
    f"when the truth was about {TRUE_PER}.",
    "KidUntangler",
    {"eyebrow": "PULLING THEM BACK APART", "nDim": M_DIM, "dictSize": DICT_SIZE,
     "recovered": f"{RECOVERED}", "total": f"{N_FEAT}",
     "activePer": f"{ACTIVE_PER}", "truePer": f"{TRUE_PER}"},
    "illustrate")

add("B06", "TRADE",
    "Except that number, all twenty, is only true at one setting of that charge. "
    "And this is the part the notebook puts a whole table on, so I will too. "
    f"Charge almost nothing per drawer, and it rebuilds the machine beautifully. "
    f"Only {TIDIEST['missed']} percent of what was going on is left unexplained. "
    f"It also finds {TIDIEST['found']} percent of the real things. Thirty. "
    "It explains everything and understands nothing. "
    f"Turn the charge up to {TRUEST['lam']}, and now it finds every single one. "
    f"But {TRUEST['missed']} percent of what the machine was doing goes unexplained. "
    f"Push further, to {WORST['lam']}, and it starts switching off things it needed. "
    f"Nearly half of it unexplained, and the count drops again. "
    "So the version that copies best is not the version that understands best. "
    "Those are two different settings, and you have to pick.",
    "KidTidyVsTrue",
    {"eyebrow": "THE UNCOMFORTABLE BIT",
     "rows": [{"lam": f"{r['lam']}", "drawers": f"{r['drawers']}",
               "missed": f"{r['missed']}%", "missedBar": min(1.0, r["missed"] / 50),
               "found": f"{r['found']}%", "foundBar": r["found"] / 100,
               "delay": 40 + i * 80, "best": r["lam"] == TRUEST["lam"]}
              for i, r in enumerate(SWEEP)]},
    "stagger")

stmt("B07", "REAL",
     "And in a real machine you cannot draw that right-hand column at all, "
     "because nobody knows what the true things are. That is the whole reason you are looking. "
     "So researchers do the only thing left. "
     "They look at what makes each drawer open, and ask whether it makes sense to a person. "
     "Then they turn a drawer up by hand and check the machine changes the way they predicted. "
     "That is how somebody found a part of a very large machine that was about one particular "
     "bridge, and turned it up until it would not stop talking about the bridge.",
     "NO ANSWER KEY IN A REAL MACHINE", "You cannot score your untangling. You can only test it.",
     "turn a drawer up and see if the machine does what you said it would")

add("B08", "VERDICT",
    "On one card, then. "
    "Too many things and not enough slots, so it overlaps them and bets they will not all turn up "
    "at once. That makes every slot meaningless and every idea findable anyway. "
    "And the way back is real, but it is a dial, not a solution. "
    "The thing worth keeping: somebody had a result that said a hundred percent, "
    "and spent the next paragraph explaining which setting it was true at, and what it cost there.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "More ideas than room",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The squeeze: {N_FEAT} things to notice, {M_DIM} slots to notice them with.",
         f"When everything is needed at once it keeps {DENSE_ROW[2]} \u2014 one per slot \u2014 and bins the rest.",
         f"When each thing is needed {SPARSE_ROW[1]}% of the time it keeps all {SPARSE_ROW[2]}. Same machine; only the data changed.",
         f"The cost: each slot now answers to {min(n['count'] for n in NEURONS)}\u2013{max(n['count'] for n in NEURONS)} unrelated things. No slot means anything.",
         f"The way back: {DICT_SIZE} drawers for {M_DIM} slots, and a charge per drawer opened. All {RECOVERED} found, {ACTIVE_PER} drawers per input.",
         f"The trade: the cheapest charge leaves {TIDIEST['missed']}% unexplained and finds {TIDIEST['found']}% of the true things.",
         f"The charge that finds them all leaves {TRUEST['missed']}% unexplained. Best copy and best understanding are different settings."]},
    "stagger")

add("B09", "YOURTURN",
    "Your turn. There was a headline number here, a hundred percent, and it was true. "
    "It was also true at exactly one setting, and at that setting something else got noticeably "
    "worse. Whoever wrote this printed both. "
    "So when you report your best number, go and find the dial you turned to get it, "
    "and say what went down while that went up. There is always one.",
    "ClaudeComposerAsk",
    {"greeting": "Which dial did you turn?", "topic": "REPORT THE WHOLE CURVE",
     "segment": "Your turn",
     "command": "My best number came from one setting. What got worse at that setting?",
     "runningText": "the move worth copying…",
     "folderLabel": "@HumanitariansAI",
     "output": ["sweep the dial, do not pick one spot",
                "print the column that disagrees",
                "then say which setting you would actually ship"]},
    "type-on")

add("B10", "OUTRO",
    "More ideas than room. If you like a hundred percent that comes with the price tag attached, "
    "subscribe. Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "More Ideas Than Room", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "More Ideas Than Room",
        "slug": "hai-more-ideas-than-room",
        "built": "2026-12-23",
        "brand": "claude",
        "ground": "#FAF9F5",
        "voice_kokoro": "af_bella",
        "channel": "humanitarians-ai",
        "handle": "@HumanitariansAI",
        "note": ("KID-FRIENDLY explainer of a from-scratch Toy Models of Superposition plus "
                 "sparse autoencoder notebook. TEACHES \u2014 the spine is that the same "
                 "architecture keeps 5 features when they are dense and all 20 when they are "
                 "sparse (only the data changed), that every slot then answers to 10\u201314 "
                 "unrelated things, and that the SAE which RECONSTRUCTS BEST is not the one "
                 "that finds the true features (0.1% unexplained / 30% found, against 14.5% "
                 "unexplained / 100% found). The reel leads with that trade rather than the "
                 "100%. 12 assertions, nine of which encode the argument. "
                 "NO INDIVIDUAL NAMED. Bella."),
        "tags": ["superposition", "sparse autoencoders", "interpretability",
                 "polysemanticity", "mechanistic interpretability", "dictionary learning",
                 "toy models", "explain like I'm ten", "kids", "Humanitarians AI"],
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
