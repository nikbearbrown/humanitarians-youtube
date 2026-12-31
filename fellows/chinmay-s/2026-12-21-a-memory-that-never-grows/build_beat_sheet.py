#!/usr/bin/env python3
"""Author beat_sheet.json for hai-a-memory-that-never-grows — kid-friendly
state space model / Mamba cut.

Subject: a from-scratch SSM notebook. A linear time-invariant SSM (S4-style),
a selective SSM (Mamba-style) and a one-layer causal attention model, all in
NumPy, raced on the selective-copying task. This reel TEACHES.

The spine is that a fixed-size memory only earns its keep if the model is
allowed to CHOOSE what goes into it:

  - Same state size, same task, same budget. The time-invariant model gets
    58.4% of sequences fully right. The selective one gets 98.7%.
  - The gate it learned is visible and nobody wrote it: average step size
    0.503 on a token that matters against 0.056 on a blank.
  - The payoff at length: a million tokens needs 15,625 MB of cache per layer
    for attention, against a 0.25 MB state that never moves.

And the caveat the reel refuses to leave out: the attention baseline here is
ONE layer and ONE head, which is why it trails — not evidence that SSMs beat
Transformers in general. The notebook says so and so does the reel.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\sssss\state_space_models_mamba_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidOneSuitcase", "KidCopyTask", "KidGateOnBlanks",
         "KidThreeMemories", "KidMemoryCurve", "ClaudeVerdictArtifact"}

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


# ── the scoreboard ────────────────────────────────────────────────────────
MODELS = {}
for m in re.finditer(r"^(LTI SSM \(S4-style\)|selective SSM \(Mamba-style\)|attention)\s+"
                     r"([\d.]+)%\s+([\d.]+)%\s+([\d,]+)\s*$", ALL, re.M):
    MODELS[m.group(1)] = {
        "token": float(m.group(2)), "seq": float(m.group(3)),
        "params": int(m.group(4).replace(",", "")),
    }
assert len(MODELS) == 3, MODELS
LTI = MODELS["LTI SSM (S4-style)"]
SEL = MODELS["selective SSM (Mamba-style)"]
ATT = MODELS["attention"]

# ── the learned gate ──────────────────────────────────────────────────────
D_DATA = one(r"^data token\s+([\d.]+)", "delta on data", float)
D_BLANK = one(r"^blank \(before marker\)\s+([\d.]+)", "delta on blank", float)
D_MARK = one(r"^marker\s+([\d.]+)", "delta on marker", float)

# ── one worked example of the task ────────────────────────────────────────
EX = re.search(r"^input:\s+(.+?)\s{2,}target:\s+(.+)$", ALL, re.M)
assert EX, "could not parse a worked example"
STRIP = EX.group(1).split()
ANSWER = EX.group(2).split()

# ── the memory curve ──────────────────────────────────────────────────────
MEM = []
for m in re.finditer(r"^at\s+([\d,]+) tokens: KV cache\s+([\d.]+) MB per layer "
                     r"vs SSM state ([\d.]+) MB", ALL, re.M):
    MEM.append((int(m.group(1).replace(",", "")), float(m.group(2)), float(m.group(3))))
assert len(MEM) >= 2, MEM
SHORT_N, SHORT_KV, SHORT_SSM = MEM[0]
LONG_N, LONG_KV, LONG_SSM = MEM[-1]

# ── the baseline's own handicap, read from the notebook's code ───────────
ATT_LAYERS = 1 if SRC.count("class TinyAttention") == 1 and "self.Wq, self.Wk, self.Wv" in SRC else 0
assert ATT_LAYERS == 1, "expected the single-layer, single-head attention baseline"

# ── assertions that encode the ARGUMENT, not just the values ─────────────
assert SEL["seq"] > LTI["seq"] * 1.5, (LTI["seq"], SEL["seq"])    # choosing beats not choosing
assert abs(SEL["params"] - LTI["params"]) / LTI["params"] < 0.15  # ...at about the same size
assert SEL["seq"] > ATT["seq"], (ATT["seq"], SEL["seq"])          # it beats the baseline here
assert ATT["params"] > SEL["params"], (ATT["params"], SEL["params"])   # while being the biggest
assert D_DATA > 8 * D_BLANK, (D_DATA, D_BLANK)                    # the gate really is a gate
assert D_MARK > 8 * D_BLANK, (D_MARK, D_BLANK)                    # and the marker counts as content
assert LONG_SSM == SHORT_SSM, (SHORT_SSM, LONG_SSM)               # THE CLAIM: the box never grows
assert LONG_KV > 200 * SHORT_KV, (SHORT_KV, LONG_KV)              # while the pile does
assert len(ANSWER) < len(STRIP) / 3, (STRIP, ANSWER)              # mostly blanks, as designed

RATIO = round(D_DATA / D_BLANK)
print(f"[nb] LTI {LTI} \n[nb] SEL {SEL} \n[nb] ATT {ATT}")
print(f"[nb] delta: data {D_DATA} · marker {D_MARK} · blank {D_BLANK}  ({RATIO}x)")
print(f"[nb] example {' '.join(STRIP)} -> {' '.join(ANSWER)}")
for n, kv, ss in MEM:
    print(f"[nb] {n:>9,} tokens: KV {kv} MB vs state {ss} MB")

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
    "Most machines that read remember by keeping everything. This is Humanitarians AI. "
    "Today, one that remembers by keeping almost nothing, on purpose, "
    "and the one small decision that makes that work instead of being a disaster.",
    "ClaudeComposerAsk",
    {"greeting": "Remember less, on purpose.", "topic": "A MEMORY THAT NEVER GROWS",
     "segment": "A Memory That Never Grows",
     "command": ("Explain state space models and Mamba for children. Show me the one box that "
                 "never gets bigger, what it costs, and what the model had to learn to make "
                 "it work."),
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["one box, the same size forever",
                "it has to choose what goes in",
                "and you can see the choice it learned"]},
    "type-on")

add("B01", "TWO",
    "Two ways to remember a story you are reading. "
    "The first is to keep every page you have read, so you can look anything up exactly. "
    "That never forgets, and it is what most of these machines do. "
    "The problem is that it gets heavier the longer you read, and the looking up gets slower too. "
    "The second way is one box that never gets any bigger. "
    "After one page or a million pages, the same box. "
    "Everything you want to remember has to be squeezed into it, and anything you do not put in "
    "is gone for good.",
    "KidOneSuitcase", {"eyebrow": "TWO WAYS TO REMEMBER"}, "illustrate")

add("B02", "GAME",
    "To find out whether a box like that can actually work, you need a game that is hard for it. "
    "Here is the one the notebook uses. "
    "A long row of mostly nothing, with four things hidden in it, and a line at the end. "
    "After the line you have to say the four things back, in the right order. "
    "And the four move every time. They are never in the same places twice. "
    "So there is no slot you can learn to watch. "
    "You have to work out, as you read, that this one matters and these do not.",
    "KidCopyTask",
    {"eyebrow": "THE GAME", "strip": STRIP, "answer": ANSWER},
    "stagger")

stmt("B03", "DUMB",
     "Now the first kind of box treats every single thing it reads exactly the same way. "
     "Same squeeze, same amount of forgetting, every time, whatever just arrived. "
     "That sounds fair, and it is hopeless here. "
     "Four things that matter and twelve helpings of nothing, all stirred into the box "
     "with identical force. By the end it is a smudge.",
     "EVERY WORD TREATED THE SAME", "Blanks and answers stirred in with identical force.",
     "fairness is exactly the wrong instinct here")

add("B04", "GATE",
    "So the change is to let it decide. "
    "For each thing it reads, the machine first works out a number: how hard do I write this one in? "
    "A big number means forget what you had and write this down properly. "
    "A tiny number means leave the box alone, this is nothing. "
    "And when you train it and then go and look at the numbers it chose, they are not subtle. "
    f"On something that matters, {D_DATA}. On a blank, {D_BLANK}. "
    f"About {RATIO} times smaller. "
    "Nobody wrote that rule. Nobody told it blanks were blanks. "
    "It worked that out because the box is too small to hold everything, "
    "and skipping the nothing is the only way the answer fits.",
    "KidGateOnBlanks",
    {"eyebrow": "WHAT IT LEARNED TO IGNORE", "strip": STRIP,
     "dataDelta": f"{D_DATA}", "blankDelta": f"{D_BLANK}", "ratio": f"{RATIO}"},
    "illustrate")

add("B05", "SCORE",
    "And it shows up in the score. "
    f"The one that treats everything the same gets all four right in {LTI['seq']} percent of goes. "
    f"The one that chooses gets {SEL['seq']}. "
    "Same size box. Near enough the same number of parts. The only difference is being allowed to pick. "
    f"The keep-every-page machine is in there too, at {ATT['seq']} percent, "
    "and I need to be straight with you about that number, because it is easy to misread. "
    "That one is deliberately tiny, a single layer with a single way of looking back. "
    "A real one would do better here. "
    "This chart is not a machine beating a Transformer. It is a small box beating a smaller box.",
    "KidThreeMemories",
    {"eyebrow": "THREE MEMORIES, ONE GAME",
     "rows": [
         {"name": "one box, everything treated the same", "blurb": "the time-invariant kind",
          "tokenAcc": f"{LTI['token']}%", "seqAcc": f"{LTI['seq']}%", "seqPct": LTI["seq"],
          "delay": 70, "lit": False},
         {"name": "one box, and it chooses", "blurb": "the selective kind",
          "tokenAcc": f"{SEL['token']}%", "seqAcc": f"{SEL['seq']}%", "seqPct": SEL["seq"],
          "delay": 200, "lit": True},
         {"name": "keep every page", "blurb": "one layer, one head \u2014 a deliberately small baseline",
          "tokenAcc": f"{ATT['token']}%", "seqAcc": f"{ATT['seq']}%", "seqPct": ATT["seq"],
          "delay": 330, "lit": False},
     ],
     "caveat": ("the keep-every-page row is a one-layer, one-head baseline. "
                "on tasks needing exact lookup far back, it is usually the other way round.")},
    "stagger")

add("B06", "LENGTH",
    "So why bother with the small box at all, if keeping everything never forgets? "
    "Because of what happens when the story gets long. "
    f"At four thousand words, keeping every page costs about {SHORT_KV} megabytes for one layer. "
    "Not terrible. "
    f"At a million words it is {LONG_KV:,.0f} megabytes. For one layer. For one reader. "
    f"And the box, the whole time, start to finish, is {LONG_SSM} megabytes. "
    "It does not move. That column is flat, and the flatness is the entire argument.",
    "KidMemoryCurve",
    {"eyebrow": "AT A MILLION WORDS",
     "rows": [{"tokens": f"{n:,}", "kv": f"{kv:,.0f} MB",
               "kvBar": kv / LONG_KV, "ssm": f"{ss} MB", "delay": 60 + i * 150}
              for i, (n, kv, ss) in enumerate(MEM)],
     "footer": "one layer, one reader \u2014 a real model stacks dozens of these"},
    "stagger")

stmt("B07", "COST",
     "And the cost is real, so let us say it plainly. "
     "A box that never grows is a box that has to throw things away. "
     "If you need the exact phone number somebody mentioned fifty thousand words ago, "
     "the machine that kept every page will find it and the box probably will not. "
     "Which is why the strongest designs now do both: "
     "mostly boxes, because they are cheap, with a few keep-every-page layers mixed in "
     "for when you genuinely need to look something up.",
     "WHAT THE BOX CANNOT DO", "A fixed memory forgets. That is not a bug you can patch out.",
     "so the good designs use both, on purpose")

add("B08", "VERDICT",
    "The whole thing on one card. "
    "A memory that stays the same size however long the story is, "
    "which only works because the machine learned to ignore almost everything. "
    "And the bit I would keep is the caveat: "
    "the notebook had a result that flattered its own subject, and went out of its way to explain "
    "why you should not read it that way.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "A memory that never grows",
     "artifactHeading": "What happened",
     "artifactLines": [
         "The idea: instead of keeping every page, keep one box. Same size after one page or a million.",
         f"The game: four things hidden in a row of mostly nothing, in different places every time.",
         f"Treating every word the same: {LTI['seq']}% of rows fully right.",
         f"Letting it choose what to write in: {SEL['seq']}%. Same box, about the same number of parts.",
         f"The gate it learned, unprompted: {D_DATA} on a word that matters, {D_BLANK} on a blank \u2014 {RATIO}x smaller.",
         f"Why it is worth it: at {LONG_N:,} words, keeping every page costs {LONG_KV:,.0f} MB per layer. The box is {LONG_SSM} MB.",
         f"The caveat the notebook prints itself: the {ATT['seq']}% baseline is one layer and one head. This is not SSMs beating Transformers."]},
    "stagger")

add("B09", "YOURTURN",
    "Your turn. The notebook got a chart where its own subject came out on top, "
    "and then wrote a paragraph telling you not to over-read it, "
    "naming exactly how it had handicapped the competition. "
    "Nobody makes you do that. "
    "So next time something of yours wins a comparison, write the sentence explaining who you "
    "compared it against, and how small you made them.",
    "ClaudeComposerAsk",
    {"greeting": "Name the handicap you gave the loser.", "topic": "SAY WHO YOU BEAT",
     "segment": "Your turn",
     "command": "My thing won. What did I compare it to, and was that a fair version of it?",
     "runningText": "the move worth copying…",
     "folderLabel": "@HumanitariansAI",
     "output": ["describe the baseline honestly",
                "say what it was not allowed to do",
                "then let the number mean what it means"]},
    "type-on")

add("B10", "OUTRO",
    "A memory that never grows. If you like a win that comes with its own small print, subscribe. "
    "Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "A Memory That Never Grows", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "A Memory That Never Grows",
        "slug": "hai-a-memory-that-never-grows",
        "built": "2026-12-21",
        "brand": "claude",
        "ground": "#FAF9F5",
        "voice_kokoro": "af_bella",
        "channel": "humanitarians-ai",
        "handle": "@HumanitariansAI",
        "note": ("KID-FRIENDLY explainer of a from-scratch state space model / Mamba notebook. "
                 "TEACHES \u2014 the spine is that a fixed-size memory only works if the model "
                 "may CHOOSE what enters it (58.4% -> 98.7% of sequences at the same state size), "
                 "and that the learned gate is visible and unprompted (0.503 on content against "
                 "0.056 on blanks). The attention baseline is one layer and one head, and the "
                 "reel says so on screen and in narration rather than letting the chart imply "
                 "SSMs beat Transformers. 9 assertions, seven of which encode the argument. "
                 "NO INDIVIDUAL NAMED. Bella."),
        "tags": ["state space models", "Mamba", "S4", "selective SSM", "long context",
                 "KV cache", "recurrence", "attention",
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
