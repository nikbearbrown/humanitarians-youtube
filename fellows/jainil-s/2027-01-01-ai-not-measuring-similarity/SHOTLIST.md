# SHOTLIST — Not Measuring Similarity

Week ending 2027-01-01 · `ai-` track · 8 beats · master 16:9 3840×2160.

SHOW authored before narration. Durations are the measured Kokoro `am_onyx`
MP3s — the master clock.

| # | Act | Scene | Audio | What the viewer WATCHES |
|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | ~20s | Greeting (`Sannu, Jainil`) · retrieval keeps returning the longest documents |
| B01 | BLUF | `BrutalistHesitantWriter` | ~14s (+0.8 lead) | Types **meaning**, deletes it, types **length** |
| B02 | SETUP | `ClaudeBarChart` | ~20s | Two bars: 92.88% against 35.50% |
| B03 | BODY | `CardSet` | ~26s | **What you would assume** vs **What actually happens** |
| B04 | BODY | `PairedBars` | ~27s | Length percentile 50.7 against 99.5; longest-decile share 9.7 against 100.0 |
| B05 | LAND | `StageRail` | ~24s | Normalise at index time · check the norms · re-check after any maths |
| B06 | HANDOFF | `ClaudeComposerAsk` | ~25s | Print a hundred norms and score twenty queries both ways |
| B07 | OUTRO | `HaiTitleOutro` | 3.78s | Title restate · `@HumanitariansAI` |

**Total ~171.3s + 0.8s lead — about 2:52.** Master minimum 2:00 ✓ · Short cap
3:00 ✓. The Short carries no endcard, so both cuts are the same length.

## The spine

Cold open → BLUF → what it costs → is it even the same results → what it
promotes → what to do → handoff → outro.

## B01's word swap is the definition

**meaning** → **length**. Cosine similarity *is* the dot product divided by
the two vectors' lengths. Skip the division and the score is direction times
length. Direction is where the meaning lives; length is how the document was
built. One word, so the trigger fires (A11).

## B03 exists to kill an assumption before B04 lands

The natural reaction to "precision dropped from 93 to 36" is *"so it returns
a slightly worse ranking of roughly the same documents."* B03 removes that:
mean overlap is **0.43 of 10**, **64.8%** of queries share nothing at all,
and the two rankings agree completely on **0.0%** of them.

Without this beat, B04 reads as a detail. With it, B04 reads as an
explanation.

## B04 is the mechanism

Cosine returns documents at length percentile **50.7** — dead centre, because
length was divided out. The dot product returns them at **99.5**, and
**100.0%** of its results across 400 queries came from the longest tenth of
the corpus.

That is the whole bug in one frame: the scorer is not broken and the model is
not bad. The scorer is ranking by a number nobody intended to put in the
query.

## The honest caveat, stated in FACTCHECK not on screen

This corpus gives length **zero** relevance value, which is the strongest
possible case against the dot product. In a real corpus a longer document
may genuinely be more likely to hold an answer, so some of what the bug
promotes would be legitimately promoted. The arithmetic — that an
unnormalised score is direction times length — holds regardless.

## Accent discipline

One terracotta moment per beat: B01 the replaced word · B02 the dot-product
bar · B03 the **What actually happens** card · B04 the terracotta series
pinned at the far right · B05 the third stage · B06 the armed send · B07 the
period.

## Fill (GATE V)

`ClaudeBarChart` at two, `CardSet` at two, `StageRail` at three — all
proven. `PairedBars` at two rows is the count that was refused in this week's
second reel; this beat carries considerably more ink in the same geometry,
and `PROMPTS.md` records the fallback if GATE V disagrees.
