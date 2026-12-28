# PEDAGOGY — Why "Are You Sure?" Isn't Enough for AI Actions
# (claude-liam ai-explainer, native 9:16)

Narration sign-off for `are-you-sure-isnt-enough`. Full script below, in
beat order, followed by the register/law check. Audio is already
generated (Kokoro af_bella); timings below are the REAL measured
durations.

**Status: DRAFT, standalone-verified, awaiting user approval.** Audio
generated. Gate L (`./art scenes`) run before drafting — see
`beat_sheet.json` → `metadata.lane_histogram_plan`. All components
(`ClaudeComposerAsk916`, `FormACard916` ×3, `ClaudeTitleOutro916`)
confirmed RENDERABLE 9:16; zero new components authored. Every beat was
standalone-rendered at its REAL (Kokoro-measured) 50%/85% sample frames
(or the native composition's own settled frame, where real duration
exceeds native — see render-timing note below) and measured against the
real `final_frame_check.analyze_frame()` function before this sign-off —
see FILL-THE-CANVAS below.

**Important build note:** native 9:16. Build with NO `--height` flag
(default 2160) — the confirmed-working precedent from this session's
prior 9:16 reels.

**Render-timing note:** B00 (real 7.38s < native `ClaudeComposerAsk916`
15s) and B04 (real 4.37s < native `ClaudeTitleOutro916` 6s) fall in the
truncating regime, tested at 50%/85% of their own real frame counts
(111/188 for B00; 66/111 for B04). B01–B03 (`FormACard916`, real
10.5–15.6s ≫ native 300-frame/10s cap) fall in the freeze-extending
regime, tested at the native composition's own settled last frame (295).

