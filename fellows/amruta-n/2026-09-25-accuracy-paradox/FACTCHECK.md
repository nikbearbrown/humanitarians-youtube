# FACTCHECK — accuracy-paradox

Status: **GATE F OPEN — pending author sign-off (2026-09-25).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) and, for
the numeric claims, **by execution**: a seeded simulation (Python stdlib,
`random.seed(0)`, N=100,000 transactions, fraud prevalence 1%) computing
accuracy, precision and recall for the reel's "always not fraud" model and for a
noisy scorer at four thresholds. No network, no packages installed.

```
prevalence 0.0099 (991 fraud of 100000)
always-not-fraud: accuracy=0.9901 recall=0.00 precision=nan (0 flagged -> undefined)
threshold 3.0:  precision=0.335 recall=0.074 accuracy=0.9894
threshold 2.0:  precision=0.126 recall=0.328 accuracy=0.9707
threshold 1.0:  precision=0.041 recall=0.670 accuracy=0.8404
threshold 0.0:  precision=0.018 recall=0.926 accuracy=0.5033
```

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED-BY-EXECUTION | Claude **ran** code and observed this result. |
| ✅ VERIFIED | Holds by definition or against the beat sheet / standard references. |
| ⚠️ AUTHOR-ATTESTED | A judgment or example choice only the author can own. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | "always predict 'not fraud'" at 1% fraud → right 99% of the time | ✅ VERIFIED-BY-EXECUTION | accuracy = 0.9901 at prevalence 0.0099. Exactly (1 − prevalence), by construction |
| 2 | B00 / B02 | "never catches a single fraud" / "recall of zero" | ✅ VERIFIED-BY-EXECUTION | recall = 0/991 = 0.00 |
| 3 | B01 | Accuracy = "what fraction did I get right" | ✅ VERIFIED | Definition: (TP+TN)/N |
| 4 | B01 | On a rare class, guessing the common answer scores "sky-high" | ✅ VERIFIED-BY-EXECUTION | 📝 Stronger than stated: the useless model's 99.01% beat **every** real detector in the sweep (best 98.94%). Accuracy doesn't just fail to reward detection here; it penalises it |
| 5 | B02 | Precision = "of the cases I flagged, how many really were?" → false alarms | ✅ VERIFIED | Definition: TP/(TP+FP) |
| 6 | B02 | Recall = "of all the actual fraud, how much did I catch?" → misses | ✅ VERIFIED | Definition: TP/(TP+FN) |
| 7 | B02 | The 'always not fraud' model's metrics | 📝 NOTE | The reel states only accuracy (99%) and recall (0%), both correct. It never states a precision, which is right to avoid: the model flags nothing, so precision is **0/0, undefined** (sklearn warns and reports 0 by convention). If a viewer asks "what's its precision?", the honest answer is "undefined" |
| 8 | B03 | "Flag more → recall up, precision drops. Flag fewer, the reverse" | ✅ VERIFIED-BY-EXECUTION | Lowering the threshold 3.0 → 0.0 (flagging more): recall 0.074 → 0.926 rising monotonically, precision 0.335 → 0.018 falling monotonically |
| 9 | B03 | "usually trade off" / "no free lunch" | ✅ VERIFIED | "Usually" is the right hedge. It's a tendency, not a law; a better model can raise both at once. The reel doesn't overclaim |
| 10 | B04 | Cancer screen should favor recall; a false alarm "you can re-test" | ✅ VERIFIED | Standard screening practice: high-sensitivity screen, then confirmatory test. ⚠️ Framing is the author's |
| 11 | B04 | Spam filter "might favor precision" | ✅ VERIFIED | "Might" hedges correctly; a false positive (a lost real email) is conventionally costlier. ⚠️ Author's example choice |
| 12 | BVDT | Four artifact lines | ✅ VERIFIED | Line 1 ↔ rows 1/4; line 2 ↔ rows 5/6; line 3 ↔ rows 8/9; line 4 is the reel's judgment. No new claim introduced |
| 13 | BHTF | Check the rare-class share, then recall on it | ✅ VERIFIED | Actionable; asserts no external fact |
| 14 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` and ignores `handle`/`subline`. Swapped to `HaiTitleOutro`, as sibling `data-leakage` uses, so the card matches `metadata.channel` |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
- BVDT `artifactLines`: rewritten as fuller sentences (135–144 chars) to clear a
  Gate V `underfill` MAJOR (45–46% < 55%, measured on marker-free frames; the
  draft's 16 `edge-bleed` BLOCKERs were its own burned-in markers). Author approved
  2026-09-25. **Claims unchanged:** line 1 ↔ rows 1/4, line 2 ↔ rows 5/6, line 3 ↔
  rows 8/9, line 4 ↔ BVDT's judgment + BHTF's recall check. Narration unchanged,
  audio not regenerated. Re-test: **0 BLOCKER / 0 MAJOR** on 16 marker-free frames.
