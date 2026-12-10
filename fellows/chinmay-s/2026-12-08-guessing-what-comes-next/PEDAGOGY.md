# PEDAGOGY.md — Guessing What Comes Next (GATE P)

**Reel:** `hai-guessing-what-comes-next` · 17 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch speculative decoding notebook — a 108,199-parameter target
GPT, a 5,367-parameter draft, a bigram table and a deliberately flattened one, NumPy only.

---

## 1. This reel teaches

Speculative decoding, and specifically the claim that makes it worth deploying: the
output is **provably identical** to what the big model would have written alone. Not
approximately. Identically.

A kid-friendly explainer could assert that and move on. This notebook does something
better, and that is what the reel is built around: it **tries to break its own claim**.
It builds a deliberately terrible guesser — one whose own writing is visibly different
from the target's — hands it the job, and measures whether anything changed.

Nothing did. That experiment is beats B08–B10, and it is the spine.

## 2. Provenance

Every on-screen figure is parsed from the notebook's **own recorded outputs** under
**10 assertions**, eight of which encode the argument rather than a value:

```python
assert SPEC["words"]    <= NOISE["words"] * 1.5   # as close to the target as it is to itself
assert BADONLY["words"]  > 4 * SPEC["words"]      # ...though that draft alone is far off
assert BADONLY["length"] > 2 * SPEC["length"]
assert BADONLY["first"]  > 5 * SPEC["first"]
assert BAD_LOSS > BG_LOSS > D_LOSS                # the three drafts rank as intended
assert A_GOOD["alpha"]   > A_BAD["alpha"]         # a better draft is kept more often
assert A_GOOD["vals"][-1] > 1.9 * A_BAD["vals"][-1]
assert A_GOOD["vals"] == sorted(A_GOOD["vals"])   # more guesses never hurts
assert G_SPEC < G_CALLS                           # greedy really is fewer passes
assert G_SAME                                     # ← the reel's whole claim, asserted
```

The **noise floor** is what makes the proof legible, and it is the part most explainers
skip: two batches of the target's own writing differ from each other by 0.035 / 0.167 /
0.020, because sampling is random. Without that yardstick, "0.031" means nothing. With
it, it means *indistinguishable*.

**Values on screen:** target 108,199 parameters, val loss 1.100 · small draft 5,367
(20× smaller), 1.121 · bigram 1.144 · deliberately bad 1.468 · worked trace 16 tokens
from 4 target passes · one round: 2 guesses kept, 2 thrown away, target writes "was",
3 words from one pass · total-variation distance from the target's own writing —
noise floor **0.035 / 0.167 / 0.020**, speculative with the bad draft **0.031 / 0.183 /
0.037**, that bad draft alone **0.192 / 0.550 / 0.407** · acceptance 95% (small GPT),
92% (bigram), 67% (bad) · tokens per pass at k=8: 5.68 / 5.32 / 2.78 ·
greedy **13 passes → 7**, output identical.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| autoregressive decoding | one word, stop, start again from the beginning |
| memory-bound inference | walking the whole library before writing one word |
| a forward pass over k positions costs ~the same as over 1 | checking five costs what choosing one costs |
| the draft model | a small fast guesser |
| the target model | the big one, which checks all the guesses in one walk |
| the acceptance test | keep it as often as the big one would have said it anyway |
| the residual / leftover distribution | pick only from what the big one wanted and the guesser wasn't offering |
| exactness of the output distribution | the guesser changes the speed, never the destination |
| the acceptance rate α | how often a guess gets kept |
| diminishing returns in k | a late guess needs every earlier one to survive, but you pay either way |
| greedy speculative decoding | same sentence, half the walks — and you can read both |

## 4. Honesty notes

- **The leftover-rule scene carries no measured numbers, and says so on screen.** The
  notebook records no per-token probabilities for a rejected guess, so the two jars in
  B06 are drawn to explain the rule. The scene is labelled *"drawn to explain the rule —
  not measured values"* in the corner, and the bars carry no percentage readout. Every
  other figure in this reel is parsed.
- **The speedup is counted in target passes, not seconds.** On a NumPy CPU a forward pass
  over five positions genuinely costs more than over one, so wall-clock here would show
  no gain at all. The real gain comes from large models being memory-bound on GPUs. The
  reel counts "walks to the library" throughout and never claims a measured time saving.
- **Our drafts are unusually good, because the language is tiny.** 95% acceptance from a
  20×-smaller draft is a property of a toy review grammar, not of real text. The
  mechanism transfers; the acceptance rate does not, and reported real-world speedups
  (2–3×) depend heavily on temperature and task.
- **The small draft is only 20× smaller.** In production the gap between draft and target
  is far larger, which is what makes the economics work. The reel says "much smaller" and
  puts both parameter counts on the verdict card rather than implying a bigger ratio.
- **Temperature barely moved anything here** (0.91–0.94 across 0.5, 1.0 and 1.5), because
  our draft and target agree so closely. That is a property of this small setup and the
  reel does not generalise from it — the temperature sweep is not on screen.
- **"Six times further away"** in B10 is 0.192 ÷ 0.031 = 6.2, computed from the parsed
  values, not rounded in the reel's favour.

## 5. Why this notebook was worth a reel

Most explainers of this technique state the exactness result and move on, because the
proof is a page of algebra. This notebook turns the proof into an experiment a child can
read: build the worst guesser you can, measure against a yardstick you established first,
and report the number. That is the transferable part, and it is what B15 asks the viewer
to copy.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
