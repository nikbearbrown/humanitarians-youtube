# PEDAGOGY — Why AI Localization Is Harder Than Translating Words
# (claude-liam ai-explainer, native 9:16)

Narration sign-off for `ai-localization-harder-than-words`. Full script
below, in beat order, followed by the register/law check. Audio is
already generated (Kokoro af_bella); timings below are the REAL measured
durations.

**Status: DRAFT, standalone-verified, awaiting user approval.** Audio
generated. Gate L (`./art scenes`) run before drafting — see
`beat_sheet.json` → `metadata.lane_histogram_plan`. All components
(`ClaudeComposerAsk916`, `FormACard916` ×3, `ClaudeTitleOutro916`)
confirmed RENDERABLE 9:16; zero new components authored. Every beat was
standalone-rendered at its correct sample frames for its regime (see
render-timing note below) and measured against the real
`final_frame_check.analyze_frame()` function before this sign-off — see
FILL-THE-CANVAS below.

**Important build note:** native 9:16. Build with NO `--height` flag
(default 2160) — the confirmed-working precedent from this session's
prior 9:16 reels.

**Render-timing note:** B00 (real 8.55s < native `ClaudeComposerAsk916`
15s) and B04 (real 5.16s < native `ClaudeTitleOutro916` 6s) fall in the
truncating regime, tested at 50%/85% of their own real frame counts
(128/218 for B00; 77/132 for B04). B01/B02 (`FormACard916`, real
12.9–13.8s > native 300-frame/10s cap) fall in the freeze-extending
regime, tested at the native composition's settled last frame (295). B03
(real 9.66s, just under the 10s native cap) falls in the truncating
regime, tested at 50%/85% of its own real frame count (145/246).

**Content-density finding this reel — applying the two established
`FormACard916` rules proactively (from `cold-start-problem` and
`are-you-sure-isnt-enough`) got 4 of 5 beats clean on the FIRST
standalone-render attempt — only B02 needed a fix cycle.** B02's first
draft (5 lines, individually balanced ~27–41 chars) still underfilled at
52.4% despite passing the "no disproportionately long line" check that
fixed `are-you-sure-isnt-enough`'s B01. Reading `FormACard916.tsx`'s row
allocation logic (`rowCounts` proportional to each entry's character
share of the total computed row count `R`) revealed why: with 5 entries,
2 of them ended up allocated 2 wrapped rows each, pushing total row count
to 9 and shrinking `bodySz` well below what 4 entries would need. A
Python replica of the component's sizing math (`forma916_calc2.py`,
written this reel) predicted this version's ratio at 0.805 — HIGHER than
B01's 0.766, which measured a clean 57.6% — confirming (again, per this
session's established caution) that the calculator is an unreliable
predictor of actual measured fill and ground-truth render+measure must
be trusted for the final call. The actual fix was simply **consolidating
from 5 lines to 4** (same content, reworded to fit fewer, fuller rows) —
re-verified clean at 63.05%.

**Practical rule, now refined across three native-9:16 reels:** for
`FormACard916`, check (1) line count — fewer is usually fuller, (2)
per-line length balance — no single disproportionately long row, AND (3)
whether any individual entry's natural wrapped length would force it into
2+ rows, inflating the total row allocation beyond what the line count
alone suggests. When in doubt, try one fewer line before trying anything
else.

---

## Full narration script

### OPEN

**B00** · bookend · 8.55s (real)
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: why AI localization is harder than translating words.

*(On-screen `ClaudeComposerAsk916` command/output text and `segment` title
differ from the narration line above — standard practice for this
component; see FILL-THE-CANVAS below for the final on-screen copy.)*

### SETUP

**B01** · remotion · 12.93s (real)
> Localizing an AI product looks like a translation task on the surface. Swap the words, ship it everywhere, done. But the actual behavior underneath that language doesn't translate the same way at all.

### POINT

**B02** · remotion · 13.80s (real)
> What counts as a genuinely 'helpful' tone actually varies by culture. Being direct and blunt can read as efficient in one place, and rude in another. The exact same words can land in completely different ways.

### TAKEAWAY

**B03** · remotion · 9.66s (real)
> Here's the takeaway: translating the words is the easy part. Translating what 'helpful' actually means, for the person you're building for, is the real work.

### CLOSE

**B04** · bookend (outro) · 5.16s (real)
> Why AI Localization Is Harder Than Translating Words. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (real, Kokoro) |
|---|---|---|---|
| Open | B00 | 18 | 8.55 |
| Setup | B01 | 33 | 12.93 |
| Point | B02 | 36 | 13.80 |
| Takeaway | B03 | 25 | 9.66 |
| Close | B04 | 11 | 5.16 |
| **Total** | **5** | **123** | **50.10 (0:50)** |

