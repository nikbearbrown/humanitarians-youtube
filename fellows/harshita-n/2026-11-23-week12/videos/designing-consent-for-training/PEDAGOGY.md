# PEDAGOGY — Designing Consent for 'This Conversation May Be Used to Train Our Models'
# (claude-liam ai-explainer, native 9:16)

Narration sign-off for `designing-consent-for-training`. Full script below,
in beat order, followed by the register/law check. Audio is already
generated (Kokoro af_bella); timings below are the REAL measured durations.

**Status: DRAFT, standalone-verified, awaiting user approval.** Audio
generated. Gate L (`./art scenes`) run before drafting — see
`beat_sheet.json` → `metadata.lane_histogram_plan`. All components
(`ClaudeComposerAsk916`, `FormACard916` ×3, `ClaudeTitleOutro916`) confirmed
RENDERABLE 9:16; zero new components authored. Every beat was
standalone-rendered at its REAL (Kokoro-measured) 50%/85% sample frames and
measured against the real `final_frame_check.analyze_frame()` function
before this sign-off — see FILL-THE-CANVAS below.

**Framing note (per explicit request):** this reel is deliberately generic/
illustrative. No real company, product, or actual published policy is named
or implied anywhere — the "line in the terms" is a hypothetical composite of
how AI products commonly handle this disclosure, not a quote or paraphrase
of any specific real policy. See FACTCHECK.md.

**Important build note:** native 9:16. Build with NO `--height` flag
(default 2160) — the confirmed-working precedent from this session's prior
9:16 reels.

**Two component findings carried over / confirmed this reel:**
1. `ClaudeComposerAsk`/`ClaudeComposerAsk916`'s `segment` title div has no
   `maxWidth`/auto-fit (found on `paradox-of-choice-ai`). Avoided here by
   keeping the on-screen `segment` short ("Designing Real Consent," 23
   chars) rather than the full reel title.
2. `ClaudeTitleOutro916`'s title DOES have a working `maxWidth` + natural
   wrap (confirmed this reel) — the full, long reel title ("Designing
   Consent for 'This Conversation May Be Used to Train Our Models'," 74
   chars) was standalone-rendered and wraps cleanly to 5 lines with no
   edge-bleed, 67.5% fill. So the outro correctly carries the EXACT title
   per OUTRO LAW, even though the cold-open's `segment` prop cannot.
