# PEDAGOGY — Designing the Handoff When AI Can't Help Anymore
# (claude-liam ai-explainer)

Narration sign-off for `handoff-when-ai-cant-help`. Full script below, in
beat order, followed by the register/law check. Timings are the PLAN
estimate (`estimated_duration_s` in `beat_sheet.json`, at ~163 wpm) — the
measured mp3 becomes the real clock once audio is generated; this doc is
not re-timed against it yet.

**Status: DRAFT.** No audio generated, no `./art run` pass yet. FACTCHECK.md
is not yet written. SHOTLIST.md and PROMPTS.md are not yet written. Gate L
(`./art scenes`) was run before drafting — see `beat_sheet.json` →
`metadata.lane_histogram_plan` for the full search record. All components
(`ClaudeComposerAsk`, `FormACard` ×4, `FormBCard`, `MedhavyTwoColumnCard`,
`ClaudeTitleOutro`) confirmed RENDERABLE 16:9. Per the explicit
visual-polish request, every `FormACard`/`FormBCard`/`MedhavyTwoColumnCard`
beat (B01–B06) was ALREADY standalone-rendered and measured against Gate V
before this sign-off — all six pass clean with margin (59%–73% fill).

---

## Full narration script

### OPEN

**B00** · bookend · 13s
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: how should you design the handoff when AI genuinely can't help anymore?

### SETUP — every assistant hits a limit

**B01** · remotion · 22s
> Every AI assistant eventually hits its limit. A question it can't answer. A problem it can't solve. A situation that genuinely needs a real person. What happens in that exact moment is rarely designed on purpose.

### THE COMMON FAILURE

**B02** · remotion · 25s
> The common failure shows up in one of two ways. Either the product loops the user endlessly, asking them to rephrase the same question again and again. Or it dead-ends them completely, with no path forward at all — stuck exactly when they needed help the most.

### WHY THIS MOMENT MATTERS

**B03** · remotion · 22s
> This moment matters more than almost any other in the whole product. A bad handoff often becomes the single worst moment in the entire experience. Frustration compounds right when expectations were already running high.

### SOLUTION — what a good handoff requires

**B04** · remotion · 28s
> A good handoff actually requires three things. Recognizing the limit honestly, instead of bluffing an answer it doesn't have. Preserving context, so the person doesn't have to start over from zero. And setting a clear expectation — how long the wait is, and who's picking this up next.

### CONCRETE CONTRAST

**B05** · remotion · 24s
> Picture two different support bots hitting the exact same wall. One just stops responding, leaving silence. The other says plainly: this needs a person, here's what I've already gathered, and here's exactly what happens next.

### TAKEAWAY

**B06** · remotion · 18s
> Here's the real takeaway: knowing when to stop helping is itself a design decision. And it's just as important as knowing how to help in the first place.

### CLOSE

**B07** · bookend (outro) · 6s
> Designing the Handoff When AI Can't Help Anymore. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (est) |
|---|---|---|---|
| Open | B00 | 25 | 13 |
| Setup | B01 | 36 | 22 |
| Common failure | B02 | 46 | 25 |
| Why it matters | B03 | 36 | 22 |
| Solution | B04 | 51 | 28 |
| Concrete contrast | B05 | 40 | 24 |
| Takeaway | B06 | 28 | 18 |
| Close | B07 | 11 | 6 |
| **Total** | **8** | **273** | **158 (2:38)** |

