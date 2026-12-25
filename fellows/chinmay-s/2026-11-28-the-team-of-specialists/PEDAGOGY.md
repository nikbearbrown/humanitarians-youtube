# PEDAGOGY.md — The Team of Specialists (GATE P)

**Reel:** `hai-the-team-of-specialists` · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch Mixture-of-Experts notebook, NumPy only.

---

## 1. This reel teaches

Sparse mixture of experts — and specifically the thing that makes MoE *interesting*
rather than just big: **parameter count and work done are different numbers**. The
notebook's MoE holds 13,456 parameters but only ever does 1,664 parameters' worth of
work on any one input. That gap is the entire reason the architecture exists.

The second half is the failure that comes free with the idea: **router collapse**. Left
alone, the router used 2 experts out of 8 — the load shares came out
`[0.5, 0, 0.5, 0, 0, 0, 0, 0]`. Six specialists sat idle while the model paid to store
them. A load-balancing term fixed it, and the reel shows the fix as a *rule change*,
not a smarter machine.

## 2. Provenance

Parsed from the notebook's own recorded outputs under **8 assertions**, six of which
encode the argument rather than a value:

```python
assert BIG_A > SMALL_A                                  # the big model is genuinely better
assert int(BIG_F) > 20 * int(SMALL_F)                   # ...and genuinely much more expensive
assert int(MOE_F) < 1.2 * int(SMALL_F)                  # the MoE works at small-model cost
assert int(MOE_P) > 5 * int(SMALL_P)                    # ...while holding far more knowledge
assert N_USED_C <= 3                                    # the router really did collapse
assert N_USED_B > N_USED_C                              # balancing really did spread it
assert BAL_A > RAW_A and TOP2_A > BAL_A                 # and each step really did help
```

The pair `MOE_F < 1.2 × SMALL_F` and `MOE_P > 5 × SMALL_P` is the reel's thesis written
as a test. If a future run lost the sparsity, the build fails instead of shipping a reel
that claims a saving the data no longer shows.

**Values on screen:** small model 61.6% at 1,600 parameters of work · big model 70.8%
at 70,144 · MoE 13,456 parameters held, 1,664 used · router raw 65.7% → load-balanced
67.5% → top-2 routing 68.1% · collapsed load shares `[0.5, 0, 0.5, 0, 0, 0, 0, 0]`,
2 of 8 experts used, rising to 6 after balancing.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| a dense model | one person who has to know everything |
| experts | a row of specialists at their own desks |
| the gating network | a receptionist who decides who gets the question |
| sparse activation | only one or two desks light up per question |
| params held vs. params used | a big building, a small number of busy desks |
| router collapse | the receptionist sends everything to two people, forever |
| load-balancing loss | a new rule: spread the work, and it is scored on that |
| top-k routing | ask two specialists instead of one, and blend the answers |

## 4. Honesty notes

- **The gains are small and the reel says so.** 65.7% → 67.5% → 68.1% is under three
  points in total. The reel presents these as "the rule change worked", not as a
  transformation, because that is what the numbers support.
- **The MoE does not beat the big model.** 68.1% against 70.8%. The reel's claim is
  about *cost*, not about winning, and the beat that shows both numbers shows them
  side by side rather than hiding the gap.
- **Collapse was induced by leaving the balancing term out**, which is the notebook's
  own deliberate ablation, not an accident the reel is dramatising.
- **"1,664 parameters of work"** is the notebook's own accounting of the active path per
  input. It is a schematic measure of compute, not a wall-clock timing — the notebook
  does not claim a speedup in seconds, and neither does the reel.
- The eight desks in the animation are schematic. The *pattern* of which desks light up
  matches the notebook's recorded load shares; the individual questions do not replay
  its inputs.
- This is a tiny model on a toy task. The mechanism is the transferable part.

## 5. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
