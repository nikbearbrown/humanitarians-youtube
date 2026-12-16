# CHECKS-REPORT — claude-hai-walker-weekly

16 beats: **15 SHOW / 1 justified-HOLD / 0 PUNT-flagged**

| Beat | Class | On-screen artifact |
|---|---|---|
| B00 | SHOW | cold open: the weekly-update question typed and answered (three output lines) |
| B01 | SHOW | hesitant writer: "The Mac fix: merged" corrected to "in review" |
| B02 | SHOW | requirements.txt on main, NVIDIA lines marked; the recorded failing install (two ERROR lines, exit 1) |
| B03 | SHOW | fix card: the three platform-marked lines from PR #2; Linux and Windows unchanged; 2 files |
| B04 | SHOW | the recorded Mac run (exit 0, onnxruntime only, imports OK, CoreML); the real test image and its RGBA cut-out |
| B05 | SHOW | branch, Issue #1, PR #2 with the GitHub mark; status card "nothing merged yet" |
| B06 | SHOW | gdd/commands/w4.md:27-31 verbatim; five columns land on their words; "UNKNOWN license: it does not ship" |
| B07 | SHOW | asset_gen.py lines for model, prompt, reference, cost; what it prints; the hand-kept table; long run → compaction → gone |
| B08 | SHOW | SKILL.md:92; "running total: none"; the search: 0 hits |
| B09 | SHOW | the proposed ledger flow, top to bottom |
| B10 | SHOW | two cards (labelled, visible) and who it is for |
| B11 | SHOW | 1 tool · 3 spec files · 0 new dependencies |
| B12 | SHOW | option A / option B; Approve → Build → PR |
| B13 | HOLD | verdict artifact: the recap lines |
| B14 | SHOW | Your Turn composer types the provenance prompt; it is read aloud and discussed |
| B15 | SHOW | title-restate outro |

**Teaching arc:**

| Item | Status | Where |
|---|---|---|
| FRAMEWORK | ✓ | B06: the GDD's one-row-per-asset rule, before the gap |
| WORKED EXAMPLE | ✓ | B02–B04: the real failing install, the diff, the real passing run and cut-out |
| FALSIFIABILITY | ✓ | B07: the 3D resume sidecar is named, not hidden; B08: the 0-hit search is shown |
| SCAFFOLDED TASK | ✓ | B14: fill the credits rows, UNKNOWN instead of guesses |
| BOOKENDS | ✓ | cold open, BLUF, verdict page, handoff, title outro |
| NO-SOURCE-NO-VERDICT | ✓ | every OBSERVED claim maps to evidence/ (FACTCHECK.md); the fix is PROPOSED (open PR), the ledger PROPOSED, the cap choice PENDING |

**Gates (16:9 master):**
- beat-lint: clean.
- GATE T: PASS (`TYPECHECK.md`). It first flagged two items, both fixed:
  - The B06 eyebrow ending on "for" was read as truncated. Renamed to "Next · the GDD rule".
  - On B10, the serif "W" of "Why it matters." sat 1 px outside the title-safe edge. The heading is now "Labels and budgets, in the open."
- Gate V: 32 frames, 0 BLOCKER / 0 MAJOR (`_qc/REPORT.md`).

**SKIN LINT warning, accepted:** "B15: outro is ChannelTitleOutro — OUTRO LAW wants ClaudeTitleOutro". The OUTRO LAW
text asks for a title restate with the handle beneath, and the LOGO LAW asks for the channel's mark full-size on the
outro card; its own fallback is "the channel handle as a clean wordmark in the Claude serif". `ChannelTitleOutro` with
`handleStyle='serif'` restates the title with "@HumanitariansAI" in the Claude serif. That is the handle form I chose for every
beat, in place of the logo image. It is the same outro composition as the earlier claude-hai films.
