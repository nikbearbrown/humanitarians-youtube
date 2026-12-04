# PEDAGOGY.md — Making It Small (GATE P)

**Reel:** `hai-making-it-small` · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch model-compression notebook, NumPy only.

---

## 1. This reel teaches

Three ways to shrink a trained model — quantisation, pruning, distillation — and the
**cliff** each one has. The notebook is unusually honest: it runs every method past the
point where it stops working, so each idea arrives with its own failure attached.

The reel's spine is three surprises, all measured:

1. **8-bit is free. 2-bit is a cliff.** 74.0% → 74.1% → 72.8% → 65.5% → **11.6%**.
   Nothing warns you it is coming.
2. **One number ruins everything.** A single outlier weight (0.76 → 10.37) drags the
   whole tensor's scale. Quantising per-tensor gives 10.0%; per-channel gives 72.9%.
   Same bits, same model, a 7× difference in accuracy from one accounting choice.
3. **A student learns better from a machine than from the truth.** The 3,434-parameter
   student trained on real labels reached 39.5%. Trained on the teacher's *soft* answers,
   70.5% — at 92× smaller than the teacher.

## 2. Provenance

Parsed from the notebook's own recorded outputs under **9 assertions**, seven of which
encode the argument:

```python
assert bits_map["8"] >= float(T_ACC) - 0.5        # 8-bit really is free
assert bits_map["2"] < 20                          # 2-bit really is a cliff
assert bits_map["4"] > bits_map["3"] > bits_map["2"]
assert PC_4 > 5 * PT_4                             # the outlier fix is enormous
assert float(QAT2_AFTER) > 2 * float(QAT2_BEFORE)  # training-aware quantisation rescues 2-bit
assert PRUNE[0][2] > PRUNE[-1][2]                  # pruning degrades as you cut deeper
assert float(S_HARD) > 1.5 * float(S_REAL)         # ← THE counterintuitive result, asserted
```

The last one is the guard that matters. The distillation beat is the reel's closing
claim; if a future run made real labels win, the build fails rather than shipping it.

**Values on screen:** teacher 317,450 parameters, 74.0%, 1240 KB · bits 8 → 74.1%,
4 → 72.8%, 3 → 65.5%, 2 → **11.6%** · outlier weight 0.76 → 10.37 · per-tensor 4-bit
10.0% vs per-channel 72.9% · quantisation-aware training at 2 bits 29.6% → 68.7% ·
pruning 50% → 73.4%, 98% → 25.6% · student 3,434 parameters (92× smaller):
real labels 39.5%, teacher's answers 70.5%.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| quantisation | a ladder of boxes — fewer boxes to sort every number into |
| the 2-bit cliff | the ladder's bottom rung simply gives way |
| an outlier weight | one giant among ordinary numbers, deciding the ruler for everyone |
| per-channel scaling | giving each group its own ruler instead of one for all |
| quantisation-aware training | letting the model practise *while* squashed |
| pruning | cutting branches off a tree — a few is fine, almost all is not |
| knowledge distillation | a teacher and a small student |
| soft targets | the teacher says "mostly a 3, a little like an 8" instead of just "3" |
| why soft targets win | the near-misses are the lesson |

## 4. Honesty notes

- **Every cliff is shown, not just the good numbers.** 2-bit at 11.6% and 98% pruning at
  25.6% are on screen with the same weight as the wins. That is the notebook's design and
  the reel keeps it.
- **"92× smaller" is a parameter count** (317,450 → 3,434), not a file size and not a
  speed. The reel says parameters.
- **The student does not beat the teacher** — 70.5% against 74.0%. The reel's claim is
  that soft answers beat real labels *for the student*, which is the comparison the
  notebook actually runs.
- **Quantisation-aware training is presented as a rescue, not a free lunch.** 68.7% at
  2 bits is still below the 74.0% starting point, and the reel does not round that away.
- **The 0.76 → 10.37 outlier is a real weight from the notebook's own tensor**, not an
  illustrative number invented for the animation.
- Per-tensor vs per-channel is one choice about *how you measure*, and the reel is careful
  to say that nothing about the model changed between 10.0% and 72.9%. That is the lesson,
  and overstating it as "a trick" would lose it.
- Small model, toy task. The mechanisms transfer; the specific percentages do not.

## 5. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
