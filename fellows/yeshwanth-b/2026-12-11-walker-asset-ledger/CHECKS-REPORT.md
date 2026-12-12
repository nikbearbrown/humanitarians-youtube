# CHECKS-REPORT — claude-hai-walker-asset-ledger

16 beats: **15 SHOW / 1 justified-HOLD / 0 PUNT-flagged**

| Beat | Class | On-screen artifact |
|---|---|---|
| B00 | SHOW | cold open: the question typed in the Claude composer; "Built." "Tested." "Here's the proof." |
| B01 | SHOW | hesitant writer types three lines cleanly, no strike-through (prompt rule 5) |
| B02 | SHOW | asset-gen/SKILL.md:92 beside gdd/commands/w4.md:27-29 |
| B03 | SHOW | asset_gen.py:75-76 and ledger.py:14; line 1 of the real ledger, one field per row, each key lit as it is named |
| B04 | SHOW | `python3 asset_gen.py ledger`: the 4 real table rows and "Total spend: 51¢ across 5 paid calls" |
| B05 | SHOW | w4.md:31-34, g1.md:12-16, SKILL.md:113: the GDD reads the ledger; License stays UNKNOWN until a person confirms |
| B06 | SHOW | 1 new file (ledger.py, 106 lines), 6 edited (+80 −9), 0 new dependencies; diffstat.txt:8-9; RECORD.md:78 |
| B07 | SHOW | edge_cases.txt scrolls with its line numbers to "19 checks passed"; 60 parallel lines, all valid JSON |
| B08 | SHOW | the publish matrix (Godot / Bevy / Babylon × Claude / Codex), 6 / 6; mac_install.txt and the real rembg in → out |
| B09 | SHOW | end-to-end: published test game → `/gdd w4` → 11b-art.md:101-106 and decisions.md:9-11 |
| B10 | SHOW | asset_gen.py:417 and the rig-timeout record at 55¢, same as the GLB |
| B11 | SHOW | "Tests ran offline · 0 paid credits used"; the 2¢ live check, RECORD.md:159-160 |
| B12 | SHOW | Record → Test → PR; Issue #3 with the GitHub mark; the evidence folder listing |
| B13 | HOLD | verdict artifact: the recap lines |
| B14 | SHOW | Your Turn composer types the ledger prompt; two "look for" lines |
| B15 | SHOW | title-restate outro, @HumanitariansAI in the Claude serif |

**Teaching arc:**

| Item | Status | Where |
|---|---|---|
| FRAMEWORK | ✓ | B02: the GDD's sources-and-licenses columns, and where the cost lives today |
| WORKED EXAMPLE | ✓ | B03–B05: one real ledger record, the real `ledger` command output, the GDD lines that read it |
| FALSIFIABILITY | ✓ | B07–B10: every test output on screen with its line numbers; B11: paid providers simulated offline, the 2¢ live check named as next |
| SCAFFOLDED TASK | ✓ | B14: the ledger prompt with two things to look for |
| BOOKENDS | ✓ | cold open, BLUF, verdict page, handoff, title outro |
| NO-SOURCE-NO-VERDICT | ✓ | 510 on-screen code lines and table cells checked verbatim against their files (`make_docs.py`); `FACTCHECK.md` maps every number |

**Gates (16:9 master):**
- beat-lint: clean.
- GATE T: PASS (`TYPECHECK.md`).
- Gate V: 32 frames, 0 BLOCKER / 0 MAJOR (`qc/REPORT-16x9.md`). B15 first sampled at 48 % fill; the title-to-handle spacing was raised (`gap`) and it passes.

**Gates (9:16 master):**
- beat-lint: clean.
- GATE T: PASS (`TYPECHECK-vertical.md`). It first flagged two items, both fixed:
  - B01: the portrait writer lines were 18 words with arrow glyphs below the size floor. The portrait BLUF is now 12 words, no arrows (`make_vertical.py`, `PORTRAIT_BLUF`).
  - B09: a full-width terracotta flow box read as accent text. Portrait flows have no highlighted box.
- Gate V: 32 frames, 0 BLOCKER / 0 MAJOR (`qc/REPORT-9x16.md`). B13 and B15 first sampled under the fill floor; B13 now carries the fuller sourced recap lines and B15 a wider spacing (`gapP`).

**Frames read by eye:** every page of every beat in both exported masters. Every visible value matches its cited line;
the ledger content (B03, B04, B09) is legible at 9:16. Rule-2 words and the surname do not appear in any frame,
beat sheet or generated doc (`make_docs.py` scans them).

**SKIN LINT warnings, accepted:**
- "B15: outro is ChannelTitleOutro — OUTRO LAW wants ClaudeTitleOutro" (both cuts). `ClaudeTitleOutro` carries the
  @NikBearBrown handle and mascot; `ChannelTitleOutro` with `handleStyle='serif'` restates the title with
  "@HumanitariansAI" in the Claude serif, the same outro as the earlier claude-hai films.
- "B00: cold open is 'ClaudeComposerAsk916' — COLD OPEN LAW wants ClaudeComposerAsk" (9:16 only). The 916 variant is
  the portrait composition of the same cold open.
