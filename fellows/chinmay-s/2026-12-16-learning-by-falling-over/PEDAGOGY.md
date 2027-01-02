# PEDAGOGY.md — Learning by Falling Over (GATE P)

**Reel:** `hai-learning-by-falling-over` · 13 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch reinforcement learning notebook — CartPole built from its
physics equations, then REINFORCE, actor-critic with GAE, and PPO, all in NumPy,
each trained on three random seeds.

---

## 1. This reel teaches

Reinforcement learning: how something learns when nobody can tell it the right move,
only whether things went well, eventually. And the policy-gradient family that ends
in PPO, which is the algorithm that turned pretrained language models into assistants.

The reel is built around a result that is **not the textbook ranking**, and around
what the notebook does next:

- PPO is perfect on all three seeds: 500, 500, 500.
- REINFORCE, the oldest and crudest idea here, **beats** the actor-critic that is
  supposed to improve on it: 500, 500, 314 against 217, 394, 356.
- The notebook then checks its own race and names the reason — it handed REINFORCE a
  3× larger learning rate, and gave the actor-critic one update per batch against
  PPO's six. The loser was given the smallest steps and the fewest goes.

That self-audit is beat B07, and it is the spine. The reel's claim is not "PPO wins";
it is "look what it took to find out whether that comparison meant anything".

## 2. Provenance

Every on-screen figure is parsed from the notebook's **own recorded outputs** under
**9 assertions**, seven of which encode the argument rather than a value. The learning
rates, the update count and the clip ratio are read from the notebook's **source
code**, since they are configuration rather than measurement:

```python
assert RULE == float(MAXS)                      # one sentence of advice is perfect
assert RAND < MAXS / 40                         # random really is hopeless
assert all(s == MAXS for s in SCORES["ppo"])    # PPO perfect on every seed
assert mean(SCORES["reinforce"]) > mean(SCORES["actor-critic"])   # ← THE UPSET
assert min(SCORES["actor-critic"]) < MAXS / 2
assert max(SCORES["reinforce"]) - min(SCORES["reinforce"]) > 150  # seeds disagree wildly
assert float(LR_RE) > 2.5 * float(LR_OTHER)     # ← the race was NOT fair
assert PPO_EPOCHS > 1                           # and PPO got more goes at each batch
assert PERFECT == 100
```

**Values on screen:** random policy **9.4** steps · hand-written rule **500.0** ·
maximum 500 · REINFORCE **500 / 500 / 314** · actor-critic **217 / 394 / 356** ·
PPO **500 / 500 / 500** · best PPO policy 500.0 over 100 fresh episodes, 100% perfect ·
learning rates **3e-3** against **1e-3** · **6** update epochs against 1 ·
clip **20%** · REINFORCE's own spread **186 points**.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| state, action, reward | four numbers, a shove, one point per moment upright |
| sparse / delayed reward | the score arrives long after the mistake that caused it |
| credit assignment | which of the two hundred shoves was the bad one? |
| REINFORCE | did well? do more of all of that. did badly? less of all of it |
| the baseline / value function | a running guess of how well things usually go from here |
| the advantage | not "did it go well" but "did it go better than it normally does" |
| sample reuse | collecting experience is the slow part; six goes at the same batch |
| off-policy drift | after a few changes you are a different player |
| the PPO clip | a fence: never more than 20% likelier than when you started |
| seed variance | the same method, three times, 500 / 500 / 314 |
| RLHF | the game is writing a reply; each move is the next word |

## 4. Honesty notes

- **The headline is an upset, and the reel explains it rather than enjoying it.**
  Beat B07 exists so that nobody leaves thinking advantages are a bad idea. The
  narration says explicitly that the winner is using the same clever idea, and just
  gets to use it properly.
- **The comparison is acknowledged as unfair, in the reel, not only here.** The
  learning rates and update counts are on screen in B07 with the note "smallest steps,
  fewest goes — and it came last".
- **CartPole is easy, and the reel says so in its first minute.** One sentence of
  hand-written advice scores a perfect 500. The point of the task is that the learners
  are not given that sentence, not that the task is hard.
- **Three seeds is the smallest honest number, not a sufficient one.** The reel's
  closing ask is to run things more than once and show the spread. Three runs is what
  the notebook could afford on a CPU; it is not a claim that three is enough.
- **No wall-clock or sample-efficiency claim is made.** The notebook gives each method
  identical experience (about 245,000 environment steps). The reel compares final
  scores only, and never says one method is "faster".
- **The RLHF beat (B09) carries no measured figures.** It is an analogy card mapping
  the same machinery onto language models, and it is deliberately a statement card
  rather than a chart, because this notebook measured nothing about language models.
- **`100% perfect` is on 100 fresh episodes of the best PPO seed**, not across seeds.
  The verdict card reports the per-seed scores rather than that number, to avoid
  implying PPO is perfect in general.

## 5. Why this notebook was worth a reel

The useful thing here is not the algorithm. It is that a notebook got a result
contradicting its own expectation, resisted publishing the surprise, and instead went
back to ask whether its comparison was set up fairly — then printed the answer. The
field learned this lesson the hard way (Henderson et al., 2018), and it is exactly the
habit B11 asks the viewer to copy: when your thing wins, go and check what you handed
it that you did not hand the others.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
