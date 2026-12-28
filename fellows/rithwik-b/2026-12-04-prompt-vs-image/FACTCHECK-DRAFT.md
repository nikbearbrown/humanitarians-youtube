# FACTCHECK — hai-prompt-vs-image (DRAFT — NOT SIGNED)

Status: **drafted by Claude, awaiting human review.** GATE F stays closed until a
person checks every row and renames this file to `FACTCHECK.md`.

| Beat | Claim (as narrated) | Verdict | Source |
|---|---|---|---|
| B00/B04 | Hand audit of 49 molecule/drug figures: 0 useful, 7 partially useful, 39 not useful, 3 incorrect | TRUE | bio-art/audit-molecule-drug-figures.md full table |
| B03 | Mismatch repair prompt asked for a four-step labelled process; result is generic strands, one arrow, no labels | TRUE | annotation for ...-445988; audit row 21; figure PNG |
| B03 | The same drawing was used for 6 figures (5 other prompts) | TRUE (measured) | clusters.csv: cluster size 6 |
| B05 | Hand labels gave one drawing both B and D, another both A and E; hand templates B and C each hold 2+ drawings | TRUE (checked by eye) | bio-art-audit/out/disagree-fp.png, hand-template-B.png, hand-template-C.png |
| B05 | 44 of 49 molecule figures repeat a drawing | TRUE (measured) | summary.json by_category.molecule |
| B07 | Disagreements: 42 pairs joined by script / split by hand; 168 joined by hand / split by script; script right in every group checked | TRUE (measured + checked by eye) | bio-art-audit/out/disagreements.json; contact sheets |
| B08 | Audit row 21 shown on the card | TRUE (columns trimmed to fit) | audit-molecule-drug-figures.md line 60 |
| B09 | When to grade by hand vs measure first | JUDGMENT | framed as advice |

Reviewed by: ________  Date: ________
