# PEDAGOGY.md — The Forger and the Detective (GATE P)

**Reel:** `hai-the-forger-and-the-detective` · 16 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch GAN notebook, 29 cells, NumPy only.

---

## 1. This reel teaches

The notebook deliberately runs **both** classic failure modes rather than only the happy
path, measures whether the standard fix actually helps across five seeds, and then finds
the same failure again in its own image GAN. That structure is the reel.

## 2. Provenance

Parsed from recorded outputs under **7 assertions**, three of which encode the argument:

```python
assert float(FIX_M) > float(PLAIN_M)              # the fix must improve coverage
assert int(FIX_Q) >= int(PLAIN_Q)                 # guards a regex-anchoring bug (see §5)
assert COUNTS['ring'] < 0.35 * max(COUNTS.values())  # rings must actually be dropped
```

Values: real data (8 modes, 0.9935) · training 0 → 8 modes, 0% → 91% quality ·
plain GAN 7.6 modes / 84% · minibatch-std 8.0 modes / 86% ·
image GAN 298 crosses, 254 squares, **48 rings**.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| adversarial training | a forger and a detective, neither shown the answer |
| the generator never sees real data | "all it ever hears is caught, or not caught" |
| mode coverage | eight clumps of dots, counted as they are found |
| saturating loss | "the worse it does, the less it learns" — a rule problem |
| mode collapse | it finds one fake that works and makes only that, forever |
| why collapse is rational | "each fake is judged alone, never as a set" |
| minibatch standard deviation | judge the whole pile at once and notice the sameness |
| partial mode collapse on images | 48 rings out of six hundred drawings |

The closing idea (B12) generalises without jargon: if variety is never scored, variety
disappears — and B14 turns that on how the viewer is themselves marked.

## 4. Honesty notes

- B05 describes the saturating loss qualitatively. The notebook runs it and plots it;
  the reel does not quote figures from that run, because the comparison is clearest as a
  statement about the rule rather than a number.
- B09 calls the fix "a real improvement, and also a modest one on an easy problem" —
  that is the notebook's own characterisation, not a softening added here.
- The eight-clump animation is schematic: the *mechanism* (clumps found one by one,
  collapse hopping between them) matches the notebook, the specific dots do not replay
  its arrays.
- The image GAN counts are "by nearest real shape", the notebook's own classification of
  its samples, not a human judgement of what each drawing looks like.

## 5. A bug this build caught

`FIX_Q` first parsed as **84%** instead of 86%. The regex anchored on
`"with minibatch std"`, which also appears in the five per-seed lines *above* the summary
row, so the lazy match ran forward into the plain GAN's quality figure. The reel would
have claimed the fix changed nothing about quality.

Added `assert int(FIX_Q) >= int(PLAIN_Q)` so this class of mis-anchoring fails the build.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
