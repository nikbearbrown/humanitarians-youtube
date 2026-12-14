# VISUAL QC — Built, Finished, Never Plugged In (condensed cut)

**Reel:** `claude-hai-never-plugged-in-condensed` · ai-explainer (finding video) · claude-hai · Bella
**Date:** 2026-12-13

| Cut | File | Resolution | Duration | Slots |
|---|---|---|---|---|
| 16:9 master | `claude-hai-never-plugged-in-condensed.mp4` | 3840×2160 @30 | 149.43s (2:29) | 13/13, no slates |
| 9:16 short | `short/claude-hai-never-plugged-in-condensed-short.mp4` | 1080×1920 @30 | 153.93s (2:34) | 14/14, no slates |

Every beat's source render probes 3840×2160 before compile; the master probes the same
after. No upscaling.

A longer cut of the same finding lives at `../claude-hai-built-never-plugged-in/` (3:27).
Both are current, by the author's decision. They share components, so they are visually
identical and differ only in pacing.

---

## The finding was re-traced before building

Re-run against `origin/main` @ `8774ac7` (2026-12-10), not taken from the script:
`concept-maps/verified` → 1 hit, the write at `s3.ts:166`; `writeVerifiedMap` → 1 caller
at `route.ts:81`; `s3.ts` exports no reader; the pending gate returns 400 forty lines
before the write.

**The condensed script's memory half was re-verified and is still false** — physics
development's `memory-client.ts` calls `/api/memory/stm` and `/api/memory/profile`, and
cancer/quantum clients exist. Dropped for the second time today, on the author's
instruction. Ledger and the reason the hub-side grep can't settle it: `SOURCES.md`.

## Defects found and fixed

| # | Sev | Beat | Rubric | Defect | Fix |
|---|---|---|---|---|---|
| 1 | **MAJOR** | B01 | show-block not delivered | The beat promised the script's Scene 1 image — *"every arrow fades out, leaving the boxes floating alone"* — and the zero. The reused `ClaudeHaiTidyDiagram` has fixed-opacity arrows and renders no caller counts, so **neither happened**: the narration said "one box had nobody" while the screen showed an unchanged diagram. | Added two **optional** props, `fadeArrows` and `zeroBox`, both defaulting off so the 3:27 cut renders byte-identically. Arrows now fade on "a duller question"; boxes with callers take a tick and the one without takes a terracotta **0**. Verified across four frames: present → fading → gone → zero. |
| 2 | — | B04 | — | (Carried forward, not a new defect.) The hero silence is padded into the mp3 and would be destroyed by any audio regeneration — including one run in `short/`, because those mp3s are symlinks. **No regeneration was needed for this short** (nothing was dropped, so no outro rewrite), and the hold was re-verified intact after `align.py`. |

**Remaining: zero BLOCKER, zero MAJOR.**

## The surviving hero shot

**B04, the missing arrow.** The author asked that both hero shots land in silence and
each sit a beat. The door-with-no-corridor shot was cut with the memory half — it had
nothing true left to show — so this is the one that remains, and it gets the full
treatment: B03's completed lane carried over, the gap drawn and never filled, every
animated value frozen after `holdFrom`, and **2.0s of authored silence padded into the
audio** so the conform cannot trim it back to the two spoken words.

Measured pixel change across the held portion:

| | to 0.64/0.68 | to 0.78/0.84 | to 0.92/0.96 |
|---|---|---|---|
| 16:9 | 0.04% | 0.00% | 0.04% |
| 9:16 | 0.00% | 0.02% | 0.02% |

Only the blinking cursor registers. **The hold holds in both cuts.**

## The literal search (B05)

A real terminal: two **code-scoped** commands, verbatim output with file and line
numbers, both counts reading **1**, and a header pinning the claim to
`origin/main @ 8774ac7 · 2026-12-10`. Not stylised into a graphic.

The script asks for the result count `1` on both searches; that is satisfied by the two
concept-map searches (one hit for the path, one caller for the writer) without the
dropped memory search. Code-scoping is load-bearing — unscoped, the dropped subsystem's
header returns 4, three of them documentation.

## Tone audit

