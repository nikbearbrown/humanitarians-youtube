# PEDAGOGY — Why 'Undo' Is Harder to Design for AI Than for Everything Else
# (claude-liam ai-explainer)

Narration sign-off for `undo-is-harder-for-ai`. Full script below, in beat
order, followed by the register/law check. Timings are the PLAN estimate
(`estimated_duration_s` in `beat_sheet.json`, at 163.1 wpm) — the measured
mp3 becomes the real clock once audio is generated; this doc is not re-timed
against it yet.

**Status: DRAFT.** No audio generated, no `./art run` pass yet. FACTCHECK.md
is written and PASSED (Gate F) — no real company, product, incident, or
statistic is named or implied anywhere in the script. SHOTLIST.md and
PROMPTS.md are not yet written. Gate L
(`./art scenes`) was run before drafting — see `beat_sheet.json` →
`metadata.lane_histogram_plan` for the full search record. All five planned
components (`ClaudeComposerAsk`, `FormACard` ×3, `MedhavyTwoColumnCard`,
`FormBCard`, `ClaudeTitleOutro`) confirmed RENDERABLE 16:9.

---

## Full narration script

### OPEN

**B00** · bookend · 13s
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: why is undo so much harder to design for AI than for almost anything else in software?

### HOOK — the old undo model

**B01** · remotion · 21s
> Traditional software undo is simple because the action never leaves the system. You delete a line of text, you move a file around, you drag something to the wrong folder — but the original state is always sitting right there, waiting. Nothing crosses outside the boundary of the program, so there's always a record a computer can reverse.

### HOOK — where AI breaks this

**B02** · remotion · 23s
> AI products increasingly take actions that leave the system entirely. Sending an email. Booking a flight. Deleting a real file from someone's computer. Posting something publicly where other people can see it immediately. The moment that action happens out in the world, there's no simple ctrl+Z waiting to pull it back — the system you're undoing inside doesn't contain the consequence anymore.

### MECHANISM — three levels of undo difficulty

**B03** · remotion · 34s
> Not every AI action is equally hard to undo — there are really three levels here. Some things are fully reversible, like a draft sitting in an outbox: easy, you just throw it away. Some are reversible with cost, like a sent email you can technically retract, but someone already glimpsed it before it vanished. And some are fully irreversible — money already spent, a message someone's already read, a post that's already been screenshotted and shared. For that last level, no undo exists at all, no matter how good the interface is.

### MECHANISM — what good design does instead

**B04** · remotion · 31s
> Since you can't always undo, good design has to work earlier than that — before the point of no return, not after it. That means confirmation steps that scale to how irreversible the action actually is: a quick tap for a draft, a real deliberate step for something permanent. It means a cooling-off window before anything actually executes, a few seconds where you could still change your mind. And it means clear visibility into exactly what's about to become permanent, so nobody crosses that line by accident.

### CONTRAST — a concrete example

**B05** · remotion · 25s
> Picture two AI assistants working on your inbox. One drafts an email and waits quietly for you to hit send — you get a last look before anything happens. The other decides on its own and sends it immediately, with no review step in between. The undo button only ever matters before that line gets crossed. Once a message is actually sent, after doesn't really exist anymore.

### TAKEAWAY

**B06** · remotion · 16s
> Here's the real takeaway: the best undo for an AI action is stopping it before it ever happens, not trying to fix it after the fact. Prevention isn't a backup plan here — it's the only undo button that actually, reliably works.

### CLOSE

**B07** · bookend (outro) · 5s
> Why 'Undo' Is Harder to Design for AI Than for Everything Else. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (est) |
|---|---|---|---|
| Open | B00 | 27 | 13 |
| Hook — old model | B01 | 58 | 21 |
| Hook — AI breaks it | B02 | 62 | 23 |
| Mechanism — three levels | B03 | 93 | 34 |
| Mechanism — prevention | B04 | 87 | 31 |
| Contrast | B05 | 67 | 25 |
| Takeaway | B06 | 42 | 16 |
| Close | B07 | 15 | 5 |
| **Total** | **8** | **451** | **168 (2:48)** |

