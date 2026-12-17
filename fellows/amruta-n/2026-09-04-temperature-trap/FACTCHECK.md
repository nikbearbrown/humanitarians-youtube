# FACTCHECK — temperature-trap

Status: **GATE F OPEN — pending author sign-off (2026-09-18).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) and,
for the empirical rows, against primary literature cited inline. Read the verdict
key before trusting a row.

**The mechanism in this reel is correct — unusually so.** B03's account of
temperature (divide logits by T before softmax; low T sharpens, high T flattens,
T adds no knowledge) is accurate as stated, including the `~` that quietly
handles softmax normalisation. Rows 8–13 all verify.

**The reel's headline claim is the contested part.** "Temperature buys diversity
by spending accuracy" is intuitive and mechanically motivated, but the
peer-reviewed measurement does not cleanly support it in the range people
actually use. That is row 14, and it is the one row worth the author's time.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked against the beat sheet, or against a cited primary source. Claim holds as stated. |
| ⚠️ NEEDS ATTENTION | Materially imprecise, overclaimed, or contradicted by published measurement. Author should decide before ship. |
| 📝 NOTE | Holds, but with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | meta | Title, slug, channel, series, voice (`am_onyx`), palette (`claude`), aspect 16:9 internally consistent | ✅ VERIFIED | beat_sheet.json metadata |
| 2 | meta | 8/8 beats filled, 0 slates, all REMOTION, locked total 128.08s (2:08) | ✅ VERIFIED | build block + per-beat durations |
| 3 | meta | `date` is 2026-09-11; build stamp is 2026-09-03 | 📝 NOTE | Was future-dated by 8 days at build time; both are now in the past. Harmless, but the series should pick one convention. |
| 4 | B00 | Folk wisdom is "up for creativity, down for accuracy" and few know what the knob does | ✅ VERIFIED | Accurate characterisation of common usage; framed as folk wisdom, not as the reel's own claim. |
| 5 | B01 | At each step the model has a ranked list of candidate next tokens with probabilities | ✅ VERIFIED | Correct description of the post-softmax distribution over the vocabulary. |
| 6 | B01 | Low temperature sharpens the distribution; high temperature flattens it | ✅ VERIFIED | Correct. As T→0 the distribution approaches a point mass on the argmax; as T→∞ it approaches uniform. |
| 7 | B02 | "Capital of France" — right answer at high probability, wrong cities at tiny ones; high T lifts the long shots | ✅ VERIFIED | Correct illustration of the mechanism. Framed as "imagine", not as a measured result. |
| 8 | B03 | "temperature divides the scores before they become probabilities" | ✅ VERIFIED | Exactly right — T divides the logits *before* softmax, not the probabilities after. This is the detail most explainers get wrong. |
| 9 | B03 | On screen: `probability ~ exp( logit / T )` | ✅ VERIFIED | Correct, and the `~` is load-bearing: it elides the softmax denominator rather than misstating it as equality. Precise without being cluttered. |
| 10 | B03 | "T → low: gaps EXPLODE. top answer dominates." | ✅ VERIFIED | Correct. Dividing by a small T scales logit differences up, sharpening the softmax. |
| 11 | B03 | "T → high: gaps SHRINK. everything ~equal." | ✅ VERIFIED | Correct; the uniform limit. |
| 12 | B03 | "high T doesn't add knowledge. it erases the model's confidence about which answer was right." | ✅ VERIFIED | Correct and well put. Temperature is a monotone reshaping of a fixed distribution; it introduces no new information. |
| 13 | B03 | Low T annotated "(confident, repetitive, accurate)" | ✅ VERIFIED | The "repetitive" is right and often omitted. [Holtzman et al., "The Curious Case of Neural Text Degeneration" (2019/2020)](https://arxiv.org/pdf/1904.09751) shows maximisation-based and low-temperature decoding degenerate into repetitive loops. Good that the reel concedes this rather than painting low T as strictly better. |
| 14 | B04, BVDT | "You paid in accuracy" / "temperature buys diversity by spending accuracy" | ⚠️ NEEDS ATTENTION | **The reel's thesis, and the measurement is against it in the usual range.** [Renze & Guven, "The Effect of Sampling Temperature on Problem Solving in Large Language Models", EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.432/) tested 0.0→1.6 and concluded that **"changes in temperature from 0.0 to 1.0 do not have a statistically significant impact on LLM performance for problem-solving tasks"**, generalising across multiple LLMs, prompting techniques and problem domains. Hallucination studies *do* find rates climbing as T rises, but typically well above 1.0 and on open-ended generation, not reasoning benchmarks. So the trade is real at the extremes and for free-form prose, but the reel states it as a flat law that a viewer would expect to see at temp 0.3 vs 0.9 — where the published answer is "no significant difference." Suggested fix: scope it ("past about 1.0, and for open-ended prose") rather than dropping it. |
| 15 | BVDT | "For facts, keep it low." | 📝 NOTE | Directionally sound, but temperature 0 has its own failure mode — see row 13. "Low, not zero" is the safer counsel, and is consistent with the reel's own parenthetical. |
| 16 | BVDT | "There's no setting that gives you surprise without risk, because they're the same mechanism." | ✅ VERIFIED | Correct as a statement about temperature specifically. Worth knowing that truncation methods (top-k, nucleus) exist precisely to decouple these somewhat — out of scope for a 2:08 explainer, but it means "no setting" is true only of the temperature knob. |
| 17 | BHTF | Run one prompt at low/medium/high temperature, fact-check each, count errors | ✅ VERIFIED | Sound and genuinely runnable. Note the viewer may well fail to reproduce a clear effect between low and medium — see row 14. That is a good outcome for an exercise about measuring rather than assuming. |
| 18 | BOUT | Teases "why a language model can't count the R's in strawberry" | 📝 NOTE | Fine as a teaser; the answer is tokenisation. Only an issue if the next episode doesn't ship. |
| 19 | all | No external statistic appears on screen | 📝 NOTE | Consistent with `bias-in-the-data`. Defensible for the format, but row 14 is exactly the kind of claim that would benefit from one on-screen citation. |

## Summary

- **19 rows: 13 ✅ VERIFIED · 1 ⚠️ NEEDS ATTENTION · 5 📝 NOTE**
- The mechanism (rows 8–12) is correct in every particular, including the
  `logit / T` before softmax and the `~` for normalisation.
- The single ⚠️ is row 14, and it is about **scope, not correctness**: the
  accuracy cost is real at high temperature and in open-ended prose, but the
  peer-reviewed null result for 0.0–1.0 on problem-solving tasks means the claim
  is overstated as a universal law. One scoping clause fixes it.

## Provenance of this file

Written 2026-09-18 by Claude in the same session that compiled the cut, because
the reel had no paperwork set and GATE F blocks both `run` and `final` without
one. Rows 13 and 14 carry live links to primary sources checked this session.
Note for anyone re-checking row 14: an automated summary of the arXiv preprint
initially reported the *opposite* conclusion; the ACL Anthology abstract is
authoritative and was used instead. The author has **not** signed off.
