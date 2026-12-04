# PEDAGOGY — Why Two AI Apps Using the Same Model Feel Completely Different
# (claude-liam ai-explainer)

Narration sign-off for `ai-harness-vs-model`. Full script below, in beat
order, followed by the register/law check. Timings are the PLAN estimate
(`estimated_duration_s` in `beat_sheet.json`) — the measured mp3 becomes the
real clock once audio is generated; this doc is not re-timed against it yet.

**Status: DRAFT.** No audio generated, no Gate L (`./art scenes`) check run
against the 8 placeholder middle-beat components, no FACTCHECK.md pass yet.
See `beat_sheet.json` → `metadata.notes` for the full list of what's still
open.

---

## Full narration script

### OPEN

**B00** · bookend · 14s
> Hi, I'm Harshita Nimbal, a product designer. Today's ask: why do two apps, running the exact same AI model, feel completely different to use? Here's the shape of it. The model isn't what you're feeling. Something else is.

**B01** · bookend · 10s
> Two food-delivery apps. Same model underneath. One orders with total confidence. One asks first, and remembers what you like. The model didn't change. The wrapping around it did.

### HOOK — two apps, same model, different feel

**B02** · manim · 9s
> Meet two food-delivery assistants. Same brain underneath — same model, same weights, same training. Now watch what happens when you ask either one to order dinner.

**B03** · remotion · 10s
> App A just places the order. Pepperoni, your usual, charged to your card — no confirmation, no explanation, done in two seconds. Fast. Also, if we're honest, a little unsettling.

**B04** · remotion · 10s
> App B asks first: "Your usual pepperoni — or want to try the new place down the street?" It remembers you skipped mushrooms last time. Slower. But you trust it.

### REVEAL — the model doesn't decide any of that

**B05** · manim · 13s
> Here's the part that surprises people: the model itself never decided any of that. It doesn't know what "ask first" means. It just generates the most likely next response. Everything you just felt came from somewhere else.

### HARNESS — the four levers

**B06** · manim · 14s
> That somewhere else is the harness — the code wrapped around the model. It decides four things: what the model is allowed to do, what it's allowed to remember, how much it shows you, and whether it asks first, or just acts.

### MAPPING — App A vs App B, against the four levers

**B07** · remotion · 10s
> App A: full permission to spend, no memory, no explanation, acts alone. App B: asks before spending, remembers your preferences, shows its reasoning. Same model. Four different settings.

### TAKEAWAY

**B08** · remotion · 12s
> This is true of every AI product you've ever used — the chatbot, the coding assistant, the email drafter. The model is the engine. The harness is the steering wheel, the brakes, and the dashboard.

**B09** · remotion · 8s
> The model is raw capability. The harness is what people actually trust — and that's the part almost nobody designs on purpose.

### CLOSE

**B10** · bookend (your turn) · 20s
> Your turn. Pick one AI product you use every day, and ask Claude: what is it allowed to do without asking me first? What does it remember about me? And how much of its reasoning does it actually show? Then ask what would change if the exact same model sat inside a stricter harness.

**B11** · bookend (outro) · 6s
> Why Two AI Apps Using the Same Model Feel Completely Different. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (est) |
|---|---|---|---|
| Open | B00–B01 | 67 | 24 |
| Hook | B02–B04 | 86 | 29 |
| Reveal | B05 | 37 | 13 |
| Harness | B06 | 42 | 14 |
| Mapping | B07 | 28 | 10 |
| Takeaway | B08–B09 | 57 | 20 |
| Close | B10–B11 | 69 | 26 |
| **Total** | **12** | **386** | **136 (2:16)** |

