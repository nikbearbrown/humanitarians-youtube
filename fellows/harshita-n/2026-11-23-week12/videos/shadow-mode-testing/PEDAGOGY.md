# PEDAGOGY — Shadow Mode: Testing an AI Feature Before Anyone Sees It
# (claude-liam ai-explainer, native 9:16)

Narration sign-off for `shadow-mode-testing`. Full script below, in beat
order, followed by the register/law check. Audio is already generated
(Kokoro af_bella); timings below are the REAL measured durations.

**Status: DRAFT, standalone-verified, awaiting user approval.** Audio
generated. Gate L (`./art scenes`) run before drafting — see
`beat_sheet.json` → `metadata.lane_histogram_plan`. All components
(`ClaudeComposerAsk916`, `FormACard916` ×3, `ClaudeTitleOutro916`) confirmed
RENDERABLE 9:16; zero new components authored. Every beat was
standalone-rendered at its REAL (Kokoro-measured) 50%/85% sample frames and
measured against the real `final_frame_check.analyze_frame()` function
before this sign-off — see FILL-THE-CANVAS below.

**Important build note:** native 9:16. Build with NO `--height` flag
(default 2160) — the confirmed-working precedent from this session's prior
9:16 reels.

**Refined reveal-timing finding this reel (important correction to the
`designing-consent-for-training` note):** the REAL hard constraint on
`FormACard916`'s line count isn't primarily about settle time after a
line's reveal cue — it's that the cue itself (`appearAt = APPEAR_START +
i*LINE_STRIDE = 8 + i*20`, for the i-th `lines` ENTRY) must fire BEFORE
the sample frame at all. This reel's B02 hit this directly: an 8-line
draft had its last cue at frame 148, one frame AFTER the 50%-sample frame
(145) — so at the sample, the last entry was invisible (opacity 0),
producing a genuine MAJOR underfill (53%) at the 50% sample even though
the 85% sample (where the cue had long since fired and settled) measured a
healthy 60%. Cutting to 7 lines (last cue at 128, 17 frames of margin
before the 145 sample) fixed it cleanly and identically at both samples
(58.6%). Separately, B03 confirmed that once a cue HAS fired, settle to
full visual stability is fast — only 11 frames of margin (cue at 88,
sample at 99) was already enough for an identical reading at both the 50%
and 85% samples. **Practical rule going forward:** keep the LAST line's cue frame
(`8 + (L-1)*20`) comfortably (≥15 frames) before the 50%-sample frame —
treat anything closer than that as a real risk, not a safe-to-skip margin.

---

## Full narration script

### OPEN

**B00** · bookend · 8.38s (real)
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: shadow mode, testing an AI feature before anyone sees it.

*(On-screen `ClaudeComposerAsk916` command/output text and `segment` title
differ from the narration line above — standard practice for this
component; see FILL-THE-CANVAS below for the final on-screen copy.)*

### SETUP

**B01** · remotion · 14.06s (real)
> Before a new AI feature ever reaches a real user, it can run silently in the background. Real traffic, real questions — comparing its answers to whatever's already live, with nobody seeing the new version yet.

### POINT

**B02** · remotion · 9.66s (real)
> This lets teams catch bad behavior at scale, on real messy data, before a single person is ever affected — the opposite of 'ship it and see what breaks.'

### TAKEAWAY

**B03** · remotion · 6.63s (real)
> Here's the takeaway: the safest place to find out if an AI feature works is before anyone's actually using it.

### CLOSE

**B04** · bookend (outro) · 5.33s (real)
> Shadow Mode: Testing an AI Feature Before Anyone Sees It. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (plan est) | Seconds (real, Kokoro) |
|---|---|---|---|---|
| Open | B00 | 20 | 8 | 8.38 |
| Setup | B01 | 36 | 10 | 14.06 |
| Point | B02 | 27 | 15 | 9.66 |
| Takeaway | B03 | 20 | 9 | 6.63 |
| Close | B04 | 13 | 5 | 5.33 |
| **Total** | **5** | **116** | **47 (0:47)** | **44.1 (0:44)** |

