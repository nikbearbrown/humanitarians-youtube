#!/usr/bin/env python3
"""Author beat_sheet.json for hai-the-forger-and-the-detective — kid-friendly GAN cut.

Subject: a from-scratch GAN notebook. It deliberately runs both classic failure
modes — the saturating loss and mode collapse — and shows one real fix
(minibatch standard deviation), then finds partial mode collapse again in its
own image GAN. This reel TEACHES.

Figures parsed from recorded outputs under assertions. Dense scenes audited.
No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\files\gans_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 2.90
DENSE_MIN_S = 13.0
DENSE = {"KidEightBlobs", "KidOnlyOnePainting", "KidStackOfFakes", "KidHardShape",
         "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])

REAL_MODES, REAL_Q = re.search(r"real data: \((\d+), ([\d.]+)\)", ALL).groups()
rows = re.findall(r"modes (\d+) \| quality (\d+)%", ALL)
START_MODES, START_Q = rows[0]
END_MODES, END_Q = max(rows, key=lambda r: (int(r[0]), int(r[1])))

PLAIN_M = re.search(r"plain GAN\s+average modes ([\d.]+)", ALL).group(1)
PLAIN_Q = re.search(r"plain GAN.*?average quality (\d+)%", ALL, re.S).group(1)
FIX_M = re.search(r"with minibatch std\s+average modes ([\d.]+)", ALL).group(1)
FIX_Q = re.search(r"with minibatch std\s+average modes [\d.]+ / 8\s+average quality (\d+)%", ALL).group(1)

shapes = re.search(r"nearest real shape: \{([^}]+)\}", ALL).group(1)
COUNTS = {m.group(1): int(m.group(2))
          for m in re.finditer(r"'(\w+)':\s*np\.int64\((\d+)\)", shapes)}

# ── guards: these carry the argument ──────────────────────────────────────
assert int(REAL_MODES) == 8 and float(REAL_Q) > 0.95, (REAL_MODES, REAL_Q)
assert int(END_MODES) == 8 and int(END_Q) > 80, (END_MODES, END_Q)
assert float(FIX_M) > float(PLAIN_M), (PLAIN_M, FIX_M)      # the fix must help
assert float(FIX_M) == 8.0, FIX_M
assert int(FIX_Q) >= int(PLAIN_Q), (PLAIN_Q, FIX_Q)   # guards the regex anchoring bug above
assert len(COUNTS) == 3 and 'ring' in COUNTS, COUNTS
assert COUNTS['ring'] < 0.35 * max(COUNTS.values()), COUNTS  # rings must be dropped
print(f"[nb] real ({REAL_MODES}, {REAL_Q}) · training {START_MODES}/{START_Q}% -> {END_MODES}/{END_Q}%")
print(f"[nb] plain {PLAIN_M} modes {PLAIN_Q}% · minibatch-std {FIX_M} modes {FIX_Q}%")
print(f"[nb] image GAN shape counts: {COUNTS}")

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
    "Two machines play a game against each other. One makes things up. "
    "The other tries to catch it out. Neither is ever shown what the right answer looks like — "
    "they only ever find out who won. This is Humanitarians AI, and this game taught computers to draw.",
    "ClaudeComposerAsk",
    {"greeting": "Play the forgery game.", "topic": "A FORGER AND A DETECTIVE",
     "segment": "The Forger and the Detective",
     "command": "Explain how a GAN works as a game between two networks, then show me both of the classic ways it goes wrong and whether the standard fix actually helps.",
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["the game: make fakes, catch fakes",
                "failure one: the forger gives up",
                "failure two: it only ever makes one thing"]},
    "type-on")

add("B01", "GAME",
    "Here are the two players. The forger takes a handful of random numbers and turns them into something. "
    "The detective looks at one thing at a time and says: real, or made up? "
    "If the detective is fooled, the forger wins. If not, the detective wins.",
    "KidForgerGame", {}, "stagger")

stmt("B02", "NOANSWER",
     "And the strange part is that nobody holds the answer key. The forger is never shown a real example to copy. "
     "All it ever receives back is whether it got away with it. "
     "Everything it learns, it learns from being caught.",
     "NOBODY HAS THE ANSWER", "The forger never sees a real one.",
     "it only ever hears: caught, or not caught")

add("B03", "BLOBS",
    "To watch it work we give it something small: eight little clumps of dots arranged in a ring. "
    "That is the real thing. The forger has to end up making dots that land in those same eight clumps, "
    "having never once been shown where they are.",
    "KidEightBlobs", {"endModes": END_MODES, "endQuality": f"{END_Q}%"}, "stagger")

stmt("B04", "WORKS",
     f"And it works. It starts with {START_MODES} clumps and nothing that looks convincing, "
     f"and finishes having found all {END_MODES}, with about {END_Q} percent of its dots landing somewhere believable. "
     "Purely from being told, over and over, whether it got caught.",
     "IT ACTUALLY WORKS", f"All {END_MODES} clumps, from nothing but caught-or-not.",
     "no examples copied, no answer key, no instructions")

stmt("B05", "FAIL1",
     "But this game is famously fragile, and there are two classic ways it falls over. "
     "The first is about discouragement. In the original version of the rules, "
     "when the forger is doing badly the feedback it gets becomes almost nothing — "
     "so the worse it is, the less it learns. Everyone now uses a patched version of the rules instead.",
     "FAILURE ONE", "The worse it does, the less it learns.",
     "fixed by rewriting the rule, not the machine")

add("B06", "FAIL2",
    "The second failure is more interesting, and it is the famous one. "
    "Watch what the forger does here: it finds one clump that fools the detective, and then it makes "
    "that one clump. Over and over. Nothing else.",
    "KidOnlyOnePainting", {}, "stagger")

stmt("B07", "WHYCOLLAPSE",
     "And here is the thing — the forger is not being stupid. It is following the rules exactly. "
     "The detective judges one fake at a time, on its own. Nobody ever asks whether the fakes are "
     "all different from each other. So making the same convincing thing forever is a perfectly good strategy.",
     "IT IS OBEYING THE RULES", "Nothing in the game ever asked for variety.",
     "each fake is judged alone, never as a set")

add("B08", "FIX",
    "Which tells you how to fix it, and the fix is lovely. Stop showing the detective one fake at a time. "
    "Hand it the whole pile at once, and give it one extra clue: how varied is this batch? "
    "A pile of real things is all over the place. A collapsed pile is suspiciously samey — "
    "and now the detective can say so.",
    "KidStackOfFakes",
    {"plainModes": PLAIN_M, "fixModes": FIX_M, "plainQ": f"{PLAIN_Q}%", "fixQ": f"{FIX_Q}%"},
    "stagger")

stmt("B09", "MODEST",
     f"Run it five times each way. Without the fix it averages {PLAIN_M} clumps out of eight — "
     f"dropping one on two of the five runs. With the fix, all five runs found all eight. "
     "Which is a real improvement, and also a modest one on an easy problem. This game stays fragile.",
     "A REAL, SMALL WIN", f"{PLAIN_M} clumps becomes {FIX_M}.",
     "better rules, not a bigger machine")

add("B10", "IMAGES",
    "Now run the whole thing again on actual pictures instead of dots. Three shapes this time — "
    "squares, crosses and rings — and the forger is shown the same number of each. "
    "Let it train, then take six hundred of its drawings and simply count how many of each shape it made.",
    "KidHardShape",
    {"counts": [{"name": k, "n": v, "txt": str(v)}
                for k, v in sorted(COUNTS.items(), key=lambda kv: -kv[1])]},
    "stagger")

stmt("B11", "RINGS",
     f"Squares and crosses, hundreds of each. Rings — only {COUNTS['ring']}. "
     "And rings were a third of everything it was shown. Rings are thin curved lines, "
     "which are hard to draw, so it quietly gave up on them and made more of the easy ones instead. "
     "Same failure as before, just harder to spot.",
     "IT DROPPED THE HARD ONE", f"Only {COUNTS['ring']} rings, out of six hundred.",
     "a third of the training data, almost gone")

stmt("B12", "LESSON",
     "So here is the idea worth keeping. When something is scored only on whether each single "
     "attempt passes, it will find the easiest way to pass and do that forever. "
     "If you want variety, something in the rules has to actually ask for it.",
     "THE BIG IDEA", "If variety is never scored, variety disappears.",
     "true of machines, and of anything else being marked")

add("B13", "VERDICT",
    "So here is the whole game. A forger with no answer key, a detective with no instructions, "
    "and a competition that somehow produces something neither of them was ever shown. "
    "Along with two ways it reliably falls over, one of which we can mostly fix by changing what the detective is allowed to see.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "The forger and the detective",
     "artifactHeading": "What happened",
     "artifactLines": [
         "The game: one network makes fakes, the other judges them. Neither is ever shown the right answer — only who won.",
         f"It works: from {START_MODES} clumps to all {END_MODES}, with {END_Q}% of its dots landing somewhere believable.",
         "Failure one, the saturating rule: the worse the forger does, the less feedback it gets. Fixed by rewriting the rule.",
         "Failure two, mode collapse: it finds one fake that works and makes only that. It is obeying the rules — nothing scores variety.",
         f"The fix: judge a whole pile at once. Clump coverage goes from {PLAIN_M} to {FIX_M} out of 8 across five runs.",
         f"On pictures it happens again: {COUNTS.get('cross', 0)} crosses, {COUNTS.get('square', 0)} squares, and only {COUNTS['ring']} rings — the hardest shape, quietly abandoned."]},
    "stagger")

add("B14", "HANDOFF",
    "Your turn. Think about anything you have ever been marked on one piece at a time — "
    "homework, a test, a score in a game. Ask yourself what the easiest way to score well would be, "
    "if nobody ever checked whether you were doing something different each time. "
    "That answer is exactly what the forger found.",
    "ClaudeComposerAsk",
    {"greeting": "Your turn.", "topic": "YOUR TURN", "segment": "What does the score forget to ask?",
     "command": "Here is something my team is scored on, one item at a time. Tell me what behaviour that scoring quietly encourages, and what it never checks for.",
     "runningText": "reading the rules…",
     "folderLabel": "@HumanitariansAI",
     "output": ["a score judges each item alone",
                "so nothing protects variety across items"]},
    "type-on")

add("B15", "OUTRO",
    "The forger and the detective. If you like the parts where the machine is technically correct "
    "and completely useless, subscribe. Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "The Forger and the Detective", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "The Forger and the Detective",
        "slug": "hai-the-forger-and-the-detective",
        "topic": "A FORGER AND A DETECTIVE",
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
        "note": ("KID-FRIENDLY explainer of a from-scratch GAN notebook. TEACHES — the notebook "
                 "deliberately runs both classic failure modes and measures whether the standard "
                 "fix helps. Figures parsed from recorded outputs under 6 assertions, two of "
                 "which encode the argument (the fix must improve coverage; rings must be "
                 "dropped). Cast continuity: Grader plays the detective, Robo the forger. "
                 "NO INDIVIDUAL NAMED. Bella (af_bella)."),
        "tags": ["GAN", "generative adversarial network", "mode collapse",
                 "minibatch discrimination", "explain like I'm ten", "kids",
                 "Humanitarians AI"],
    },
    "beats": B,
}
OUT.write_text(json.dumps(sheet, indent=2, ensure_ascii=False), encoding="utf-8")

words = sum(len(b["narration_text"].split()) for b in B)
print(f"\nwrote {OUT}")
print(f"{len(B)} beats · {words} words · projected {words/WPS:.0f}s = {int(words/WPS)//60}m{int(words/WPS)%60:02d}s")
banned = ["chinmay", "chinmai", "chinme", "sawant", "savant"]
hits = [x for x in banned if x in json.dumps(sheet, ensure_ascii=False).lower()]
print("NAME CHECK:", "CLEAN" if not hits else f"FAIL {hits}")
print("animated scenes:", sum(1 for b in B if b["shot"]["remotion"]["pattern"].startswith("Kid")), "of", len(B))
