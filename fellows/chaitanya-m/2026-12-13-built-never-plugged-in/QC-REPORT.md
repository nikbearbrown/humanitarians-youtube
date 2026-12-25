# VISUAL QC — Built, Finished, Never Plugged In

**Reel:** `claude-hai-built-never-plugged-in` · ai-explainer (finding video) · claude-hai · Bella
**Date:** 2026-12-13

| Cut | File | Resolution | Duration | Slots |
|---|---|---|---|---|
| 16:9 master | `claude-hai-built-never-plugged-in.mp4` | 3840×2160 @30 | 207.71s (3:27) | 14/14, no slates |
| 9:16 short | `short/claude-hai-built-never-plugged-in-short.mp4` | 1080×1920 @30 | 163.26s (2:43) | 12/12, no slates |

Every beat's source render probes 3840×2160 before compile; the master probes the same
after. No upscaling.

---

## The finding was re-traced before anything was built

This video asserts that nothing calls a subsystem — a claim with a shelf life. The
script's trace was ~2 months old, so all of it was re-run against `origin/main` @
`8774ac7` (2026-12-10) at build time.

**Half of it had expired.** The memory finding is dead — cancer/quantum clients exist
and physics development integrates Hub memory, recorded on `main` since 2026-11-09. The
author chose to drop that scene rather than reframe it, so this is a one-subsystem
video. The surviving concept-map finding passes all four of its checks, including the
script appendix's exact line reference. Full ledger: `SOURCES.md`.

Verified mechanically on the built sheet: the word "memory" appears **0** times in
narration, and no beat says "two subsystems".

## Defects found and fixed

| # | Sev | Beat | Rubric | Defect | Fix |
|---|---|---|---|---|---|
| 1 | **BLOCKER** | B05 (hero) | correctness | **The authored hero hold was destroyed twice, silently.** Kokoro emits only 1.15s for "And that's where it stops."; the author asked the silence sit a full second. Padding the mp3 puts the hold in the master clock — but re-running `generate_audio_kokoro.py` flattens it, and running it on `short/` flattens **the parent too**, because `short/mp3/` are symlinks and the write passes straight through. The sheet still read 2.95s while the file was 1.15s. | Re-padded; both sheets corrected; the symlink trap written into `BUILD-PROMPT.md` as a required post-audio step. **Verified in both cuts by pixel-differencing B05's held half — ≤0.04% change (16:9) and ≤0.02% (9:16), i.e. the blinking cursor and nothing else.** |
| 2 | MAJOR | B08 (hero) | canvas fill | The imbalance did not read at a glance — the author's explicit requirement. Unfilled slots at 0.06 opacity were invisible, items were pale, and at 3 columns the big pile was only 6 rows and occupied ~40% of the frame. | Unfilled slots 0.06 → 0.3 with a visible border; filled items given a solid ink border and darker glyphs; **columns 3 → 2 so 18 items become 9 rows and the pile towers**. The two piles now share a baseline and the ratio is instant. |
| 3 | MAJOR | B04, B05 | canvas fill | The shared pipeline lane was undersized to carry a hero shot — small boxes, a cramped bucket, a short gap stub. | Box type 32 → 40, arrows 56 → 74, bucket 230×118 → 320×164, gap stub 90 → 120 and heavier. |
| 4 | MINOR | B09, B10 | canvas fill | Path cards and reason cards sat at 0.25–0.3 base opacity and read as empty at t=0. | Raised to 0.5 and 0.55; the budget bar given a 0.35 floor. |
| 5 | MINOR | both `.srt` | — | Carried the cross-beat de-overlap fix from the previous reel. | 0 overlaps in both files. |

**Remaining: zero BLOCKER, zero MAJOR.**

## The two hero shots — verified, not assumed

**B05, the missing arrow.** The author: *"The whole video in one image… Let the silence
sit for a full second. Don't rush it."*

- B04's completed lane is carried over whole — review, gate, file in the bucket.
- The gap where the next arrow would be is drawn and never filled.
- After `holdFrom` **every animated value in the component is frozen**; the only live
  element is a blinking cursor.
- The silence is in the **audio**, so `compile.py`'s conform cannot trim it.

