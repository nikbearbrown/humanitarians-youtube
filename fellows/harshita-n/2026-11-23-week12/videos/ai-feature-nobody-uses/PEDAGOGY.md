# PEDAGOGY — The AI Feature Nobody Uses
# (claude-liam ai-explainer)

Narration sign-off for `ai-feature-nobody-uses`. Full script below, in beat
order, followed by the register/law check. Timings are the PLAN estimate
(`estimated_duration_s` in `beat_sheet.json`, at 163.1 wpm) — the measured
mp3 becomes the real clock once audio is generated; this doc is not re-timed
against it yet.

**Status: DRAFT.** No audio generated, no `./art run` pass yet. FACTCHECK.md
is written and PASSED (Gate F) — no real company, product, incident, or
statistic is named or implied anywhere in the script. SHOTLIST.md and
PROMPTS.md are not yet written. Gate L (`./art scenes`) was
run before drafting — see `beat_sheet.json` → `metadata.lane_histogram_plan`
for the full search record. All four planned components (`ClaudeComposerAsk`,
`MedhavyTwoColumnCard`, `FormACard` ×4, `FormBCard`, `ClaudeTitleOutro`)
confirmed RENDERABLE 16:9.

---

## Full narration script

### OPEN

**B00** · bookend · 13s
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: why does a genuinely capable AI feature sometimes go almost completely unused — even when it actually works really well?

### SETUP — the feature works, nobody finds it

**B01** · remotion · 26s
> Companies ship genuinely capable AI features all the time — the underlying capability is often solid, tested, and ready. But then adoption numbers stay flat for months. Not because the feature doesn't work. Almost always, it's because almost no one ever actually finds it sitting inside the product, buried somewhere behind a menu they never open.

### POINT 1 — buried entry points

**B02** · remotion · 25s
> The first reason is buried entry points. A powerful AI tool hidden behind three menu clicks, or tucked into a tiny icon nobody ever notices, is effectively invisible — no matter how good the capability underneath actually is. People can't try what they never even see in the first place, and most never go hunting through menus looking for a feature they don't know exists.

### POINT 2 — the wrong first impression

**B03** · remotion · 25s
> The second reason is the wrong first impression. A feature introduced with a vague tooltip, or a one-time popup that gets dismissed in half a second, almost never gets a second look. That first moment is often the only chance a feature ever gets to explain itself — and a vague one wastes it completely, with nobody coming back to check again later.

### POINT 3 — the trust versus curiosity gap

**B04** · remotion · 27s
> The third reason is the trust versus curiosity gap. Even once someone actually finds the feature, they hesitate to click it if they don't understand what it's actually going to do first. That uncertainty by itself is enough to suppress a first try — people don't click on something they can't predict, no matter how curious they might otherwise be about it.

### SOLUTION — what good design does instead

**B05** · remotion · 30s
> Good design responds to all three of these at once. It surfaces the feature at the exact moment it's actually relevant, not buried in a menu waiting to be found. It shows a concrete example of what the feature will do, before ever asking anyone to commit to clicking it. And it makes that very first try low-stakes and fast, so trying costs someone almost nothing at all.

### TAKEAWAY

**B06** · remotion · 18s
> Here's the real takeaway: a capable feature nobody finds is functionally the same as a feature that doesn't exist at all. Discoverability isn't a nice-to-have bolted on at the end — it's part of whether the feature actually works.

### CLOSE

**B07** · bookend (outro) · 5s
> The AI Feature Nobody Uses. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (est) |
|---|---|---|---|
| Open | B00 | 30 | 13 |
| Setup | B01 | 56 | 26 |
| Point 1 — buried entry points | B02 | 65 | 25 |
| Point 2 — wrong first impression | B03 | 63 | 25 |
| Point 3 — trust vs. curiosity gap | B04 | 62 | 27 |
| Solution | B05 | 68 | 30 |
| Takeaway | B06 | 39 | 18 |
| Close | B07 | 8 | 5 |
| **Total** | **8** | **391** | **169 (2:49)** |

