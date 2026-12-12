# PEDAGOGY.md — The Sticker (GATE P)

**Reel:** `hai-the-sticker` · 17 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch LoRA notebook — a 109,751-parameter character model, NumPy only.

---

## 1. This reel teaches

Low-rank adaptation, and then the thing almost no explainer says out loud: in this
notebook **LoRA forgot *more* than full fine-tuning did, at every rank tested**. The
reel does not bury that. It reports it, explains why it is still the better tool, and
lands on the honest reason — the forgetting is *reversible*, which is a different and
smaller claim than "it protects the original".

That turn is the whole reel. Beats B08–B11 are the spine.

## 2. Provenance

Every on-screen figure is parsed from the notebook's **own recorded outputs** under
**8 assertions**, four of which encode the argument rather than a value:

```python
assert float(BASE_B) > 5 and float(BASE_A) < 1.5          # it starts knowing A, not B
assert FULL_B < 0.6 and FULL_A > float(BASE_A) * 2        # full FT learns B, forgets A
assert RANKS[8]["b"] <= FULL_B + 0.01                     # rank 8 matches full FT on the new job
assert all(v["a"] > FULL_A for v in RANKS.values())       # ← the surprise, asserted
assert MLP_A < FULL_A                                     # MLP-only forgot least
assert ALL_B < MLP_B and ALL_A > MLP_A                    # the learn/forget trade-off is real
```

The fourth one is the important guard: if a future notebook run made LoRA forget *less*,
the build fails rather than quietly shipping a reel whose argument no longer matches its
own data.

**Values on screen:** 109,751 total parameters · base model A 0.993 / B 7.411 ·
300 new examples · full fine-tune B 0.534 / A 3.258 · rank 1 → 2,167 params (2.0%) ·
rank 8 → 17,336 params (15.8%), B 0.534 / A 4.793 · merge difference 1.29e-05 ·
adapter 33.9 KB against a 214 KB model · placement: MLP 2.05/2.64, attention 2.15/3.14,
everywhere 0.54/5.66.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| a pretrained model with frozen weights | a machine already good at one thing, locked |
| full fine-tuning | repainting the whole machine |
| a low-rank adapter | a small sticker stuck on the outside |
| B initialised to zero | the sticker starts invisible, so nothing breaks on day one |
| rank | how big the sticker is |
| merging the adapter | peeling it off and pressing it in — 1.29e-05 difference |
| many adapters, one base | one machine, a drawer of stickers, pick one per job |
| catastrophic forgetting | the old job it used to be good at, measured after |
| reversibility | one of these can be undone, the other cannot |
| where to place the adapter | the spot that learns best forgets most |

## 4. Honesty notes

- **The surprise is the point, not a caveat.** B09 says plainly that *every* sticker
  forgot more than retraining everything did. No hedging language was added to soften it.
- **Rank 4 is an outlier.** Its old-job loss (8.073) is worse than rank 8's (4.793),
  which is not a clean monotone story. The reel shows the row as measured and does not
  draw a trend line through it; B10 attributes the mess to the notebook's small scale
  and short training, which is the notebook's own reading.
- **"16% of the numbers"** (B05) is rank 8 — 17,336 of 109,751. The reel says 16%
  because that is the figure for the rank that *matched* full fine-tuning, not the
  smallest rank tested. B03 separately shows rank 1 at 2.0%, so both are on screen.
- **This is a tiny model.** 109,751 parameters is four orders of magnitude below a real
  LLM. B10 says so. The mechanism transfers; the specific losses do not.
- **The sizes are honest** — 33.9 KB versus 214 KB is a real ratio from the notebook's
  own saved files, not a figure quoted from a paper.
- The two "forgot / learned" bar charts (B08, B12) are normalised to the worst value in
  their own column, so bar *lengths* are comparable within a chart and not across charts.
  Every bar carries its raw number as a label.

## 5. The one thing this reel refuses to say

That LoRA "protects" the base model. It does not — not here. What it does is keep the
damage in a file you can delete. B11 makes exactly that claim and no larger one.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