Lands right on the brief's "50-second" target.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk916`; the ask
  lands answered (swapping words is easy, behavior underneath doesn't
  translate; "helpful" tone varies by culture; translating words is easy,
  translating meaning is the real work).
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  No `BrutalistHesitantWriter916` BLUF beat — same deliberate omission as
  every other user-specified-exact-beat-count reel this session.
- **ASK→RESULT LAW** — N/A. No generated Manim/chart visual requiring a
  prompt-shown step first; every body beat is a static `FormACard916`
  concept card.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI appears ONLY
  in the two bookend beats (B00, B04). Every middle beat (B01–B03)
  illustrates the concept generically, with no specific real culture
  named (per the brief's explicit instruction to avoid any stereotype —
  examples use "one place" / "another" / "here" / "there" only).
- **SHOW-DON'T-TELL LAW** — ✓ satisfied. Every beat's `shot.show` block
  names concrete on-screen events (lines typing in).
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel.
- **REBUILD LAW** — N/A. No real-world figure, chart, or statistic is
  rebuilt from a source — every example is generic/illustrative.
- **DOUBLE-CHECK LAW** — see FACTCHECK.md. No real company, product, or
  specific culture is named or implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ verified against real standalone renders at the
  correct sample frames for each beat's regime (see render-timing note
  above). Final shipped props and measured fill:
  - **B00** (`ClaudeComposerAsk916`): `segment` "AI Localization" (15
    chars, kept short to avoid the found `ClaudeComposerAsk` segment
    edge-bleed bug documented on prior reels this session). 59.36% fill,
    identical at both sample frames — clean, fully settled.
  - **B01** (`FormACard916`, 5 lines, ending "...the same way."): 57.63%
    fill — clean on first standalone test, no fix needed.
  - **B02** (`FormACard916`, 4 lines, ending "...completely different
    impact."): an initial 5-line draft measured 52.4% (MAJOR underfill)
    despite balanced per-line lengths — diagnosed as two entries each
    being forced into 2 wrapped rows, inflating total row count to 9 and
    over-shrinking the font (see the content-density finding above).
    Fixed by consolidating to 4 lines. Re-verified at 63.05% — clean.
  - **B03** (`FormACard916`, 5 lines, ending "...real work that's left."):
    62.18% fill — clean on first standalone test, no fix needed.
  - **B04** (`ClaudeTitleOutro916`): full 53-char title restated verbatim
    ("Why AI Localization Is Harder Than Translating Words"), confirmed
    to wrap cleanly to four lines with no edge-bleed, 64.20% fill,
    identical at both sample frames — clean, fully settled.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied. B04 uses `ClaudeTitleOutro916`
  with the full title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — pre-verified for all 5 beats (4 clean on
  first attempt, 1 fix cycle on B02); full-reel Gate V still pending the
  real `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat — same reasoning as the EXECUTIVE-SUMMARY LAW gap above.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the surface-level
  assumption (swap words, ship everywhere) before B02 states the
  mismatch (tone perception varies by culture).
- **Worked example** — ⚠ **not satisfied, by design.** No named real-world
  example, and deliberately no specific real culture named (per the
  brief's explicit stereotype-avoidance instruction) — generic/
  illustrative framing only, consistent with every other short explainer
  this session.
- **Generalization beyond the single example** — ✓ B03 generalizes to a
  portable principle ("translating the words is the easy part,
  translating what 'helpful' even means is the real work").
- **Falsifiability** — ✗ **not present**, same genre-level omission flagged
  on every reel this session (`deep-explainer`-only requirement).
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap.
- **Bookends** — ⚠ partial, same pattern as every other 5-beat reel this
  session.
- **No-source-no-verdict** — ✓ satisfied. See FACTCHECK.md: no real-world
  fact or named culture/product requires sourcing.

**VERDICT: pending user approval.** Script structure, pacing,
visual-polish standalone pre-verification (4 of 5 beats clean on first
attempt, confirming the two prior sessions' underfill rules generalize
well), and ILLUSTRATE/FILL-THE-CANVAS LAW compliance are drafted and
ready for sign-off.

**Note on scope:** two items are flagged open, consistent with every other
exact-beat-count reel this session: (1) no `BrutalistHesitantWriter916`
executive-summary beat and (2) no "Your Turn" handoff beat (both because
the brief's fixed 5-beat structure left no room for either).