~2.31 words/second average — slower than the usual 2.6–2.9 wps range seen
on prior reels, because several lines use short, punchy clause breaks
(dashes, "Not because the feature doesn't work.") that read a touch slower
than flowing prose at the same word count. User requested ~3 minutes
(180s); this draft lands at 2:49 — within normal word-count-estimate
variance, and the real clock is whatever Kokoro measures once audio is
generated.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk`; the ask lands
  answered (`output`: "Because almost no one ever finds it." / "Or they
  find it and don't trust it enough to click." / "A feature nobody uses
  might as well not exist.").
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  Beat 2 (B01) is `MedhavyTwoColumnCard` stating the setup contrast
  directly, not `BrutalistHesitantWriter`. Same deliberate omission as
  every other user-specified-exact-beat-count reel this session — the
  brief fixed an 8-beat structure where item (1) in the user's own list IS
  the cold open, leaving no additional slot for a dedicated hesitant-writer
  BLUF beat without exceeding the brief's 8 beats. Flagged rather than
  silently skipped.
- **ASK→RESULT LAW** — N/A for this reel. No beat shows a generated
  Manim/chart visual requiring a prompt-shown step first; every body beat
  is a static `FormACard`/`MedhavyTwoColumnCard`/`FormBCard` concept card,
  not a generation output needing its own ask micro-beat.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI
  (`ClaudeComposerAsk` / `ClaudeTitleOutro`) appears ONLY in the two
  bookend beats (B00, B07). Every middle beat (B01–B06) illustrates the
  concept generically — Claude's UI is never shown mid-reel.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied, pending render. Every beat's
  `shot.show` block names concrete on-screen events (lines typing in,
  terracotta emphasis on the key clause, a two-column fill for B01, three
  staggered item cues for B05) rather than narration alone.
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel (the
  `sparkLine` prop on B01's `MedhavyTwoColumnCard` is a card caption, not a
  composer/terminal window beat).
- **REBUILD LAW** — N/A. No real-world figure, statistic, or incident is
  referenced anywhere in the script — every example (a buried menu, a
  dismissed popup, an unclicked feature) is generic/illustrative, not
  drawn from a named source that would require a "Redrawn (simplified)
  from…" caption.
- **DOUBLE-CHECK LAW** — ✓ satisfied. FACTCHECK.md is written and PASSED
  (Gate F): no real company, product, incident, or statistic is named or
  implied anywhere in the script — the entire reel is an original
  design-principle argument about discoverability and first-use friction.
- **FILL-THE-CANVAS** — pending. Cannot be checked until the beats are
  actually rendered — known risk category this session (`FormACard` and
  `MedhavyTwoColumnCard` have both required content-density fixes on prior
  reels, most recently `undo-is-harder-for-ai` B02/B04). B02–B04 and B06
  use `FormACard` with 3–4 real-content lines per the lesson learned there
  (a single long raw line can force a smaller auto-fit font and underfill
  despite enough total words — longer, better-balanced lines are the
  fix, not just more lines). B01's two-column card uses 2 items per side
  at a 26s duration (the itemBoost=1.35 threshold and duration range
  confirmed reliable on `ai-onboarding-trust` and `what-happens-after-ai-mistakes`).
  Will re-verify B02–B04 and B06 standalone against the real Kokoro
  durations before trusting the first render, per this session's
  established methodology — these are exactly the beat types that failed
  Gate V underfill on the immediately prior reel.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B07 uses
  `ClaudeTitleOutro` with the title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — not yet applicable; no beats are rendered.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat is present — same reasoning as the EXECUTIVE-SUMMARY LAW gap
  above (the user's exact 8-beat spec, with the cold open as item 1, left
  no room for one). Flagged as an accepted trade-off, not an oversight.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the framework claim (capable
  features go unused, and it's not a capability problem) before B02–B04
  break it into three specific causes.
- **Worked example** — ⚠ **not satisfied, by design.** Same asymmetry as
  `undo-is-harder-for-ai`: no named real-world example anywhere — every
  illustration (a buried menu, a dismissed tooltip, an unclicked feature)
  is generic/hypothetical. The topic (discoverability as a design failure
  mode) doesn't hinge on a citable incident, so this is a deliberate
  choice, not an oversight.
- **Generalization beyond the single example** — ✓ B06 generalizes past
  the three specific reasons back to the general principle ("a capable
  feature nobody finds is functionally the same as a feature that doesn't
  exist"), not tied to any one of the three causes specifically.
- **Falsifiability** — ✗ **not present.** No beat states what would make
  the three-reasons framework wrong or incomplete (e.g., a feature that's
  perfectly discoverable and still goes unused for some other reason).
  `ai-explainer` has no falsifiability requirement in its own governing
  laws (that's a `deep-explainer` requirement), so this is a legal
  omission for the genre, flagged for the record.
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap
  above.
- **Bookends** — ⚠ partial. Cold open (B00) and title-restate outro (B07)
  are present and correctly typed; the hesitant-writer BLUF and Your Turn
  bookends are absent (both flagged above as deliberate, brief-driven
  omissions).
- **No-source-no-verdict** — ✓ satisfied. No claim in the script requires
  external sourcing — there is no real-world fact asserted anywhere, only
  an original design argument. FACTCHECK.md confirms this formally
  (Gate F PASS).

**VERDICT: PASS — approved by Harshita Nimbal, 2026-12-04 (human override).**
Script structure, pacing, and ILLUSTRATE/DOUBLE-CHECK LAW compliance are
signed off.

**Note on scope:** three items were flagged open at the time of approval
and are accepted as-is rather than resolved, consistent with every
other exact-beat-count reel this session: (1) no `BrutalistHesitantWriter`
executive-summary beat, (2) no "Your Turn" handoff beat (both because the
brief's fixed 8-beat structure, with the cold open as item 1, left no room
for either), and (3) the reel carries no real worked example at all (a
deliberate choice, not an oversight, given the topic doesn't need one the
way a fairness/accountability topic does).