Measured pixel change across the held half: **0.04% / 0.04% / 0.00% / 0.04%** (16:9) and
**0.00% / 0.02% / 0.02%** (9:16). The hold holds.

**B08, the two piles.** *"Make the size difference obvious at a glance."* 18 items in 9
rows, dense with arrow glyphs, against a single item — bottom-aligned on a common
baseline so the ratio is read as height. The terracotta accent lands on *"changing it
breaks nobody"*, i.e. on the good news, not on the empty pile.

The third hero shot (the door with no corridor) went with the dropped scene.

## The literal search (B06)

Rendered as a real terminal, never stylised: two **code-scoped** commands, their verbatim
output with file and line numbers, their counts, and a header pinning the claim to
`origin/main @ 8774ac7 · 2026-12-10`. Code-scoping is load-bearing — an unscoped search
of the *other* subsystem's header returns 4 hits, not 1, and stating that as "one result"
is the exact error that produced the stale finding.

## Tone audit — the author's hardest constraint

> *"…reporting a useful measurement, not someone catching people out."*

Enforced structurally and verified mechanically:

| Check | Result |
|---|---|
| Blame-coded vocabulary anywhere | **2 occurrences, both inside B10** — the beat that asks "was the work wasted?" and answers "No." |
| Person-blaming constructions ("whoever", "they forgot", "the team didn't") | **0** |
| Build quality established before any absence | yes — B03 ends on the gate working, B04 is a success beat |
| Accent on good news rather than on the absence | yes — B08 |
| Recommendation is a decision, not a deletion | yes — B09 strikes "delete it" on screen |
| De-escalation beat present and unqualified | yes — B10, "No." standing alone |

B10 survives into the short, by instruction.

## Opening-state audit (t = beat start + 0.12s, output-side seek)

| Beat | 16:9 | Opens dressed? |
|---|---|---|
| B00 | 2.2%¹ | yes — chrome, title, greeting, composer |
| B01 | 12.3% | yes — the diagram fully drawn |
| B02 | 42.0% | yes — every row present, values pending |
| B03 | 35.1% | yes — review list drawn |
| B04 | 3.1% | yes — lane and empty bucket drawn |
| B05 | 4.3% | yes — B04's lane carried over whole |
| B06 | 32.3% | yes — terminal open, commit header set |
| B07 | 5.6% | yes — the phrase already set |
| B08 | 1.3% → fixed | yes — slot grid now visible at 0.3 (defect #2) |
| B09 | 12.1% | yes — three paths and the budget frame |
| B10 | 16.2% | yes — the question card already set |
| B11 | 12.8% | yes — artifact page open |
| B12 | 45.5% | yes — composer, prompt typing |
| B13 | 5.3% | yes — title set |

¹ Thin dark type on cream; low ink is correct. Frames were read, not just measured.

**No scene opens empty in either cut.**

## Rubric sweep

| Point | 16:9 | 9:16 |
|---|---|---|
| Edge bleed / clipping | pass | pass |
| Title-safe margins | pass | pass |
| Container overflow | pass | pass |
| Collision | pass | pass |
| Offscreen anchors | pass | pass |
| Legibility | pass | pass |
| Brand bug placement | pass — every beat; full size on B13 | pass |
| Aspect | 3840×2160 throughout | 1080×1920 throughout |
| Canvas fill | pass (fixes #2–#4) | pass |
| Opening state at t=0 | pass | pass |
| **Authored hold preserved** | **pass** | **pass** |

## Subtitles

| Cut | Cues | Coverage | Overlaps |
|---|---|---|---|
| 16:9 | 77 | 0.00–207.32s of 207.71s; all 14 beats | 0 |
| 9:16 | 60 | 0.00–158.39s of 163.26s; tail is the silent endcard | 0 |

The de-escalation appears as its own cue in both files ("so was the work wasted?").

## Sampling method

Output-side seek (`-i file -ss T -frames:v 1`) throughout. Input-side `-ss` snaps to
keyframes and batched `select='eq(n\,A)+…'` does not reliably preserve order — both have
mislabelled contact sheets earlier in this series. Anything load-bearing here (the hero
hold, the terminal, B08's imbalance) was confirmed with single-frame extractions.