**New finding this reel (consistent with `cold-start-problem`'s discovery
on the 16:9 `FormACard`, now confirmed on the 9:16 `FormACard916` too):**
`FormACard916`'s auto-fit sizes its font from `heightBudget / (R *
CSS_LEADING)`, where `R` (total rows) and `gapTotal` both grow with
`lines.length` (confirmed by reading `FormACard916.tsx` lines ~79–88 —
identical mechanism to the 16:9 component). All three body beats'
original 6-line drafts underfilled (53.6%, 47.8%, 50.7%). Consolidating to
5 lines fixed B02 and B03 immediately (59.8%, 63.4%), but B01's first
5-line attempt barely moved (52.5%) — because its first line ("A single
confirmation dialog works great for one action —", 60 chars) was
disproportionately long relative to the others, triggering the same
width-clamp bottleneck documented on `designing-consent-for-training` and
`agent-error-messages`. Rebalancing B01's 5 lines to a consistent ~25–35
char length fixed it cleanly (59.6%). **Practical rule, now confirmed
across both 16:9 and 9:16 variants of this component:** when a
`FormACard`/`FormACard916` beat underfills, check BOTH line count (fewer
is usually fuller) AND per-line length balance (no single disproportionately
long row) — either one alone can cause the width-clamp or line-count
penalty to dominate.

---

## Full narration script

### OPEN

**B00** · bookend · 7.38s (real)
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: why 'are you sure?' isn't enough for AI actions.

*(On-screen `ClaudeComposerAsk916` command/output text and `segment` title
differ from the narration line above — standard practice for this
component; see FILL-THE-CANVAS below for the final on-screen copy.)*

### SETUP

**B01** · remotion · 15.62s (real)
> A single confirmation dialog works great for one action. Delete this file? Yes or no — that's it, clearly understood. But an AI agent often isn't doing just one thing. It's running a whole chain of steps, one leading straight into the next.

### POINT

**B02** · remotion · 14.19s (real)
> So what does 'are you sure?' actually mean before five linked steps happen at once? It doesn't tell you what you're really agreeing to. You're approving the entire chain blind, with zero visibility into any individual step along the way.

### TAKEAWAY

**B03** · remotion · 10.50s (real)
> Here's the takeaway: confirming once isn't consent to everything that happens next. A single 'yes' can't stand in for five separate decisions you never actually got to see.

### CLOSE

**B04** · bookend (outro) · 4.37s (real)
> Why "Are You Sure?" Isn't Enough for AI Actions. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (real, Kokoro) |
|---|---|---|---|
| Open | B00 | 19 | 7.38 |
| Setup | B01 | 43 | 15.62 |
| Point | B02 | 40 | 14.19 |
| Takeaway | B03 | 28 | 10.50 |
| Close | B04 | 12 | 4.37 |
| **Total** | **5** | **142** | **52.06 (0:52)** |

Lands close to the brief's "50-second" target.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk916`; the ask
  lands answered (one dialog works for one action, but an agent runs a
  chain; confirming once gives no per-step visibility; a single "yes"
  isn't consent to everything that follows).
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  No `BrutalistHesitantWriter916` BLUF beat — same deliberate omission as
  every other user-specified-exact-beat-count reel this session.
- **ASK→RESULT LAW** — N/A. No generated Manim/chart visual requiring a
  prompt-shown step first; every body beat is a static `FormACard916`
  concept card.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI appears ONLY
  in the two bookend beats (B00, B04). Every middle beat (B01–B03)
  illustrates the concept generically (no real named product named).
- **SHOW-DON'T-TELL LAW** — ✓ satisfied. Every beat's `shot.show` block
  names concrete on-screen events (lines typing in).
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel.
- **REBUILD LAW** — N/A. No real-world figure, chart, or statistic is
  rebuilt from a source — the confirmation-dialog example is generic.
- **DOUBLE-CHECK LAW** — see FACTCHECK.md. No real company, product, or
  incident is named or implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ verified against real standalone renders at the
  correct sample frames for each beat's regime (see render-timing note
  above). Final shipped props and measured fill:
  - **B00** (`ClaudeComposerAsk916`): `segment` "Are You Sure Isn't
    Enough" (25 chars, kept short to avoid the found `ClaudeComposerAsk`
    segment edge-bleed bug documented on prior reels this session).
    59.30%/59.36% fill at frames 111/188 (50%/85% of 221 real frames) —
    clean, essentially fully settled.
  - **B01** (`FormACard916`, 5 lines, ending "...a whole chain of steps,
    not one."): an initial 6-line draft measured 53.6% (MAJOR underfill).
    A first 5-line consolidation barely moved it (52.5%) because its
    first line was disproportionately long (60 chars) relative to the
    rest — rebalancing all 5 lines to a consistent ~25–35 char length
    fixed it: re-verified at 59.63% — clean.
  - **B02** (`FormACard916`, 5 lines, ending "...the whole chain blind."):
    initial 6-line draft measured 47.8% (the worst of the three). Fixed
    by consolidating to 5 balanced-length lines. Re-verified at 59.81% —
    clean.
  - **B03** (`FormACard916`, 5 lines, ending "...never actually saw."):
    initial 6-line draft measured 50.7%. Fixed the same way. Re-verified
    at 63.38% — clean.
  - **B04** (`ClaudeTitleOutro916`): full 49-char title restated verbatim
    ("Why \"Are You Sure?\" Isn't Enough for AI Actions"), confirmed to
    wrap cleanly to three lines with no edge-bleed, 60.93% fill, identical
    at both sample frames — clean, fully settled.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied. B04 uses `ClaudeTitleOutro916`
  with the full title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — pre-verified for all 3 at-risk beats (see
  FILL-THE-CANVAS above, two fix cycles on B01 and one each on B02/B03);
  full-reel Gate V still pending the real `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat — same reasoning as the EXECUTIVE-SUMMARY LAW gap above.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the familiar baseline (one
  dialog, one action) before B02 states the mismatch (one dialog, a whole
  chain).
- **Worked example** — ⚠ **not satisfied, by design.** No named real-world
  example — every illustration is generic/hypothetical, consistent with
  every other short explainer this session.
- **Generalization beyond the single example** — ✓ B03 generalizes to a
  portable principle ("confirming once isn't consent to everything that
  happens next").
- **Falsifiability** — ✗ **not present**, same genre-level omission flagged
  on every reel this session (`deep-explainer`-only requirement).
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap.
- **Bookends** — ⚠ partial, same pattern as every other 5-beat reel this
  session.
- **No-source-no-verdict** — ✓ satisfied. See FACTCHECK.md: no real-world
  fact or named product requires sourcing.

**VERDICT: pending user approval.** Script structure, pacing,
visual-polish standalone pre-verification (confirming the line-count AND
line-balance underfill mechanism applies identically to `FormACard916`),
and ILLUSTRATE/FILL-THE-CANVAS LAW compliance are drafted and ready for
sign-off.

**Note on scope:** two items are flagged open, consistent with every other
exact-beat-count reel this session: (1) no `BrutalistHesitantWriter916`
executive-summary beat and (2) no "Your Turn" handoff beat (both because
the brief's fixed 5-beat structure left no room for either).