3. **New finding this reel — `FormACard916`'s reveal-timing margin is
   larger than previously assumed.** `ai-test-drive-mode`'s investigation
   derived a conservative rule (`L <= 1 + (0.5*real_frames - 28)/20`,
   assuming ~20 frames of spring-settle after the last line's reveal cue).
   This reel tested that assumption directly: a 6-line (B03, L=6) and
   9-line (B02, L=9) card were both measured IDENTICAL at the 50% and 85%
   sample frames (proving full settle well before the 50% point even when
   the conservative rule would have flagged them as too dense). The spring
   (`damping:30, stiffness:170, mass:0.7`, overdamped, no oscillation)
   settles faster in practice than the conservative rule assumed. Treat the
   old rule as a safe floor for a first pass, but don't stop there — if the
   predicted-safe line count still leaves fill uncomfortably close to the
   55% floor, test ONE more line and re-measure at the real sample frames
   before concluding the content is as dense as it can safely go.

---

## Full narration script

### OPEN

**B00** · bookend · 9.05s (real)
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: designing consent for 'this conversation may be used to train our models.'

*(On-screen `ClaudeComposerAsk916` command/output text and `segment` title
differ from the narration line above — standard practice for this
component; see FILL-THE-CANVAS below for the final on-screen copy.)*

### SETUP

**B01** · remotion · 10.65s (real)
> Almost every AI product has a line somewhere in its terms saying conversations might train future models — most people never see it, let alone understand what it means.

### POINT

**B02** · remotion · 11.67s (real)
> But burying this in fine print isn't consent, it's just legal cover. Real consent means surfacing it at the moment it matters, in plain language, with an actual choice attached.

### TAKEAWAY

**B03** · remotion · 8.15s (real)
> Here's the takeaway: if people would be surprised to learn it later, it wasn't real consent now. That surprise is the whole signal.

### CLOSE

**B04** · bookend (outro) · 5.97s (real)
> Designing Consent for 'This Conversation May Be Used to Train Our Models.' I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (plan est) | Seconds (real, Kokoro) |
|---|---|---|---|---|
| Open | B00 | 24 | 8 | 9.05 |
| Setup | B01 | 28 | 8 | 10.65 |
| Point | B02 | 30 | 15 | 11.67 |
| Takeaway | B03 | 24 | 11 | 8.15 |
| Close | B04 | 15 | 5 | 5.97 |
| **Total** | **5** | **121** | **47 (0:47)** | **45.5 (0:46)** |

Real Kokoro clock lands very close to the word-count plan this time (this
reel's sentences are a bit denser/longer than prior reels' quick-pace
style), landing almost exactly on the user's ~50s target.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk916`; the ask
  lands answered (`output`: "Because almost every AI product has a line
  somewhere in its terms about training on conversations, and almost
  nobody ever reads it." / "Burying that line in fine print isn't consent,
  it's just legal cover dressed up as a formality nobody checks." / "Real
  consent means surfacing it at the moment it matters, in plain language,
  with an actual choice attached to it.").
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  No `BrutalistHesitantWriter916` BLUF beat. Same deliberate omission as
  every other user-specified-exact-beat-count reel this session.
- **ASK→RESULT LAW** — N/A. No generated Manim/chart visual requiring a
  prompt-shown step first; every body beat is a static `FormACard916`
  concept card.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI appears ONLY
  in the two bookend beats (B00, B04). Every middle beat (B01–B03)
  illustrates the concept generically — no real product UI or policy
  screenshot anywhere.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied. Every beat's `shot.show` block
  names concrete on-screen events (lines typing in).
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel.
- **REBUILD LAW** — N/A. No real-world figure, chart, or screenshot is
  rebuilt from a source — every example is an original illustrative
  hypothetical, not drawn from any specific real policy.
- **DOUBLE-CHECK LAW** — see FACTCHECK.md. No real company, product, or
  actual published policy is named or implied anywhere in the script —
  deliberately generic per the brief.
- **FILL-THE-CANVAS** — ✓ verified against real standalone renders at the
  REAL Kokoro-measured sample frames. Final shipped props and measured
  fill:
  - **B00** (`ClaudeComposerAsk916`): `segment` kept short ("Designing
    Real Consent") to avoid the found edge-bleed bug (see note above).
    62.3% fill at both frames 136 (50% of 271.5 real frames) and 231 (85%).
  - **B01** (`FormACard916`, 7 lines: "A line almost nobody reads" / 6
    body lines ending "and almost nobody ever sees it."): 61.0% fill at
    frames 160/272 (50%/85% of 319.5 real frames).
  - **B02** (`FormACard916`, 9 lines, ending "not hidden in a document."):
    62.7% fill at frames 175/298 (50%/85% of 350.1 real frames) —
    initially drafted at 8 lines (58.6% fill, still clean but thinner
    margin); a 9th line was added and re-verified identical at both
    sample frames, confirming the extra density was safe (see the
    reveal-timing finding above).
  - **B03** (`FormACard916`, 6 lines, ending "it was only ever cover,
    dressed up as a choice."): 63.2% fill at frames 122/208 (50%/85% of
    244.5 real frames) — this beat went through the most iteration: an
    initial 5-line draft measured only 55.1% (razor-thin above the 55%
    floor, confirming the earlier-derived conservative line-count rule
    was overly cautious in the OTHER direction here — attempts to
    "lengthen" individual lines while staying at 5 total actually made
    fill WORSE in several variants (down to 46%) by triggering the
    width-clamp bottleneck on a single long row. Adding a 6th line (beyond
    the conservative rule's L<=5 cap) and re-testing settle-timing at the
    real sample frames resolved it cleanly — see finding #3 above.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied. B04 uses `ClaudeTitleOutro916`
  with the FULL title restated verbatim (confirmed to wrap cleanly, no
  edge-bleed, 67.5% fill) and `slug` set.
- **VISUAL QC LAW / GATE V** — pre-verified for all 4 at-risk beats (see
  FILL-THE-CANVAS above); full-reel Gate V still pending the real
  `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat — same reasoning as the EXECUTIVE-SUMMARY LAW gap above.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the problem (a buried
  training-consent line almost nobody reads) before B02 introduces the
  judgment (fine print isn't consent).
- **Worked example** — ⚠ **not satisfied, by design.** Deliberately no
  named real-world example — the brief explicitly requires generic/
  illustrative framing, not a citable real policy.
- **Generalization beyond the single example** — ✓ B03 generalizes to a
  portable test ("if people would be surprised to learn it later, it
  wasn't real consent now") usable beyond this one scenario.
- **Falsifiability** — ✗ **not present**, same genre-level omission flagged
  on every reel this session (`deep-explainer`-only requirement).
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap.
- **Bookends** — ⚠ partial, same pattern as every other 5-beat reel this
  session.
- **No-source-no-verdict** — ✓ satisfied. See FACTCHECK.md: no real-world
  fact or named policy requires sourcing.

**VERDICT: pending user approval.** Script structure, pacing, visual-polish
standalone pre-verification (incl. two found-and-worked-around component
quirks), and ILLUSTRATE/FILL-THE-CANVAS LAW compliance are drafted and
ready for sign-off.

**Note on scope:** two items are flagged open, consistent with every other
exact-beat-count reel this session: (1) no `BrutalistHesitantWriter916`
executive-summary beat and (2) no "Your Turn" handoff beat (both because
the brief's fixed 5-beat structure left no room for either).
