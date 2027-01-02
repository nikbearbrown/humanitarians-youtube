# Scenes

The Remotion components that render these episodes. **These are reference copies —
they will not build inside this repository.**

They live in the toolkit at `runtime/remotion/src/scenes/` and import from its modules
(`../tokens/layout`, `../tokens/claude`, `../deckPatterns`), so they only compile inside
`brutalist.art`. They are here so the code that made the videos sits next to the beat
sheets that describe them.

## Files

| File | What it renders |
|---|---|
| `claudeStage.tsx` | Shared stage furniture — cream ground, safe-area mapping, the `@Yatra` corner bug, eyebrow+title block. Everything else builds on this. |
| `BottleneckMoved.tsx` | The Bottleneck Moved. — ordinal bars, ordinal funnel, threshold zones |
| `JudgmentIsTheJob.tsx` / `…916.tsx` | The Judgment Is the Job. — ledger, concept wall, stakes list |
| `EveryToolEveryWeek.tsx` / `…916.tsx` | Every Tool, Every Week. — the per-tool loop, week strip, document status |
| `AssistedNotAutomated.tsx` / `…916.tsx` | Assisted, Not Automated. — the cited-statistic scenes, act cards, sources card |
| `OneToolAWeek.tsx` / `…916.tsx` | One Tool a Week. — tool/article card, proposed-team card |
| `NobodyWroteThis.tsx` / `…916.tsx` | Nobody Wrote This. — kinetic BLUF, three-bin frame, hero stat, platform ladder, disproportion tracks, all-or-nothing bins, opposed-policy collision, pressure axis |
| `WeekGordy.tsx` / `…916.tsx` | This Week, Gordy. — week-in-one-breath with status chips, five-stage pipeline, tool card, status board, deliverable route, withheld-articles review track, claiming/not-claiming ledger |
| `InterestMedia.tsx` / `…916.tsx` | Interest Media. — three-claim BLUF, attribution card with rename, feed comparison with signal rail, the post flood, the sorter whose key is swapped mid-beat, gated vs. ungated reach tracks, retired/current job cards, claims-vs-refusals ledger |
| `TableSides.tsx` / `…916.tsx` | Both Sides of the Table. — two-sided adoption, the hiring table, interview-rate rise, walk-away bar, the two-trust columns (each with its own citation), prompt-injection panel |
| `MaskSlips.tsx` / `…916.tsx` | The Mask Slips. — the virality spike, the reported payout card, the persona arc, the reveal, the engagement drop, the turn |
| `AiCitedAuthority.tsx` | Be the Sentence. — results page vs quoted AI answer, reach ring, cited-share columns, blind-spot bracket (label, no number), pillars on the SEO foundation slab, evidence boost bars, 30-day freshness strip, own-site vs third-party split. One component per scene lays out both aspects (registered as `GeoX` and `GeoX916`). |
| `WhatWeAskFor.tsx` | What We Ask For. — BLUF strike-through, act cards, expected-vs-found earnings schematic (no data plotted), 1-in-4 vs 1-in-5 isotype rows, ideas → explore → judgment steps, AI-skills premium bar with +20%/+40% band, 58/100 disclosure grid with Article 50 card, bypassed-human workflow lanes, five human layers over the draft, definition fork, show/don't-show limits. One component per scene lays out both aspects (registered as `WwaX` and `WwaX916`). |
| `PaidToBeQuoted.tsx` | Paid to Be Quoted. — struck ad-space BLUF, article ad slot vs cited AI answer, publisher service with paid tokens + dashed unknown, site field collapsing into one licensing hub, 24 → 85 waffles, three-layer market stack, know / don't-know ledger. One component per scene lays out both aspects (registered as `PqX` and `PqX916`). |
| `FilmTheImpossible.tsx` | Film the Impossible. — film-strip BLUF, you + a scene that never existed → AI video tool composite, flat sketches of the three supplied trends (lion ride, car from thin air, wolf bodyguards), traditional vs AI-generated trend board (no non-AI trend named), documenting ↔ directing axis, know / don't-know ledger. No numeric props anywhere. One component per scene lays out both aspects (registered as `FtX` and `FtX916`). |
| `NotJustAnAssistant.tsx` | Not Just an Assistant. — work + life BLUF, a chat window of work tasks with one empty dashed bubble, the 15-of-100 grid (rest dashed, uncategorised), illustrative question cards, the circle of people someone might ask with a chat-window seat, the sounding-board ↔ substitute track whose marker never settles, know / don't-know ledger. One component per scene lays out both aspects (registered as `LaX` and `LaX916`). |
| `AdInTheAnswer.tsx` | The Ad in the Answer. — SPONSORED stamp on "the answer", AI Overview block shoving links down beside an 86.7% meter (remainder unnumbered), a sponsored card sliding into an AI answer while page ad slots dim, two surfaces feeding outward rings (no countries), earned vs paid doors, a "$ ?" price tag with no price prop, a ledger where every known item carries its own source. One component per scene lays out both aspects (registered as `AnsX` and `AnsX916`). |
| `TwinNeverMeet.tsx` | The Twin You'll Never Meet. — "Your data" struck through into "your story.", a DEC 2 tile with a feed filling while a fan-built finder climbs a most-read list (no rank prop), two listeners joined by a taste arc with both names locked and a fields-only twin card (no values), raw streams → story → screenshot → post, a locked "?" drawing illustrative public asks, a big circle shrinking to "your brand", and a ledger where every reported row carries its own source. One component per scene lays out both aspects (registered as `TwnX` and `TwnX916`). |
| `InvisibleNotRemoved.tsx` | Invisible, Not Removed. — "Looks real?" → "Say so." with an AI label dropping onto a drawn photo, a test card sorting content into needs-a-label / no-label bins, reach rings whose outer "new audiences" ring is struck with escalation steps and two ways back, a photo earning "Captured with a camera" through a crop and a brightness nudge, Facebook's label swap with two Pages' unvalued distribution bars, a taken-down post vs one that fades for new people, and a reported / not-reported ledger. One component per scene lays out both aspects (registered as `InvX` and `InvX916`). |
| `ModelWhoIsntThere.tsx` | The Model Who Isn't There. — two identical model cards where one turns out to be AI, a product feed passing a quality-control sweep beside a planned real-vs-synthetic test with no values, three brands' three approaches (an AI twin with permission, one garment restyled, a feed filling with synthetic tiles), a likeness-licence flow with DISCLOSE / PAY attached, two law cards stamped CONSENT / DISCLOSE, a product card whose "Real or AI?" slot stays empty, a reported / not-reported ledger. One component per scene lays out both aspects (registered as `MdlX` and `MdlX916`). |
| `Root.registrations.tsx` | The `<Composition>` registrations for the above, extracted from the toolkit's shared `Root.tsx`. Not standalone. |