~2.68 words/second average, consistent across beats (2.4–2.8 wps range).
User requested ~3 minutes (180s); this draft lands at 2:48 — within normal
word-count-estimate variance, and the real clock is whatever Kokoro measures
once audio is generated.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk`; the ask lands
  answered (`output`: "Because the action can leave the system entirely." /
  "Once it's out, there's no simple ctrl+Z." / "Three different levels
  decide what's even still possible.").
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  Beat 2 (B01) is `FormACard` stating the old-undo-model setup directly,
  not `BrutalistHesitantWriter`. Same deliberate omission as
  `ai-ethics-questions` and other user-specified-exact-beat-count reels
  this session — the brief fixed an 8-beat structure and B00 was already
  the one beat added on top as the cold open; a mandatory hesitant-writer
  BLUF beat would mean a 9th added beat not in the brief. Flagged rather
  than silently skipped.
- **ASK→RESULT LAW** — N/A for this reel. No beat shows a generated
  Manim/chart visual requiring a prompt-shown step first; every body beat
  is a static `FormACard`/`MedhavyTwoColumnCard`/`FormBCard` concept card,
  not a generation output needing its own ask micro-beat.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI
  (`ClaudeComposerAsk` / `ClaudeTitleOutro`) appears ONLY in the two
  bookend beats (B00, B07). Every middle beat (B01–B06) illustrates the
  concept generically (`FormACard` cards, one `MedhavyTwoColumnCard`
  contrast, one `FormBCard` takeaway) — Claude's UI is never shown
  mid-reel.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied, pending render. Every beat's
  `shot.show` block names concrete on-screen events (lines typing in,
  terracotta emphasis on the key clause, a two-column fill for B05) rather
  than narration alone.
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel.
- **REBUILD LAW** — N/A. No real-world figure, statistic, or incident is
  referenced anywhere in the script — every example (a draft email, a
  sent-but-retracted email, a screenshotted post, two hypothetical AI
  assistants) is generic/illustrative, not drawn from a named source that
  would require a "Redrawn (simplified) from…" caption.
- **DOUBLE-CHECK LAW** — ✓ satisfied. FACTCHECK.md is written and PASSED
  (Gate F): no real company, product, incident, or statistic is named or
  implied anywhere in the script — the entire reel is an original
  design-principle argument about undo and reversibility.
- **FILL-THE-CANVAS** — pending. Cannot be checked until the beats are
  actually rendered — known risk category this session (`FormACard` and
  `MedhavyTwoColumnCard` have both required content-density fixes on prior
  reels). B01–B04 use `FormACard`, which auto-fits text to the safe area
  regardless of duration (no Gate V risk observed on any prior reel). B05's
  two-column card uses 2 items per side (the itemBoost threshold confirmed
  reliable on prior reels, e.g. `ai-onboarding-trust` B04/B05) at a 25s
  duration, comfortably inside the range verified reliable before.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B07 uses
  `ClaudeTitleOutro` with the title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — not yet applicable; no beats are rendered.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat is present — same reasoning as the EXECUTIVE-SUMMARY LAW gap
  above (the user's exact 8-beat spec didn't include one, and B00 was
  already the one beat added beyond the brief). Flagged as an accepted
  trade-off, not an oversight.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01–B02 state the framework claim (undo
  worked when actions stayed inside the system; AI breaks that by taking
  actions that leave it) before B03–B04 give the response framework (three
  levels, then prevention).
- **Worked example** — ⚠ **not satisfied, by design.** Unlike
  `ai-ethics-questions` (which carried one real, citable case), this reel
  has no named real-world example anywhere — every illustration (a draft
  email, a retracted-but-seen email, a screenshotted post, the two-assistant
  contrast in B05) is generic/hypothetical. This is a deliberate asymmetry:
  the topic (undo/reversibility as a design property) doesn't hinge on a
  citable incident the way the ethics-questions topic did, and keeping it
  example-free avoids overstating a specific product's behavior. Flagged
  for the record, not an oversight.
- **Generalization beyond the single example** — ✓ B06 generalizes past the
  B05 email example back to the general principle ("the best undo for an
  AI action is stopping it before it ever happens"), not tied to email
  specifically.
- **Falsifiability** — ✗ **not present.** No beat states what would make the
  three-levels/prevention framework wrong or insufficient (e.g., a case
  where scaled confirmation still fails to stop real harm). `ai-explainer`
  has no falsifiability requirement in its own governing laws (that's a
  `deep-explainer` requirement), so this is a legal omission for the genre,
  flagged for the record.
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
and are accepted as-is rather than resolved, consistent with every other
exact-beat-count reel this session: (1) no `BrutalistHesitantWriter`
executive-summary beat, (2) no "Your Turn" handoff beat (both because the
brief's fixed 8-beat structure left no room for either beyond B00, the one
beat already added as the cold open), and (3) the reel carries no real
worked example at all (a deliberate choice, not an oversight, given the
topic doesn't need one the way a fairness/accountability topic does).
