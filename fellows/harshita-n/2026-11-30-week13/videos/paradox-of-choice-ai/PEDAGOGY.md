# PEDAGOGY — The Paradox of Choice, AI Edition
# (claude-liam ai-explainer, native 9:16)

Narration sign-off for `paradox-of-choice-ai`. Full script below, in beat
order, followed by the register/law check. Audio is already generated
(Kokoro af_bella); timings below are the REAL measured durations.

**Status: DRAFT, standalone-verified, awaiting user approval.** Audio
generated. Gate L (`./art scenes`) run before drafting. All components
(`ClaudeComposerAsk916`, `FormACard916` ×3, `ClaudeTitleOutro916`) confirmed
RENDERABLE 9:16; zero new components authored. Every beat was
standalone-rendered at its REAL (Kokoro-measured) 50%/85% sample frames and
measured against the real `final_frame_check.analyze_frame()` function
before this sign-off — see FILL-THE-CANVAS below.

**Important build note:** this reel is native 9:16. Build with NO `--height`
flag (default 2160) — the confirmed-working precedent from
`designing-for-skeptics` / `ai-test-drive-mode`; `metadata.aspect_ratio` is
the field `compile.py` actually reads.

**Bug found and worked around (not fixed in source):** `ClaudeComposerAsk`'s
`segment` title div (`runtime/remotion/src/scenes/ClaudeComposerAsk.tsx`,
~line 116) has a fixed font size (`height * 0.038`) and NO `maxWidth`/wrap/
auto-fit — a literal violation of this skill's own FILL-THE-CANVAS LAW
("every text element that can hold variable-length copy gets maxWidth +
wrap or auto-fit, never a bare fixed width"). The original segment text
`"The Paradox of Choice, AI Edition"` (34 chars) overflowed the right
title-safe edge (confirmed BLOCKER `edge-bleed` on both standalone test
frames). Worked around at the content level — the on-screen segment reads
`"Paradox of Choice, AI Edition"` (29 chars, drops the article) — rather
than touching shared component source. This is a genuine latent bug that
will bite any future `ClaudeComposerAsk`/`ClaudeComposerAsk916` beat with a
long enough `segment` string; worth a PUNT/fix card for a future session if
it recurs (not actioned here per this session's "never touch shared
component source for a one-reel content fix" practice).

---

## Full narration script

### OPEN

**B00** · bookend · 6.81s (real)
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: the paradox of choice, AI edition.

*(On-screen `ClaudeComposerAsk916` command/output text runs longer than the
narration line above — standard practice for this component; see
FILL-THE-CANVAS below for the final on-screen copy and the segment-title
workaround.)*

### SETUP

**B01** · remotion · 8.13s (real)
> AI can generate ten, fifty, a hundred variations of anything instantly — more options have never been cheaper to produce.

### POINT

**B02** · remotion · 12.12s (real)
> But more choice doesn't mean more confidence. Faced with fifty near-identical options with no clear best one, people trust the product less, not more — because now they have to do the picking themselves.

### TAKEAWAY

**B03** · remotion · 8.06s (real)
> Here's the takeaway: generating more options isn't the same as making a better decision easier. More isn't automatically better.

### CLOSE

**B04** · bookend (outro) · 3.78s (real)
> The Paradox of Choice, AI Edition. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (plan est) | Seconds (real, Kokoro) |
|---|---|---|---|---|
| Open | B00 | 20 | 8 | 6.81 |
| Setup | B01 | 21 | 8 | 8.13 |
| Point | B02 | 35 | 15 | 12.12 |
| Takeaway | B03 | 21 | 11 | 8.06 |
| Close | B04 | 10 | 5 | 3.78 |
| **Total** | **5** | **107** | **47 (0:47)** | **38.9 (0:39)** |

Real Kokoro clock ran faster than the word-count plan, consistent with this
session's quick-pace reels (`designing-for-skeptics`, `ai-test-drive-mode`).
User requested ~50s; the real cut lands at ~39s — within normal variance
for a tightly-scoped 5-beat argument at this pace.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk916`; the ask
  lands answered (`output`: "Because AI can generate ten, fifty, or a
  hundred variations instantly, more options have never been cheaper to
  produce." / "But faced with fifty near-identical choices and no clear
  best one, people have to do all of the picking themselves." / "That
  extra burden makes them trust the final result less, not more, even
  though they got exactly what they asked for.").
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  No `BrutalistHesitantWriter916` BLUF beat. Same deliberate omission as
  every other user-specified-exact-beat-count reel this session — the
  brief fixed a 5-beat structure with no additional slot.
- **ASK→RESULT LAW** — N/A. No beat shows a generated Manim/chart visual
  requiring a prompt-shown step first; every body beat is a static
  `FormACard916` concept card.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI appears ONLY
  in the two bookend beats (B00, B04). Every middle beat (B01–B03)
  illustrates the concept generically.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied. Every beat's `shot.show` block
  names concrete on-screen events (lines typing in) rather than narration
  alone.
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel.
- **REBUILD LAW** — N/A. No real-world figure, statistic, or incident is
  referenced anywhere in the script — every example is generic/illustrative.
- **DOUBLE-CHECK LAW** — see FACTCHECK.md. No real company, product,
  incident, or statistic is named or implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ verified against real standalone renders at the
  REAL Kokoro-measured sample frames (not a fixed native-duration late
  frame — see `ai-test-drive-mode`'s PEDAGOGY.md for why that distinction
  matters). Final shipped props and measured fill:
  - **B00** (`ClaudeComposerAsk916`): segment title shortened to fix a
    genuine edge-bleed bug (see note above); command/output lengthened for
    margin. 61.8% fill at frame 102 (50% of 204 real frames), 66.9% at
    frame 174 (85%). Clean, no BLOCKER.
  - **B01** (`FormACard916`, 5 lines: "AI makes endless options cheap" /
    "Ten variations," / "fifty variations," / "a hundred variations —" /
    "all generated in seconds."): 63.2% fill at frames 122/207 (50%/85%
    of 244 real frames).
  - **B02** (`FormACard916`, 7 lines, unchanged from draft): 65.3% fill at
    frames 182 (50% of 364 real frames) and 299 (native cap — real
    duration exceeds the 300-frame native composition, so the clip
    freeze-extends past frame 299; confirmed the frozen frame is equally
    clean).
  - **B03** (`FormACard916`, 5 lines, unchanged from draft): 62.8% fill at
    frames 121/206 (50%/85% of 242 real frames).

  **Reveal-timing constraint applied (lesson from `ai-test-drive-mode`):**
  `FormACard916` reveals one line every fixed 20 frames starting at frame 8
  (`APPEAR_START=8, LINE_STRIDE=20`), independent of the beat's real
  duration. For the 50%-sample Gate V point to catch a fully-revealed card,
  total line count `L` must satisfy `L <= 1 + (0.5*real_frames - 28)/20`.
  This reel's short beats (B01: 244 real frames, B03: 242 real frames) cap
  at `L<=5`; B01 was redesigned from an initial 7-line draft (ratio 0.87,
  but would have failed the reveal-timing check) down to 5 lines, boosting
  line WEIGHT (character density per line) rather than count to still clear
  the fill floor with margin. B02's longer real duration (364 frames)
  allowed `L<=8`, so its 7-line draft needed no rework.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B04 uses
  `ClaudeTitleOutro916` with the title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — pre-verified for all 4 at-risk beats (see
  FILL-THE-CANVAS above); full-reel Gate V (incl. edge-bleed/contrast
  checks on the compiled master) still pending the real `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat is present — same reasoning as the EXECUTIVE-SUMMARY LAW gap
  above (the user's exact 5-beat spec left no room for one).

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the setup (AI makes endless
  options trivially cheap) before B02 introduces the complication (more
  choice erodes trust).
- **Worked example** — ⚠ **not satisfied, by design.** No named real-world
  example anywhere — every illustration (fifty near-identical options) is
  generic/hypothetical. Consistent with every other short explainer this
  session: the topic doesn't hinge on a citable incident.
- **Generalization beyond the single example** — ✓ B03 generalizes past
  the specific "fifty options" framing back to the general principle
  ("generating more options isn't the same as making a better decision
  easier"), framed as a design principle.
- **Falsifiability** — ✗ **not present.** No beat states what would make
  the recommendation wrong or unnecessary. `ai-explainer` has no
  falsifiability requirement in its own governing laws (that's a
  `deep-explainer` requirement), so this is a legal omission for the
  genre, flagged for the record.
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap
  above.
- **Bookends** — ⚠ partial. Cold open (B00) and title-restate outro (B04)
  are present and correctly typed; the hesitant-writer BLUF and Your Turn
  bookends are absent (both flagged above as deliberate, brief-driven
  omissions, same pattern as `designing-for-skeptics` / `ai-test-drive-mode`).
- **No-source-no-verdict** — ✓ satisfied. No claim in the script requires
  external sourcing — there is no real-world fact asserted anywhere, only
  an original UX-design argument. See FACTCHECK.md.

**VERDICT: pending user approval.** Script structure, pacing, visual-polish
standalone pre-verification (incl. a found-and-worked-around component bug),
and ILLUSTRATE/FILL-THE-CANVAS LAW compliance are drafted and ready for
sign-off.

**Note on scope:** two items are flagged open, consistent with every other
exact-beat-count reel this session: (1) no `BrutalistHesitantWriter916`
executive-summary beat and (2) no "Your Turn" handoff beat (both because
the brief's fixed 5-beat structure left no room for either).