~1.73 words/second average plan-side — this session's pattern has
consistently shown the real Kokoro clock running faster than the
word-count estimate (2.8–2.9 wps actual on the two most recent reels), so
the real render will likely land shorter, around 1:40–2:00.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk`; the ask
  lands answered (`output`: "Because the moment it can't help is still
  part of the experience." / "A good handoff says so plainly." / "It
  doesn't just go quiet.").
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  Beat 2 (B01) is `FormACard` stating the setup directly, not
  `BrutalistHesitantWriter`. Same deliberate omission as every other
  user-specified-exact-beat-count reel this session — the brief fixed an
  8-beat structure where item (1) is the cold open, leaving no additional
  slot for a dedicated hesitant-writer BLUF beat. Flagged rather than
  silently skipped.
- **ASK→RESULT LAW** — N/A for this reel. No beat shows a generated
  Manim/chart visual requiring a prompt-shown step first; every body beat
  is a static `FormACard`/`FormBCard`/`MedhavyTwoColumnCard` concept card.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI
  (`ClaudeComposerAsk` / `ClaudeTitleOutro`) appears ONLY in the two
  bookend beats (B00, B07). Every middle beat (B01–B06) illustrates the
  concept generically — Claude's UI is never shown mid-reel.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied, pending render. Every beat's
  `shot.show` block names concrete on-screen events (lines typing in, a
  three-item karaoke reveal for B04, a two-column fill for B05) rather
  than narration alone.
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel (the
  `sparkLine` prop on B05's `MedhavyTwoColumnCard` is a card caption, not
  a composer/terminal window beat).
- **REBUILD LAW** — N/A. No real-world figure, statistic, or incident is
  referenced anywhere in the script — every example (a looping bot, a
  silent bot, a bot that hands off well) is generic/illustrative, not
  drawn from a named source.
- **DOUBLE-CHECK LAW** — pending FACTCHECK.md (not yet written). Expected
  PASS — no real company, product, incident, or statistic is named or
  implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ pre-verified, consistent with the prior two
  reels this session. Every `FormACard`/`FormBCard`/`MedhavyTwoColumnCard`
  beat (B01–B06) was standalone-rendered at its native late frame and
  measured against the real Gate V `analyze_frame()` check before this
  sign-off: B01 72.8%, B02 59.6%, B03 60.1%, B04 58.8%, B05 61.6%,
  B06 67.8% — all clear of the 55% floor with comfortable margin. (B01 and
  B06's first drafts initially measured 53% and 55.5% respectively —
  restructured into more, shorter line entries per the FormACard
  fill-the-canvas lesson learned this session, which reliably recovers
  margin.)
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B07 uses
  `ClaudeTitleOutro` with the title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — pre-verified for all 6 at-risk beats (see
  FILL-THE-CANVAS above); full-reel Gate V (incl. B00/B07 and edge-bleed/
  contrast checks) still pending the real `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat is present — same reasoning as the EXECUTIVE-SUMMARY LAW gap
  above (the user's exact 8-beat spec left no room for one). Flagged as an
  accepted trade-off, not an oversight. (Mildly ironic given the reel's
  own subject is handoffs — noted, not corrected, since the brief's beat
  count is fixed.)

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the framework claim (every
  assistant hits a limit, and that moment is rarely designed) before
  B02–B03 unpack the failure mode and its cost.
- **Worked example** — ⚠ **partially present.** B05 gives a concrete
  (though still hypothetical, unnamed) contrast between two support bots
  — more concrete than the fully abstract treatment in prior reels, but
  still no real named product or incident. Consistent with this session's
  established pattern: the topic doesn't hinge on a citable incident, so
  this is a deliberate choice.
- **Generalization beyond the single example** — ✓ B06 generalizes past
  the bot-contrast example back to the general principle ("knowing when
  to stop helping is itself a design decision"), not tied to the specific
  bot example.
- **Falsifiability** — ✗ **not present.** No beat states what would make
  the three-requirements framework (honesty, context, expectation) wrong
  or incomplete. `ai-explainer` has no falsifiability requirement in its
  own governing laws (that's a `deep-explainer` requirement), so this is a
  legal omission for the genre, flagged for the record.
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap
  above.
- **Bookends** — ⚠ partial. Cold open (B00) and title-restate outro (B07)
  are present and correctly typed; the hesitant-writer BLUF and Your Turn
  bookends are absent (both flagged above as deliberate, brief-driven
  omissions).
- **No-source-no-verdict** — ✓ satisfied. No claim in the script requires
  external sourcing — there is no real-world fact asserted anywhere, only
  an original UX-design argument. FACTCHECK.md will confirm this formally
  once written.

**VERDICT: pending user approval.** Script structure, pacing, visual-polish
pre-verification, and ILLUSTRATE/FILL-THE-CANVAS LAW compliance are drafted
and ready for sign-off.

**Note on scope:** three items are flagged open, consistent with every
other exact-beat-count reel this session: (1) no `BrutalistHesitantWriter`
executive-summary beat, (2) no "Your Turn" handoff beat (both because the
brief's fixed 8-beat structure, with the cold open as item 1, left no room
for either), and (3) B05's bot contrast is concrete in shape but still
unnamed/hypothetical, not a real cited product (a deliberate choice, not
an oversight).