~2.84 words/second average — tight and consistent across every beat (2.5–3.0
wps range), fitting comfortably inside the 1–3 minute target for a single-
concept `ai-explainer` cut.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk`; the ask lands
  answered (the `output` array shows the answer beginning: "Same model, two
  products... The model didn't change").
- **EXECUTIVE-SUMMARY LAW** — ✓ satisfied. B01 (`BrutalistHesitantWriter`)
  gives the BLUF before any specific mechanism is named — states the what
  and the stakes (two apps feel different) before the reveal (why).
- **ASK→RESULT LAW** — ✓ satisfied at the script level. B00's ask is
  answered in its own output; the full receipt (the actual explanation) is
  the rest of the reel.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI
  (`ClaudeComposerAsk` / `ClaudeTitleOutro`) appears ONLY in the 4 bookend
  beats (B00, B01, B10, B11). Every middle beat (B02–B09) illustrates the
  generic "App A / App B" food-delivery example instead — Claude's UI is
  never shown as if it were the subject, because it isn't.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied, pending render. Every claim in
  B03/B04/B06/B07 names a specific on-screen artifact (`shot.show` events
  reference concrete UI states — an order-confirmation screen, a lever
  chip, a comparison table row), not just narration describing something
  unseen.
- **SPARK-LINE LAW** — N/A / satisfied. No composer beat in this reel has
  an empty greeting (the failure mode flagged on the last reel's B19) — B00
  and B10 both carry full greetings.
- **REBUILD LAW** — ✓ satisfied. B10's Your Turn prompt is concrete and
  directly actionable (three named questions + a follow-up), not a vague
  "try this yourself."
- **DOUBLE-CHECK LAW** — ⚠ **open, not yet resolved.** The food-delivery
  example must be framed explicitly as illustrative/hypothetical — nothing
  in the current script states this outright, and B02–B04's narration reads
  naturally enough that a viewer could mistake it for a real product
  comparison. **Action needed in FACTCHECK.md / on-screen labeling**: add an
  explicit "illustrative example" caption somewhere in B02 or B03/B04, or a
  narration line acknowledging it's hypothetical. This is the single
  clearest fix-before-build item.
- **FILL-THE-CANVAS** — pending. Cannot be checked until the 8 placeholder
  components are actually built and rendered (same underfill risk category
  the last reel hit — worth designing these with generous on-screen density
  from the start, not as an afterthought).
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B11 uses
  `ClaudeTitleOutro` with the title restated verbatim and `slug` set for the
  mascot/jingle seed — no subline, no custom handle prop (both are
  hardcoded in the component per OUTRO-LOCK, not settable from the beat
  sheet — confirmed against the real schema, not assumed).
- **VISUAL QC LAW / GATE V** — not yet applicable; no beats are rendered.
- **HANDOFF LAW** — ✓ satisfied. B10's full prompt is read aloud in-frame,
  not summarized or truncated.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the framework claim (same
  model, different wrapping) before B02–B04 show the worked example.
- **Worked example** — ✓ the food-delivery App A/B pair, carried through
  HOOK → MAPPING (B07 explicitly re-maps the same example onto the four
  levers named in B06 — a genuine callback, not a new example).
- **Generalization beyond the single example** — ✓ B08 explicitly widens
  the claim to "every AI product you've ever used."
- **Falsifiability** — ⚠ **not present.** No beat states what would make
  this thesis wrong — e.g., a case where the harness genuinely can't
  compensate for a weak model, or where the "four levers" framing breaks
  down. At this length (2:16) a full falsifiability beat may not fit
  without padding past the 1–3 min target; consider a single added clause
  rather than a new beat (e.g., appending a caveat to B08 or B09) if this
  matters to you, or accept the omission as a deliberate length trade-off
  for a short-format explainer (unlike `deep-explainer`, `ai-explainer` has
  no falsifiability requirement in its own governing laws).
- **Scaffolded viewer task** — ✓ B10 (Your Turn) gives a concrete, four-part
  exercise.
- **Bookends** — ✓ all four present and correctly typed.
- **No-source-no-verdict** — ⚠ **open**, same issue as DOUBLE-CHECK LAW
  above: the example needs explicit hypothetical framing before this can be
  called resolved.

**VERDICT: PASS — approved by Harshita Nimbal, 2026-09-13 (human override).**
Script structure, pacing, and ILLUSTRATE LAW compliance are signed off.

**Note on scope:** two items were flagged open at the time of approval and
are accepted as-is rather than resolved: (1) the food-delivery example has
no explicit "this is illustrative, not a real product" framing on screen,
and (2) there is no falsifiability beat (a deliberate trade-off for staying
under 3 minutes, not a requirement for this genre). Flagging here so the
record is accurate, not to relitigate the approval just given.