`…916.tsx` files are the 9:16 portrait variants. They are **re-banded, not scaled**: the
Shorts law's composition logic is that 16:9 lays out side by side while 9:16 stacks top and
bottom, so two ledger columns become two stacked sections, a 4x3 grid becomes 3x4, and
splayed branches stack vertically. They also hold content clear of the platform UI overlay
(above y≈1440, left of x≈960) and move the corner bug to the lower left.

## The constraint that shaped most of these components

Most of these episodes were built under an instruction not to invent statistics. Rather
than rely on remembering that while authoring, the components were written so that a figure
is **not renderable**: `YtwWeeks` shows one named week and an open-ended run of unnamed ones
and so cannot express a count; `YtwStatus` is a fixed done/not-done pair and cannot imply a
date; `RcpCard` takes `lines: string[]` rendered verbatim with no "summary" or "findings"
field, because a field like that is an invitation to fill it.

`NobodyWroteThis.tsx` and `WeekGordy.tsx` extend the same idea to two new refusals:

- `LnkAllOrNothing` has **no remainder-bar prop**. The human-written share of LinkedIn
  posts is arithmetically available (`100 − 41 − 4.3`) but was never published, and a bar
  length is a number — so the remainder renders as a dashed, unfilled band.
- `LnkLadder` takes an explicit `bar` number **separate from** the verbatim `value` string,
  because three of that episode's values are ranges and the house `num()` helper reads
  `"4–13%"` as `413` — a bar nine times its own track. Printed figures are always the
  source's; the bar is only a drawing instruction.
- `WkReview`'s `slots` carry a label and nothing else — no title, summary, excerpt or
  content prop exists, because the two articles it depicts are in review and unpublished.
  A component that *can* render a title will eventually be given one.
- `WkPipeline` has no per-stage `state` field, so the framework beat cannot leak the status
  board that the next beat reveals.

`InterestMedia.tsx` takes the idea furthest, because that episode had no verified figures
behind it at all:

- **No numeric prop exists anywhere in the `Itm*` family** — no `value`, `pct`, `count`,
  `bar`, `stat` or `share` on any of the eight components, and nothing in the file computes
  a number and prints it. The episode is numeral-free because it has nowhere to put one.
- `ItmVolume` is the test case. Its whole subject is *volume*, which is precisely the beat
  that invites a fabricated "X million posts per day" — so its marks are unlabelled and
  uncounted, it has no caption slot, and its band reads `more than a network can sort`,
  which is an ordering claim rather than a measurement.
- `ItmSource` has a `claimParaphrase` field and **no `quote` field**. That episode credits
  Gary Vaynerchuk for a framing under an instruction to paraphrase and never quote him, so
  there is no prop through which words could be put in a named person's mouth. A required
  `stamp` renders `PARAPHRASED — NOT A QUOTE` directly beneath the attribution.
- `ItmLimits` **requires** both a `provenance` and a `falsifier` string, so its
  falsifiability beat cannot be authored without telling the viewer how to check the claim.

`TableSides.tsx` adds a discipline the others did not need: **separating figures that
come from different publishers.** Eight figures from five sources read as one dataset
unless the components stop them. `TblTrust` therefore requires a source on *each* of its
two figures and has no shared `source` field — the 26% (Greenhouse) and the 66% (Pew)
are different studies of different populations and can never be merged into one claim.

`MaskSlips.tsx` enforces **verbatim wording**: every `value` is a string printed as
supplied, so `roughly 50%` keeps its hedge, `$13,700` is never rounded, and `2.2 million`
is never expanded. The payout additionally carries a `reported` chip, because that is how
the source states it.

`AssistedNotAutomated.tsx` inverts this deliberately, because that episode was supplied
seven verified figures to cite. There, `SeoStat`, `SeoCompare`, `SeoDrop` and `SeoShare`
each take a **required** `source` string — a statistic cannot be rendered without its
citation — and values are typed as strings printed verbatim, never parsed or recomputed.
Citations render in muted ink rather than the accent colour: a source is provenance, not
emphasis.

`RcpTeam` applies the same idea to status: it requires a `status` string, rendered in the
accent as the loudest element on the card, so a proposed initiative cannot be displayed as
though it were underway.

## Rendering

Render only through the toolkit's `runtime/scripts/remotion_scenes.py`, never by
hand-rolling `npx remotion render` — the script handles props, the 4K supersample, and
conforming each clip to its beat's measured audio length.
