# FACTCHECK — Short

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.**

Every claim in the Short is a subset of the 16:9 film's claims. Full table, sources and math notes:
`../FACTCHECK.md`. Numbers come from `../code/results.json` and are asserted in `../make_sheet.py`.

| Beat | Claim | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script" | ✓ | Kokoro am_onyx |
| B20 | 2,000 synthetic trades, 20 planted; a planted off-price trade alone after 7 cuts, a trade from the middle after 14 | ✓ code | `params`; `demo.odd.cuts`, `demo.normal.cuts` (one numpy tree, first drawn) |
| B30 | 100 random trees; flag 20 → 14 planted; flag 40 → all 16 off-cloud caught (24 false alarms on screen) | ✓ code | `top_k.20`, `top_k.40` |
| B40 | 19 of the false alarms are honest block trades; the 4 planted trades that look ordinary rank far down (483rd or lower of 2,000) | ✓ code, by construction | `top_k.40.false_alarms_block`; `quiet_ranks` |
| B90 | "Data: synthetic trades"; backfill line | ✓ | — |
