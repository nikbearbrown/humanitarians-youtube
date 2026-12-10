# PEDAGOGY — Why Thumbs Up/Down Buttons Rarely Work the Way Teams Think
# (claude-liam ai-explainer)

Narration sign-off for `thumbs-up-down-feedback`. Full script below, in beat
order, followed by the register/law check. Timings are the PLAN estimate
(`estimated_duration_s` in `beat_sheet.json`, at 163.1 wpm) — the measured
mp3 becomes the real clock once audio is generated; this doc is not re-timed
against it yet.

**Status: DRAFT.** No audio generated, no `./art run` pass yet. FACTCHECK.md
is not yet written. SHOTLIST.md and PROMPTS.md are not yet written. Gate L
(`./art scenes`) was run before drafting — see `beat_sheet.json` →
`metadata.lane_histogram_plan` for the full search record. All four planned
components (`ClaudeComposerAsk`, `FormACard` ×3, `FormBCard` ×2,
`MedhavyTwoColumnCard`, `ClaudeTitleOutro`) confirmed RENDERABLE 16:9.
Per the explicit visual-polish request, every `FormACard`/`FormBCard`/
`MedhavyTwoColumnCard` beat (B01–B06) was ALREADY standalone-rendered and
measured against Gate V before this sign-off — all six pass clean with
margin (58%–65% fill, vs. the 55% floor). See `metadata.lane_histogram_plan`
and the beat-level notes below.

---

## Full narration script

### OPEN

**B00** · bookend · 13s
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: why do thumbs up and thumbs down buttons rarely work the way teams actually think they do?

### SETUP — the button everyone ships

**B01** · remotion · 24s
> Almost every AI product ships with a thumbs up, thumbs down button somewhere near the response. It's simple, it's familiar, and it's cheap to build. So teams treat the resulting count as a clean, quantified signal — a simple number that seems to say exactly how well the product is actually doing.

### POINT 1 — selection bias

**B02** · remotion · 25s
> The first problem is selection bias. Only a tiny fraction of users ever click either button at all. And the ones who do click are usually at an emotional extreme — genuinely delighted, or genuinely furious. Someone having a perfectly ordinary, forgettable interaction almost never bothers to vote either way, which quietly skews everything the button collects.

### POINT 2 — no context captured

**B03** · remotion · 25s
> The second problem is that no context ever gets captured. A thumbs down tells you something was wrong, but never actually what. A wrong fact, a wrong tone, an answer in the wrong format — every one of those very different failures collapses down into exactly the same single bit of data.

### POINT 3 — measures the output, not the goal

**B04** · remotion · 27s
> The third problem is that the button measures the output, not the actual goal underneath it. A technically correct but genuinely unhelpful answer can still earn a thumbs up, simply because the real failure was never what that button was even asking about in the first place.

### SOLUTION — what better feedback looks like

**B05** · remotion · 30s
> Better feedback pairs the button with a quick, one-tap reason right after the vote. It also watches real usage patterns — retries, copies, abandoned conversations — not just the explicit votes people happen to leave. And crucially, it treats a thumbs down as a signal worth investigating, never as a score to optimize directly against.

### TAKEAWAY

**B06** · remotion · 18s
> Here's the real takeaway: a thumbs down tells you that someone was unhappy. It almost never tells you why. And why, it turns out, is the only part of this that's actually actionable.

### CLOSE

**B07** · bookend (outro) · 6s
> Why Thumbs Up/Down Buttons Rarely Work the Way Teams Think. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (est) |
|---|---|---|---|
| Open | B00 | 27 | 13 |
| Setup | B01 | 52 | 24 |
| Point 1 — selection bias | B02 | 58 | 25 |
| Point 2 — no context captured | B03 | 54 | 25 |
| Point 3 — output vs. goal | B04 | 48 | 27 |
| Solution | B05 | 56 | 30 |
| Takeaway | B06 | 33 | 18 |
| Close | B07 | 13 | 6 |
| **Total** | **8** | **341** | **168 (2:48)** |

