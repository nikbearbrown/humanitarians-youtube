# FACTCHECK — hai-near-identical (DRAFT — NOT SIGNED)

Status: **drafted by Claude, awaiting human review.** GATE F stays closed until a
person checks every row and renames this file to `FACTCHECK.md`.

| Beat | Claim (as narrated) | Verdict | Source |
|---|---|---|---|
| B00/B03 | 234 figure PNGs give 234 distinct MD5 hashes; 0 exact copies | TRUE (measured 2026-12-14) | md5 over index.json file_png entries, Medhavy/bio-art main c3387a9 |
| B00 | 184 figures reuse a drawing (33 groups at 2/255) | TRUE (measured) | bio-art-audit/out/summary.json; re-run on c3387a9 → out-2026-12-13/summary.json, identical |
| B02 | The reel said 16 figures were "pixel-identical" | TRUE | reel FACTCHECK.md row 5 (PARTIAL, Nov 2); original B06 narration |
| B04 | Closest pair differs by ~0.57/255 mean grey at 64 px | TRUE (measured) | dupdetect.distances() minimum off-diagonal, 2026-12-14 |
| B05 | Precision 69% at t=1,2,5; 63% at t=6; 25% at t=8 ("three of four wrong") | TRUE against the hand labels (measured, rounded); the hand labels are themselves noisy, see REPORT.md | summary.json calibration: 0.687/0.689/0.688/0.629/0.251 |
| B05 | Threshold set at 2, strict end of the flat part | TRUE | dupdetect.py THRESHOLD = 2.0; REPORT.md |
| B06 | Hand audit gave one drawing labels B and D; templates B and C each hold 2 drawings | TRUE (checked by eye) | bio-art-audit/out/disagree-fp.png, hand-template-B.png, hand-template-C.png |
| B07 | 49 molecule PNGs, 49 distinct MD5s; many near-identical; B06 rewritten, fact-check row 5 | TRUE | reel FACTCHECK.md rows 5, 5d; re-cut beat_sheet.json B06 (2026-12-04) |
| B08 | Code card shows dupdetect.py's distance core plus an md5 comparison | TRUE (simplified to fit) | dupdetect.py load()/distances(); md5 line is illustrative of the hash test run |
| B09 | Which test answers which question | JUDGMENT | framed as advice |

Reviewed by: ________  Date: ________