| Check | Result |
|---|---|
| Blame-coded vocabulary anywhere | **2, both inside B09** — the beat that asks "so was the work wasted?" and answers "No." |
| Person-blaming constructions | **0** |
| Build quality established before any absence | yes — B02 ends on the gate working; B03 is a success beat |
| Accent on the good news, not the absence | yes — B07 |
| Ask is a decision, not a deletion | yes — B08 strikes "delete it" on screen |
| Closing beat present and unqualified | yes — B09, "No." standing alone, plus the twenty-minute closer |

## Content excluded by instruction

Verified **0** occurrences in narration and **0** in on-screen props for each:

| Excluded | Why |
|---|---|
| "memory" | the dropped half |
| "two boxes" / "both finished" / "neither connected" | one finding, not two |
| "door" / "corridor" | the hero shot that went with the memory half |
| cookie-keyed local memory, "10 turns" | author: do not pull back from the appendix |
| longer diagram-versus-reality framing | author: this is the condensed cut — Scene 1 stays one beat |

(These appear only in `metadata.note`, which is build documentation and never renders.)

## Opening-state audit (t = beat start + 0.12s, output-side seek)

| Beat | ink | Opens dressed? |
|---|---|---|
| B00 | 2.1%¹ | yes — chrome, title, greeting, composer |
| B01 | 12.2% | yes — the diagram fully drawn, arrows present |
| B02 | 35.1% | yes — review list drawn |
| B03 | 3.1% | yes — lane and empty bucket |
| B04 | 4.1% | yes — B03's lane carried over whole |
| B05 | 32.3% | yes — terminal open, commit header set |
| B06 | 4.6% | yes — the phrase already set |
| B07 | 3.3% | yes — both piles framed, slots visible |
| B08 | 12.2% | yes — three paths and the budget frame |
| B09 | 10.7% | yes — the question card already set |
| B10 | 45.2% | yes — artifact page open |
| B11 | 2.0%¹ | yes — composer, prompt typing |
| B12 | 2.0%¹ | yes — title set |

¹ Thin dark type on cream; low ink is correct. Frames were read, not just measured.
**No scene opens empty.**

## Rubric sweep

| Point | 16:9 | 9:16 |
|---|---|---|
| Edge bleed / clipping | pass | pass |
| Title-safe margins | pass | pass |
| Container overflow | pass | pass |
| Collision | pass | pass |
| Offscreen anchors | pass | pass |
| Legibility | pass | pass |
| Brand bug placement | pass — every beat; full size on B12 | pass |
| Aspect | 3840×2160 throughout | 1080×1920 throughout |
| Canvas fill | pass | pass |
| Opening state at t=0 | pass | pass |
| Show block delivered | pass (fix #1) | pass |
| Authored hold preserved | **pass** | **pass** |

## The short: no cuts, as predicted

```
[short] parent reel: 13 beats · 149.4s (2:29.4) · Shorts cap 3:00
[short] under the cap → full reformat, no beats cut
[short] 14 beats · ~153.9s (2:33.9) OK
[short] dropped: none · silent endcard 4.5s
```

`shorts.py` attempted **no trimming** — the source is already well under the cap, so it
took the full-reformat path. All 13 beats survive, the hero shot and the closing beat
included. The only addition is the silent endcard, regenerated on the cream ground
(`shorts.py` hardcodes dark, which is wrong for a fidelity palette; verified
`(243,235,221)`). Because nothing was dropped there was no outro rewrite, hence no audio
regeneration, hence no risk to B04's padded hold.

## Subtitles

| Cut | Cues | Coverage | Overlaps |
|---|---|---|---|
| 16:9 | 58 | 0.00–149.04s of 149.43s; all 13 beats | 0 |
| 9:16 | 58 | 0.00–149.04s of 153.93s; tail is the silent endcard | 0 |

Excluded terms absent from both subtitle files.

## Sampling method

Output-side seek (`-i file -ss T -frames:v 1`) throughout. Input-side `-ss` snaps to
keyframes and batched `select='eq(n\,A)+…'` does not reliably preserve order — both have
mislabelled contact sheets earlier in this series. The hero hold, the B01 arrow fade and
the terminal were each confirmed with single-frame extractions.
