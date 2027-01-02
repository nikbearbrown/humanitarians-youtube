#!/usr/bin/env python3
"""Author beat_sheet.json for hai-learning-by-falling-over — kid-friendly
reinforcement learning cut (REINFORCE, actor-critic, PPO).

Subject: a from-scratch RL notebook. CartPole built from its physics
equations, then three learning algorithms written in NumPy and raced over
three random seeds each. This reel TEACHES.

The spine is that the result is NOT the textbook ranking, and the notebook
says so in its own words rather than quietly reporting the win:

  - PPO is perfect on all three seeds.
  - REINFORCE, the oldest and simplest idea in the notebook, BEATS the
    actor-critic that is supposed to improve on it.
  - The actor-critic comes last — and the notebook names its own setup as the
    reason (a 3x larger learning rate handed to REINFORCE, one update per
    batch against PPO's six), not "advantages are a bad idea".

And underneath all of it: the spread across seeds. One run of REINFORCE says
500. Another says 314. A single run would have told a different story each
time, which is the actual lesson.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\sssss\reinforcement_learning_ppo_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidPoleOnHand", "KidThreeLearners", "KidSmallSteps",
         "KidUnfairRace", "KidRLBoard", "ClaudeVerdictArtifact"}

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


# ── the two reference policies ────────────────────────────────────────────
RAND = one(r"^random policy:\s+balances for\s+([\d.]+) steps", "random policy", float)
MAXS = one(r"max possible (\d+)", "max steps", int)
RULE = one(r"^hand-written rule:\s+balances for\s+([\d.]+) steps", "hand rule", float)

# ── the three learners, three seeds each ─────────────────────────────────
SCORES = {}
for m in re.finditer(r"^(\S+)\s+final score per seed: \[([\d,\s]+)\]", ALL, re.M):
    SCORES[m.group(1)] = [int(x) for x in m.group(2).split(",")]
assert set(SCORES) == {"reinforce", "actor-critic", "ppo"}, SCORES
assert all(len(v) == 3 for v in SCORES.values()), SCORES

BEST = one(r"^best PPO policy on 100 fresh episodes: ([\d.]+) steps", "best ppo", float)
PERFECT = one(r"^best PPO policy on .*, (\d+)% perfect", "best ppo perfect", int)

# ── the setup that made the race unfair (read from the notebook's own code) ─
LR_RE = one(r"Adam\(agent\.pi\.params\(\), ([\de.-]+) if method == \"reinforce\"",
            "reinforce lr", str, SRC)
LR_OTHER = one(r"Adam\(agent\.pi\.params\(\), [\de.-]+ if method == \"reinforce\" else ([\de.-]+)",
               "other lr", str, SRC)
PPO_EPOCHS = one(r"epochs = 1 if method == \"actor-critic\" else (\d+)", "ppo epochs", int, SRC)
CLIP_EPS = one(r"def ppo_loss\(lp_new, lp_old, adv, eps=([\d.]+)\)", "ppo clip", float, SRC)

mean = lambda v: sum(v) / len(v)

# ── assertions that encode the ARGUMENT, not just the values ─────────────
assert RULE == float(MAXS), (RULE, MAXS)                   # one sentence of advice is perfect
assert RAND < MAXS / 40, (RAND, MAXS)                      # random really is hopeless
assert all(s == MAXS for s in SCORES["ppo"]), SCORES["ppo"]        # PPO perfect on every seed
assert mean(SCORES["reinforce"]) > mean(SCORES["actor-critic"])    # THE UPSET: the old one wins
assert min(SCORES["actor-critic"]) < MAXS / 2, SCORES["actor-critic"]
assert max(SCORES["reinforce"]) - min(SCORES["reinforce"]) > 150   # seeds disagree wildly
assert float(LR_RE) > 2.5 * float(LR_OTHER), (LR_RE, LR_OTHER)     # the race was NOT fair
assert PPO_EPOCHS > 1, PPO_EPOCHS                                  # and PPO got more goes
assert PERFECT == 100, PERFECT

SPREAD = max(SCORES["reinforce"]) - min(SCORES["reinforce"])
CLIP_PCT = f"{int(CLIP_EPS * 100)}%"

print(f"[nb] random {RAND} · hand-written rule {RULE} · max {MAXS}")
for k in ("reinforce", "actor-critic", "ppo"):
    print(f"[nb] {k:13s} {SCORES[k]}  mean {mean(SCORES[k]):.0f}")
print(f"[nb] best PPO {BEST} steps, {PERFECT}% perfect")
print(f"[nb] lr: reinforce {LR_RE} vs others {LR_OTHER} · ppo epochs {PPO_EPOCHS} · clip {CLIP_EPS}")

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
    "Nobody can tell you the right move. They can only tell you, much later, whether it went well. "
    "This is Humanitarians AI. "
    "That is the whole problem with learning to balance something, and it is also how the machines "
    "that write answers get taught to be good at it.",
    "ClaudeComposerAsk",
    {"greeting": "Learn with nobody to copy.", "topic": "LEARNING BY FALLING OVER",
     "segment": "Learning by Falling Over",
     "command": ("Explain reinforcement learning for children. Race three ways of learning on "
                 "the same game, over several goes each, and tell me honestly whether the "
                 "race was fair."),
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["no right answers, only a score at the end",
                "three ways of learning, three goes each",
                "and the ranking is not the one in the textbook"]},
    "type-on")

add("B01", "GAME",
    "Here is the game. A pole stands on a little cart, and the cart can be shoved left or right. "
    f"Every moment the pole stays up is worth one point, and {MAXS} is a perfect score. "
    f"Shove it at random and you get {RAND} points, which is about as long as it takes to fall over. "
    "But one sentence of advice fixes it completely: lean the way it is already falling. "
    f"Follow that and you get {int(RULE)} every single time. "
    "Which tells you this is an easy game, once somebody tells you the trick. "
    "Nobody is going to tell our learners the trick. "
    "They get four numbers and one point per moment, and that is all they ever get.",
    "KidPoleOnHand",
    {"eyebrow": "THE WHOLE GAME", "randomSteps": f"{RAND}",
     "ruleSteps": f"{int(RULE)}", "maxSteps": f"{MAXS}"},
    "illustrate")

stmt("B02", "HARD",
     "Which makes it hard in a way that is worth naming. "
     "Suppose you balance it for two hundred moments and then drop it. "
     "Which shove was the bad one? It was probably not the last one. "
     "The mistake was somewhere in the middle, and by the time you find out, "
     "you have made a hundred and ninety-nine other shoves that were fine. "
     "Working out who gets the blame is most of the difficulty.",
     "WHO GETS THE BLAME?", "The score arrives long after the mistake that caused it.",
     "and praise is just as badly aimed as blame")

stmt("B03", "SIMPLE",
     "The oldest idea is also the simplest one, and it is almost crude. "
     "Play a whole game. If it went well, make everything you did that time a bit more likely. "
     "If it went badly, make all of it a bit less likely. "
     "You are not working out which shove was good. You are nudging the whole batch. "
     "Do it enough times and the genuinely good shoves show up in enough good games to win.",
     "NUDGE THE WHOLE BATCH", "Did well? Do more of all of that. Did badly? Less of all of it.",
     "crude, noisy, and it does actually work")

stmt("B04", "BETTER",
     "The obvious improvement is to stop judging a shove by the whole game. "
     "Instead, keep a running guess of how well things usually go from here, "
     "and judge each shove against that. "
     "Better than usual, do more of it. Worse than usual, less. "
     "That is a second learner sitting alongside the first, "
     "and in theory it is strictly better, because it stops crediting a shove "
     "for luck that arrived ten moments later.",
     "JUDGE AGAINST USUAL", "Not “did it go well?” but “did it go better than it normally does?”",
     "in theory this is strictly the better idea")

add("B05", "PPO",
    "And the third idea is about greed. Collecting experience is the slow, expensive part, "
    "and both of the first two throw a batch of it away after one small adjustment. "
    "So why not adjust six times on the same batch? "
    "Because you drift. After a few changes you are a different player, "
    "and the experience you are still learning from belongs to the old one. "
    "One big confident update can wreck something that took ages to learn. "
    f"So the fix is a fence: adjust as many times as you like, but never let anything become more "
    f"than {CLIP_PCT} likelier, or {CLIP_PCT} less likely, than it was when you started. "
    "Small, safe steps, over and over, out of the same batch.",
    "KidSmallSteps", {"eyebrow": "SMALL, SAFE CHANGES", "clipPct": CLIP_PCT},
    "illustrate")

add("B06", "RACE",
    "So, three ways of learning, same game, same amount of practice. "
    "And here is the thing the notebook does that I want you to notice: it runs each of them three "
    "separate times, from three different starting points. "
    "The fenced one is perfect every time. Five hundred, five hundred, five hundred. "
    f"The crude old one, the one that just nudges the whole batch, gets {SCORES['reinforce'][0]}, "
    f"{SCORES['reinforce'][1]}, and then {SCORES['reinforce'][2]}. "
    f"And the clever one, the one with the second learner that is supposed to be an improvement, "
    f"comes last. {SCORES['actor-critic'][0]}, {SCORES['actor-critic'][1]}, {SCORES['actor-critic'][2]}. "
    "That is not the order the textbook gives you.",
    "KidThreeLearners",
    {"eyebrow": "THREE WAYS OF LEARNING", "max": MAXS,
     "groups": [
         {"name": "nudge the whole batch", "blurb": "the oldest and simplest",
          "scores": SCORES["reinforce"], "delay": 150, "win": False},
         {"name": "judge against usual", "blurb": "the clever improvement",
          "scores": SCORES["actor-critic"], "delay": 330, "win": False},
         {"name": "small fenced steps", "blurb": "six careful goes per batch",
          "scores": SCORES["ppo"], "delay": 480, "win": True},
     ]},
    "stagger")

add("B07", "UNFAIR",
    "So was the clever idea wrong? No. And this is the part I like, because the notebook goes and "
    "checks its own race instead of enjoying the result. "
    f"The crude one was handed steps {LR_RE} big. The clever one got {LR_OTHER}, three times smaller. "
    f"And the fenced one took {PPO_EPOCHS} goes at every batch while the clever one took exactly one. "
    "So the thing that came last was given the smallest steps and the fewest goes at learning from "
    "what it saw. "
    "The fenced winner is using the clever idea too. It just gets to use it properly.",
    "KidUnfairRace",
    {"eyebrow": "WAS IT A FAIR RACE?",
     "rows": [
         {"name": "nudge the whole batch", "lr": LR_RE, "updates": "1",
          "note": "the biggest steps of the three", "delay": 60},
         {"name": "judge against usual", "lr": LR_OTHER, "updates": "1",
          "note": "smallest steps, fewest goes \u2014 and it came last", "delay": 230},
         {"name": "small fenced steps", "lr": LR_OTHER, "updates": f"{PPO_EPOCHS}",
          "note": "same clever idea, used properly", "delay": 400},
     ]},
    "stagger")

add("B08", "SEEDS",
    "But go back and look at the middle row one more time, because there is a bigger lesson hiding "
    "in it than any ranking. "
    f"The same method, the same game, the same amount of practice, three times over. "
    f"{SCORES['reinforce'][0]}, {SCORES['reinforce'][1]}, {SCORES['reinforce'][2]}. "
    f"A gap of {SPREAD} points between its best go and its worst, with nothing different "
    "except where it happened to start. "
    "So if somebody had run it once and shown you the good one, you would believe one thing. "
    "Run it once and show you the bad one, and you would believe the opposite. "
    "Neither of them would be lying to you. That is what makes it dangerous.",
    "KidRLBoard",
    {"eyebrow": "THE SAME METHOD, THREE TIMES",
     "rows": [
         {"label": "nudge the whole batch, first go", "value": f"{SCORES['reinforce'][0]}",
          "delay": 70, "lit": False},
         {"label": "second go", "value": f"{SCORES['reinforce'][1]}", "delay": 180, "lit": False},
         {"label": "third go", "value": f"{SCORES['reinforce'][2]}", "delay": 290, "lit": True},
         {"label": "difference between its best and its worst",
          "value": f"{SPREAD} points", "delay": 430, "lit": True},
     ]},
    "stagger")

stmt("B09", "LLM",
     "And this matters well beyond a pole on a cart, because it is how the machines that answer "
     "your questions get their manners. "
     "The game is writing a reply. Each move is the next word. "
     "The score comes at the very end, from a person saying they liked it, "
     "or from a sum being right or wrong. "
     "The fence is the same fence. That is genuinely the same method, playing a much longer game.",
     "THE SAME METHOD, A LONGER GAME", "Each word is a shove. The reply is the episode.",
     "the score still arrives at the end, long after the choices")

add("B10", "VERDICT",
    "So here is all of it on one card. "
    "A game nobody explains to you, three ways of learning it, and a winner that wins by being "
    "careful rather than clever. "
    "But the thing worth keeping is the bit most write-ups would cut: "
    "the clever method lost, somebody checked whether their own race was fair, "
    "and then printed the reason it was not.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "Learning by falling over",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The game: keep a pole up. One point per moment, {MAXS} is perfect. Random shoving gets {RAND}.",
         f"One sentence of advice \u2014 lean the way it is falling \u2014 scores {int(RULE)}. The learners are told nothing.",
         f"Nudge the whole batch: {', '.join(str(s) for s in SCORES['reinforce'])}.",
         f"Judge against usual, the clever improvement: {', '.join(str(s) for s in SCORES['actor-critic'])} \u2014 last place.",
         f"Small fenced steps: {', '.join(str(s) for s in SCORES['ppo'])}. Perfect on every go.",
         f"Why the clever one lost: steps {LR_OTHER} against {LR_RE}, and one go per batch against {PPO_EPOCHS}. Not a fair race, and the notebook says so.",
         f"The real lesson: one method's three goes came out {SCORES['reinforce'][0]}, {SCORES['reinforce'][1]} and {SCORES['reinforce'][2]}. A single run proves nothing."]},
    "stagger")

add("B11", "YOURTURN",
    "Your turn. Somebody ran their comparison, got a result that disagreed with the textbook, "
    "and instead of publishing the surprise, went back and asked whether they had set it up fairly. "
    "They had not, and they said so. "
    "So when something of yours wins, go and check what you handed it that you did not hand the "
    "others. And when you only ran it once, say that out loud.",
    "ClaudeComposerAsk",
    {"greeting": "Check your own race.", "topic": "RUN IT MORE THAN ONCE",
     "segment": "Your turn",
     "command": "Did my winner get an advantage I did not give the others? And how many times did I run this?",
     "runningText": "the move worth copying…",
     "folderLabel": "@HumanitariansAI",
     "output": ["run every option several times",
                "show the spread, not just the best",
                "say what you tuned, and for whom"]},
    "type-on")

add("B12", "OUTRO",
    "Learning by falling over. If you like results that come with their own warning label, "
    "subscribe. Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "Learning by Falling Over", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "Learning by Falling Over",
        "slug": "hai-learning-by-falling-over",
        "built": "2026-12-16",
        "brand": "claude",
        "ground": "#FAF9F5",
        "voice_kokoro": "af_bella",
        "channel": "humanitarians-ai",
        "handle": "@HumanitariansAI",
        "note": ("KID-FRIENDLY explainer of a from-scratch reinforcement learning notebook "
                 "(REINFORCE, actor-critic, PPO on CartPole). TEACHES \u2014 the spine is that "
                 "the measured ranking is NOT the textbook one: the clever actor-critic comes "
                 "last, and the notebook names its own unfair setup (3x learning rate, one "
                 "update per batch against six) as the reason rather than blaming the idea. "
                 "Underneath that, the seed spread: the same method scored 500, 500 and 314. "
                 "9 assertions, seven of which encode the argument. NO INDIVIDUAL NAMED. Bella."),
        "tags": ["reinforcement learning", "PPO", "REINFORCE", "actor critic",
                 "policy gradient", "CartPole", "RLHF", "reproducibility",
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