~2.03 words/second average — slower than the usual 2.6–2.9 wps range on
prior reels, reflecting the same short-clause-break pacing style used on
`ai-feature-nobody-uses`. User requested ~3 minutes (180s); this draft lands
at 2:48 — the real clock is whatever Kokoro measures once audio is
generated, and prior reels this session have consistently measured FASTER
than the word-count estimate (2.8–2.9 wps actual vs. ~2.3–2.7 wps planned),
so the real render will likely land closer to 2:00–2:20.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk`; the ask lands
  answered (`output`: "Because almost nobody clicks either button." /
  "And the ones who do are rarely typical." / "A vote with no reason is
  hard to act on.").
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
  three-item karaoke reveal for B03/B05, a two-column fill for B04) rather
  than narration alone.
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel (the
  `sparkLine` prop on B04's `MedhavyTwoColumnCard` is a card caption, not a
  composer/terminal window beat).
- **REBUILD LAW** — N/A. No real-world figure, statistic, or incident is
  referenced anywhere in the script — every example (a vague vote, a
  buried reason, a flat score) is generic/illustrative, not drawn from a
  named source.
- **DOUBLE-CHECK LAW** — pending FACTCHECK.md (not yet written). Expected
  PASS — no real company, product, incident, or statistic is named or
  implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ pre-verified, unusually for a DRAFT-stage sign-off.
  Every `FormACard`/`FormBCard`/`MedhavyTwoColumnCard` beat (B01–B06) was
  standalone-rendered at its native late frame and measured against the
  real Gate V `analyze_frame()` check before this sign-off, per the
  explicit visual-polish request: B01 59.7%, B02 57.8%, B03 62.5%,
  B04 63.5%, B05 64.8%, B06 63.3% — all clear of the 55% floor with
  margin. (`ai-feature-nobody-uses`, the immediately prior reel, taught
  this session that `MedhavyTwoColumnCard` and `FormBCard` can underfill
  even when `FormACard`-style line-length heuristics are followed, and
  that the fix is model-specific — this reel's B03/B05 `FormBCard` props
  were tuned against the component's own overflow-guard math, not just by
  eyeballing character counts.)
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B07 uses
  `ClaudeTitleOutro` with the title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — pre-verified for the 6 at-risk beats (see
  FILL-THE-CANVAS above); full-reel Gate V (incl. B00/B07 and edge-bleed/
  contrast checks) still pending the real `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat is present — same reasoning as the EXECUTIVE-SUMMARY LAW gap
  above (the user's exact 8-beat spec left no room for one). Flagged as an
  accepted trade-off, not an oversight.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the framework claim (the
  button exists, and teams trust its number) before B02–B04 break it into
  three specific failure modes.
- **Worked example** — ⚠ **not satisfied, by design.** Same asymmetry as
  `undo-is-harder-for-ai` and `ai-feature-nobody-uses`: no named real-world
  example anywhere — every illustration (a wrong fact, a harsh tone, a
  flat vote) is generic/hypothetical. The topic (why a UI control fails to
  deliver the signal teams assume) doesn't hinge on a citable incident, so
  this is a deliberate choice, not an oversight.
- **Generalization beyond the single example** — ✓ B06 generalizes past
  the three specific failure modes back to the general principle ("a
  thumbs down tells you someone was unhappy; it almost never tells you
  why"), not tied to any one of the three causes specifically.
- **Falsifiability** — ✗ **not present.** No beat states what would make
  the three-problems framework wrong or incomplete (e.g., a product where
  the thumbs button genuinely works fine as-is). `ai-explainer` has no
  falsifiability requirement in its own governing laws (that's a
  `deep-explainer` requirement), so this is a legal omission for the
  genre, flagged for the record.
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
for either), and (3) the reel carries no real worked example at all (a
deliberate choice, not an oversight, given the topic doesn't need one the
way a fairness/accountability topic does).
