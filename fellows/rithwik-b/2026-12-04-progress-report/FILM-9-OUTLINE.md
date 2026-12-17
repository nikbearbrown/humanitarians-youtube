# Film 9 — Near-Identical Isn't Identical (outline)

**Date:** 2026-12-04 · **Status:** outline only. No beat sheet, audio or render yet.
**Series:** AI Fluency × Brutalist, film 9 · **Voice:** Bella (`af_bella`) · **Greeting:** "Hallo, HAI"

## Outcome

After watching, the viewer can choose the right test for "is this a copy?": exact
hash, near-duplicate distance, or a person looking. They can also say why "identical"
is a claim that needs a source.

## Why this film

The bio-art reel said 16 figures were "pixel-identical". They weren't. No two of the 234
files share a hash, yet 184 of them repeat a drawing. Both statements are true, and a
viewer who only knows one test gets the wrong answer. The series' own mistake is the
example.

## Spine (13 beats, ~2:45)

| Beat | Role | Content | Composition |
|---|---|---|---|
| B00 | Cold open | Composer asks: "are these two figures the same image?" | `ClaudeComposerAsk` |
| B01 | BLUF | Trigger "they look identical" → replacement "which test said so?" | `BrutalistHesitantWriter` |
| B02 | Claim | Masked word: "Identical" | `ShowTellCard` |
| B03 | Test 1 | Hash: MD5 of all 234 PNGs, 234 distinct values. Exact copies: 0. | `ShowTellCard` chart |
| B04 | Test 2 | Distance: 64×64 grey, mean difference. Closest pair < 1/255. | `ShowTellCard` tabs "Hash" / "Distance" |
| B05 | Threshold | The plateau: F1 flat from 2 to 5, precision collapses at 8 | `ShowTellCard` chart |
| B06 | Test 3 | A person looks. Hand labels split one drawing four ways. | `ShowTellCard` focus |
| B07 | Verdict | "Not identical. Recycled." Each test answers a different question. | `ShowTellCard` |
| B08 | Code | The 5-line distance function from `dupdetect.py` | `ClaudeCodeBeat`, python |
| B09 | Your turn | "Which test would you run on your own outputs?" | `ShowTellCard` |
| B10 | Recap | Masked word: "Near-identical" | `ShowTellCard` |
| B11 | Do it | "Hash, then distance, then look." | `ShowTellCard` paths |
| B12 | Outro | `@HumanitariansAI` | `ShowTellCard` outro |

## Facts it will use (all checkable)

| Claim | Source |
|---|---|
| 234 PNG figures, no two byte-identical | `md5` over `index.json` `file_png` entries |
| 184 of 234 repeat a drawing at 2/255, in 33 clusters | `2026-12-04-bio-art-duplicate-audit/out/summary.json` |
| F1 0.47 at t=2, flat to t=5; precision 0.25 at t=8 | `summary.json` → `calibration` |
| 49 molecule figures hold 16 distinct drawings | `2026-12-04-bio-art-duplicate-audit/out/clusters.csv` |
| The reel's "pixel-identical" claim was corrected on 2026-12-04 | `FACTCHECK.md` row 5, re-cut beat sheet |
| Batches 001–003: 0 repeats. 004–009: 184 of 219. | `2026-12-04-bio-art-duplicate-audit/out/clusters.csv` → `batch` |

## Open before scripting

- Confirm the MD5 count again on the day of the build. Run against the current `main`
  of `Medhavy/bio-art`.
- Decide whether B05 shows the plateau as a chart or as two side-by-side contact sheets.
