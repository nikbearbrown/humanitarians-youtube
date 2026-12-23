# CHECKS-REPORT — label-errors

Written before the first compile, per PROOF GATE (ai-explainer/SKILL.md) and skills/make/nopunt/SKILL.md.
Beat sheet as supplied, plus the copy changes in FACTCHECK.md (BOUT pattern, B03 code, BVDT lines).

8 SHOW / 0 justified-HOLD / 0 PUNT-flagged

| beat | class | artifact |
|---|---|---|
| B00 | SHOW | ClaudeComposerAsk — cold open: the answer key can be wrong |
| B01 | SHOW | ClaudeComposerAsk — BLUF: wrong training labels / wrong test labels |
| B02 | SHOW | ClaudeComposerAsk — worked example: the flawed exam key |
| B03 | SHOW | ClaudeCodeBeat — `label_errors.py`, executed, measured output |
| B04 | SHOW | ClaudeComposerAsk — consequence: tuning to the key's mistakes |
| BVDT | SHOW | ClaudeVerdictArtifact — four-line verdict (textScale 1.3) |
| BHTF | SHOW | ClaudeComposerAsk — YOUR TURN: relabel 50 examples blind |
| BOUT | SHOW | HaiTitleOutro — title-restate outro, @HumanitariansAI |

Teaching arc: FRAMEWORK ✓ (B01) | WORKED EXAMPLE ✓ (B02, B03) | FALSIFIABILITY ✓ (BHTF — blind relabel measures your own label noise; B03 shows 8% of flags are NOT errors)
              SCAFFOLDED TASK ✓ (BHTF) | BOOKENDS ✓ (B00 / BVDT / BHTF / BOUT) | NO-SOURCE-NO-VERDICT ✗ (no on-screen SOURCE line; Northcutt et al. 2021 cited in FACTCHECK.md)

**Flagged to the author at the draft stop, not silently passed:** NO-SOURCE-NO-VERDICT ✗, plus the same
sheet-level deviations as sibling STEM reels (B01 is ClaudeComposerAsk not BrutalistHesitantWriter;
composer body beats; Amruta greeting rather than Liam; BHTF prompt not read verbatim).