B01's real duration (14.06s) ran noticeably longer than its 10s estimate —
this beat's narration is denser/more clause-heavy than this session's
typical quick-pace style. Total real runtime (~44s) still lands close to
the user's ~50s target.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk916`; the ask
  lands answered (`output`: "Because a new feature can run silently in the
  background on real traffic and real questions, before anyone ever sees
  it." / "It compares its answers to whatever's already live, so nobody is
  affected while it's still being evaluated." / "That lets teams catch bad
  behavior at scale, on real messy data, before a single real user is ever
  exposed to it.").
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  No `BrutalistHesitantWriter916` BLUF beat — same deliberate omission as
  every other user-specified-exact-beat-count reel this session.
- **ASK→RESULT LAW** — N/A. No generated Manim/chart visual requiring a
  prompt-shown step first; every body beat is a static `FormACard916`
  concept card.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI appears ONLY
  in the two bookend beats (B00, B04). Every middle beat (B01–B03)
  illustrates the concept generically.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied. Every beat's `shot.show` block
  names concrete on-screen events (lines typing in).
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel.
- **REBUILD LAW** — N/A. No real-world figure, chart, or statistic is
  rebuilt from a source — every example is generic/illustrative.
- **DOUBLE-CHECK LAW** — see FACTCHECK.md. No real company, product, or
  incident is named or implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ verified against real standalone renders at the
  REAL Kokoro-measured sample frames. Final shipped props and measured
  fill:
  - **B00** (`ClaudeComposerAsk916`): `segment` kept short ("Testing in
    Shadow Mode," 23 chars) to avoid the found edge-bleed bug documented
    on prior reels this session. 62.2% fill at both frames 126 (50% of
    251.4 real frames) and 214 (85%).
  - **B01** (`FormACard916`, 9 lines, ending "and nobody at risk."): 62.8%
    fill at frames 211/298 (50%/85% of 421.8 real frames) — an initial
    8-line draft measured 58.5% (clean but thinner margin); a 9th line was
    added and re-verified identical at both samples.
  - **B02** (`FormACard916`, 7 lines, ending "That's the whole idea."):
    58.6% fill at frames 145/246 (50%/85% of 289.8 real frames) — see the
    reveal-timing finding above: an initial 6-line draft underfilled
    (48%, pure density), and an 8-line attempt to fix it instead
    introduced a genuine reveal-timing failure (53% at the 50% sample
    because the last line's cue hadn't fired yet, vs. 59.6% at 85% once
    it had) — 7 lines was the value that cleared BOTH the density floor
    and the timing constraint.
  - **B03** (`FormACard916`, 5 lines, ending "actually using it."): 60.4%
    fill at frames 99/169 (50%/85% of 198.9 real frames) — confirmed fully
    settled with only 11 frames of margin after the last line's cue.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied. B04 uses `ClaudeTitleOutro916`
  with the full title restated verbatim (confirmed to wrap cleanly, no
  edge-bleed, 64.2% fill) and `slug` set.
- **VISUAL QC LAW / GATE V** — pre-verified for all 4 at-risk beats (see
  FILL-THE-CANVAS above); full-reel Gate V still pending the real
  `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat — same reasoning as the EXECUTIVE-SUMMARY LAW gap above.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the mechanism (silent
  background comparison against the live version) before B02 states the
  payoff (catching bad behavior at scale).
- **Worked example** — ⚠ **not satisfied, by design.** No named real-world
  example — every illustration is generic/hypothetical, consistent with
  every other short explainer this session.
- **Generalization beyond the single example** — ✓ B03 generalizes to a
  portable principle ("the safest place to find out if a feature works is
  before anyone's actually using it").
- **Falsifiability** — ✗ **not present**, same genre-level omission flagged
  on every reel this session (`deep-explainer`-only requirement).
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap.
- **Bookends** — ⚠ partial, same pattern as every other 5-beat reel this
  session.
- **No-source-no-verdict** — ✓ satisfied. See FACTCHECK.md: no real-world
  fact or named product requires sourcing.

**VERDICT: pending user approval.** Script structure, pacing, visual-polish
standalone pre-verification (incl. a refined understanding of the
reveal-timing constraint), and ILLUSTRATE/FILL-THE-CANVAS LAW compliance
are drafted and ready for sign-off.

**Note on scope:** two items are flagged open, consistent with every other
exact-beat-count reel this session: (1) no `BrutalistHesitantWriter916`
executive-summary beat and (2) no "Your Turn" handoff beat (both because
the brief's fixed 5-beat structure left no room for either).
