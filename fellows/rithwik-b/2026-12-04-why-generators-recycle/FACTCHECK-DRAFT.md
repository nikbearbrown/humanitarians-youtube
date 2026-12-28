# FACTCHECK — hai-why-generators-recycle (DRAFT — NOT SIGNED)

Status: **drafted by Claude, awaiting human review.** GATE F stays closed until a
person checks every row and renames this file to `FACTCHECK.md`.

| Beat | Claim (as narrated) | Verdict | Source |
|---|---|---|---|
| B00/B07 | 234 batch figures; 184 fall in 33 groups of near-identical drawings at threshold 2/255 | TRUE (measured) | bio-art-audit/out/summary.json, clusters.csv |
| B00/B04 | Largest group: one drawing for 29 figures | TRUE (measured) | clusters.csv, cluster size 29; checked by eye |
| B03 | Share in a repeated drawing: molecule 90%, protein 88%, tissue 85%, organelle 77%, cell 75% | TRUE (measured, rounded) | summary.json by_category: 44/49, 30/34, 44/52, 17/22, 15/20 |
| B04 | The 29-figure group includes a p53 timeline, phosphate on p53, an apoptosis map, a napkin-style cell, a broken DNA helix | TRUE | annotations/*.json short_description for cluster-0 members |
| B07/B08 | Method: 64×64 greyscale on white, mean absolute difference, threshold 2/255, every group checked by eye | TRUE | bio-art-audit/dupdetect.py; all-clusters-a.png, all-clusters-b.png |
| B08 | Code card is dupdetect.py's core | TRUE (trimmed to fit the card) | dupdetect.py load() and distances() |
| B02/B09 | Generators fall back on known shapes; when reuse is fine | JUDGMENT | framed as explanation and advice |

Reviewed by: ________  Date: ________
