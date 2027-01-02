# PEDAGOGY.md — A Memory That Never Grows (GATE P)

**Reel:** `hai-a-memory-that-never-grows` · 11 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch state space model notebook — a linear time-invariant SSM
(S4-style), a selective SSM (Mamba-style) and a one-layer single-head causal attention
baseline, all in NumPy, raced on the selective-copying task.

---

## 1. This reel teaches

State space models, and specifically Mamba's one contribution: **selectivity**. A
recurrent model keeps a fixed-size state, so each new token costs the same however long
the text is — but a fixed box only earns its keep if the model is allowed to choose what
goes into it.

The reel is built around three measured things:

1. **Same box, different result.** The time-invariant model gets all four tokens right
   in **58.4%** of sequences. The selective one gets **98.7%**, at within 10% of the
   same parameter count. The architecture is the same shape; the difference is being
   allowed to pick.
2. **The gate is visible, and nobody wrote it.** Average step size **0.503** on a token
   that matters against **0.056** on a blank — about nine times smaller. That is a
   learned "ignore this" that fell out of the loss, because the box is too small to
   hold everything.
3. **The payoff at length.** At a million tokens, keeping every page costs **15,625 MB**
   of cache per layer; the box is **0.25 MB**, and it is 0.25 MB at four thousand tokens
   too. The flat column is the whole argument.

## 2. Provenance

Every on-screen figure is parsed from the notebook's **own recorded outputs** under
**9 assertions**, seven of which encode the argument rather than a value:

```python
assert SEL["seq"] > LTI["seq"] * 1.5                        # choosing beats not choosing
assert abs(SEL["params"] - LTI["params"]) / LTI["params"] < 0.15   # ...at about the same size
assert SEL["seq"] > ATT["seq"]                              # it beats the baseline here
assert ATT["params"] > SEL["params"]                        # while that baseline is the biggest
assert D_DATA > 8 * D_BLANK                                 # the gate really is a gate
assert D_MARK > 8 * D_BLANK                                 # and the marker counts as content
assert LONG_SSM == SHORT_SSM                                # ← THE CLAIM: the box never grows
assert LONG_KV > 200 * SHORT_KV                             # while the pile does
assert len(ANSWER) < len(STRIP) / 3                         # mostly blanks, as designed
```

The worked example strip in B02 and B04 is the notebook's **own printed sample**
(`_ _ _ _ _ _ 7 1 _ _ _ 2 _ _ _ 6 | _ _ _ _` → `7 1 2 6`), parsed from the output
rather than invented, so the bars in the gate scene sit under the real tokens.

**Values on screen:** LTI SSM **85.4%** tokens / **58.4%** sequences / 10,730
parameters · selective SSM **99.7%** / **98.7%** / 11,754 · attention **96.2%** /
**87.0%** / 15,050 · average step size **0.503** (data), **0.498** (marker),
**0.056** (blank) · memory per layer at 4,000 tokens **62.5 MB** vs **0.25 MB**, at
1,000,000 tokens **15,625 MB** vs **0.25 MB**.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| the KV cache | keeping every page you have read |
| a fixed-size recurrent state | one box that never gets any bigger |
| linear time-invariant dynamics | every word treated with identical force |
| the discretisation step size Δ | how hard do I write this one in? |
| input-dependent Δ (selectivity) | it decides, word by word, what is worth keeping |
| the selective-copying task | four things hidden in a row of nothing, in new places each time |
| why a fixed filter fails | blanks and answers stirred in together until it is a smudge |
| the learned gate, unprompted | 0.503 on something that matters, 0.056 on a blank |
| O(1) memory during generation | that column does not move |
| the recall weakness of compression | a box that never grows is a box that throws things away |
| hybrid architectures | mostly boxes, with a few keep-every-page layers for lookups |

## 4. Honesty notes

- **The attention baseline is deliberately tiny, and the reel says so twice** — once in
  narration (B05: *"a single layer with a single way of looking back… a real one would do
  better here"*) and once on screen, as a terracotta caveat line under the table. The
  reel explicitly refuses the reading "SSMs beat Transformers", and the verdict card
  repeats the caveat as its last line.
- **The 98.7% is on one task chosen because selectivity helps on it.** Selective copying
  is the task from the Mamba paper that motivates the mechanism. It is not a general
  benchmark, and the reel never calls it one.
- **The memory figures are arithmetic, not measurement.** They are computed in the
  notebook from D = 4096, N = 16 and fp16, for one layer and one sequence — not timed or
  profiled. The reel's framing ("costs about…") matches that, and the scene footer says
  "one layer, one reader — a real model stacks dozens of these" so the numbers are not
  mistaken for a whole-model figure.
- **Compression genuinely loses information, and B07 is a whole beat about it.** The reel
  does not present the fixed box as strictly better; it states the failure mode (exact
  recall far back) and lands on hybrids as the current answer.
- **No speed claim.** The NumPy implementation loops over time steps and is very slow;
  the real speed story depends on a parallel-scan kernel the notebook does not implement.
  The reel talks about memory and about what fits, never about wall-clock.
- **Parameter counts are on screen next to accuracy** so the "same size box" claim can be
  checked by the viewer rather than taken on trust. The selective model is in fact ~10%
  larger than the LTI one; the assertion bounds that at 15% and the narration says "near
  enough the same number of parts" rather than "identical".

## 5. Why this notebook was worth a reel

Two reasons. The mechanism is visible — you can plot the gate and see a model having
taught itself to ignore blanks, which is a rare thing to be able to show a child. And
the notebook got a chart where its own subject came out on top and then spent a
paragraph telling you not to over-read it, naming exactly how it had handicapped the
competition. That is the habit B09 asks the viewer to copy.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
