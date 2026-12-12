# PEDAGOGY — Latency Is a Design Problem, Not a Tech Problem
# (claude-liam ai-explainer)

Narration sign-off for `latency-is-design`. Full script below, in beat
order, followed by the register/law check. Timings are now the REAL Kokoro
measurement (`actual_duration_s` in `beat_sheet.json`, af_bella) — audio-first
per SKILL.md, this is the locked clock, not an estimate.

**Status: audio generated and locked (50.47s total).** FACTCHECK.md passed
(Gate F — PASS, see that file). `LatencyStateCompare916` (B01) is still a
genuine new component — spec'd in the beat sheet's `production_viz`, not yet
written or rendered. See `beat_sheet.json` → `metadata.notes` for the full
open-items list.

**Structural note up front:** this reel is a deliberate 5-beat cut
(hook / setup / point / takeaway / payoff), not the full mandatory
`ai-explainer` skeleton (`ClaudeComposerAsk` cold open + `BrutalistHesitantWriter`
BLUF + a Your Turn ask before the outro). That was the user's explicit
request, not an oversight — the law check below marks each skipped law N/A
with the reason, rather than silently passing or silently failing it.

---

## Full narration script

### HOOK — same AI, same speed, one instant one broken

**B00** · remotion (`FormACard916`) · 6.93s
> Two AI products. Same model. Same actual speed. One feels instant. The other feels broken.

### SETUP — identical processing time, one blank wait vs one shown wait

**B01** · remotion (`LatencyStateCompare916`, new) · 15.23s
> Both take the exact same three seconds to answer the same question. App A shows nothing but a blank spinner the whole time — no hint that anything is happening. App B starts streaming the answer immediately, word by word, so you can watch it think.

### POINT — perceived speed is a design decision, not a hardware limit

**B02** · remotion (`FormACard916`) · 14.1s
> The compute time never changed between them. What changed is whether that wait was designed on purpose, or just left empty. Perceived speed isn't a hardware limit — it's a design decision, and most teams never make it.

### TAKEAWAY — users feel informed-vs-dark, never milliseconds

**B03** · remotion (`FormACard916`) · 10.6s
> Nobody actually feels milliseconds pass. What people feel is much simpler: are you keeping me informed, or leaving me sitting in the dark, wondering if it's even working?

### PAYOFF — title-restate close

**B04** · bookend (`ClaudeTitleOutro916`) · 3.61s
> Make the wait feel honest, not empty. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (measured) |
|---|---|---|---|
| Hook | B00 | 15 | 6.93 |
| Setup | B01 | 45 | 15.23 |
| Point | B02 | 37 | 14.10 |
| Takeaway | B03 | 28 | 10.60 |
| Payoff | B04 | 10 | 3.61 |
| **Total** | **5** | **135** | **50.47 (0:50)** |

~2.68 words/second average (af_bella, measured) — lands right on the
requested ~50s target. B01/B02/B03 each picked up one added clause after the
first audio pass came in short (36.7s); the additions are content, not
filler (a concrete detail in B01, a consequence clause in B02, a sharper
image in B03) — see the diff between this script and the original draft in
git history / conversation if you want the before/after.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — N/A, by design. No `ClaudeComposerAsk` beat exists in
  this cut — the user asked for a tight 5-beat structure without it. Not a
  silent gap: documented in `beat_sheet.json` → `metadata.notes`, with the
  exact insertion point noted if strict skeleton compliance is wanted later.
- **EXECUTIVE-SUMMARY LAW** — satisfied in spirit, different component. B00
  isn't `BrutalistHesitantWriter`, but it does the same job structurally:
  states the paradox (same model, same speed, opposite feel) before any
  mechanism is named, in plain non-technical language.
- **ASK→RESULT LAW** — N/A, no ask beat (no cold open to answer).
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI
  (`ClaudeTitleOutro916`) appears only in the sanctioned bookend beat (B04).
  The one middle beat with a UI mockup (B01) illustrates generic "App A /
  App B" phone screens, never Claude's own interface.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied, pending render. B01's `shot.show`
  names concrete on-screen states (a bare spinner, streaming words, a
  filling progress bar, a synced elapsed-time readout) — not narration
  describing something left unseen.
- **SPARK-LINE LAW** — N/A. No composer beat in this reel.
- **REBUILD LAW / HANDOFF LAW** — N/A, by design. No Your Turn beat — flagged
  the same way as COLD OPEN LAW above, not silently dropped.
- **DOUBLE-CHECK LAW** — ✓ satisfied. FACTCHECK.md passed (Gate F — PASS):
  "App A" / "App B" read as generic UI-state placeholders with no
  product-shaped details (no name, no category, no screenshot of a real
  thing), and the one substantive claim (B02, perceived-vs-actual latency)
  is well-established HCI/UX doctrine, not an invented statistic.
- **FILL-THE-CANVAS LAW** — pending, not yet renderable (`LatencyStateCompare916`
  doesn't exist yet). Worth designing generously from the start rather than
  as an afterthought: this session's own `HarnessAppCard` redesign showed a
  single centered phone card underfills the safe area badly on its own —
  budget for the elapsed-time readout, the note caption, and enough
  horizontal spread between the two stacked phones to clear the 55% floor,
  not just a bare phone-in-phone-out mockup.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B04 uses
  `ClaudeTitleOutro916` with the title restated verbatim and `slug` set; no
  subline, no custom handle prop (both hardcoded per OUTRO-LOCK.md,
  confirmed against the real component schema, not assumed).
- **VISUAL QC LAW / GATE V** — not yet applicable; no beats are rendered.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B00 states the framework claim (same
  speed, opposite feel) before B01 shows the worked example.
- **Worked example** — ✓ the App A / App B synced-clock comparison in B01.
- **Generalization beyond the single example** — ⚠ **not present.** B02/B03
  generalize the *principle* (perceived speed is a design choice; users
  feel informed-vs-dark) but no beat explicitly widens the claim to "every
  AI product" the way a longer cut might. At 43–50s there may not be room
  without cutting something else — flagging as a deliberate length
  trade-off, not an oversight, same call the harness reel made on
  falsifiability.
- **Falsifiability** — not present (same accepted trade-off as every other
  `ai-explainer` cut this toolkit has shipped — not a requirement for this
  genre, per its own governing laws).
- **Scaffolded viewer task** — ✗ **not present, by design.** No Your Turn
  beat in this 5-beat structure. Flag, not a silent gap.
- **Bookends** — only 1 of the usual 4 present (B04, the title outro).
  Deliberate per the requested structure.
- **No-source-no-verdict** — ✓ satisfied. No claim in this script depends on
  an unverified real-world fact or named product.

**VERDICT: PASS — approved by Harshita Nimbal, 2026-09-23.** Script,
pacing, and register/law compliance are signed off at 50.47s. Remaining
open item is sequencing, not a script concern: `LatencyStateCompare916`
(B01) still needs to be built (`runtime/remotion/src/LatencyIsDesign.tsx`,
916 primary + 16:9 sibling, register in Root.tsx, `./art scene-index`) before
the first `./art run` previz pass.
