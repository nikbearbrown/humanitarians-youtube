# PEDAGOGY — The Ethics Questions Every AI Product Designer Should Ask
# (claude-liam ai-explainer)

Narration sign-off for `ai-ethics-questions`. Full script below, in beat
order, followed by the register/law check. Timings are the PLAN estimate
(`estimated_duration_s` in `beat_sheet.json`, at 163.1 wpm) — the measured
mp3 becomes the real clock once audio is generated; this doc is not re-timed
against it yet.

**Status: DRAFT.** No audio generated, no `./art run` pass yet. FACTCHECK.md
is written and PASSED (Gate F) for the one real claim in the script (B03,
Amazon's 2018 recruiting tool). SHOTLIST.md and PROMPTS.md are not yet
written. Gate L (`./art scenes --check`) was run before drafting and
confirmed all four planned components (`ClaudeComposerAsk`, `FormACard`,
`MedhavyTwoColumnCard`, `ClaudeTitleOutro`) RENDERABLE 16:9.

---

## Full narration script

### OPEN

**B00** · bookend · 12s
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: when you design an AI feature, are you actually making an ethical decision — and do you even notice when you are?

### HOOK — every AI feature makes an ethical decision

**B01** · remotion · 18s
> Every AI feature you design makes an ethical decision, whether you notice it or not. Most of the time, nobody sits down and decides to make one. It's just as real when it happens by accident — a default you picked without thinking, a setting nobody ever revisited.

### QUESTION 1 — consent

**B02** · remotion · 27s
> Question one: does this require consent? What are you actually collecting, or inferring, about someone? And did they genuinely agree to that — or did they just accept a default setting they never actually read? Think about a feature that quietly starts using your location history to personalize recommendations. Did you actually opt into that specifically, or did it just arrive bundled into a forty-page terms update nobody has time to read?

### QUESTION 2 — worst-case fairness

**B03** · remotion · 25s
> Question two: who does this fail worst for? Bias isn't abstract. In twenty eighteen, Amazon scrapped an AI recruiting tool after discovering it had taught itself to penalize resumes that included the word "women's" — because it had learned from a decade of resumes submitted mostly by men. The average accuracy looked fine. The worst-case outcome didn't. Test specifically for who gets that worst outcome, not just the average.

### QUESTION 3 — persuasion vs. manipulation

**B04** · remotion · 29s
> Question three: is this persuasive, or is it manipulative? There's a real line between a helpful nudge and exploiting a genuine psychological weak point. AI makes that line easier to cross without ever really noticing you've crossed it. A reminder that helps you remember a medication is a nudge. A notification engineered to trigger anxiety so you open the app one more time is something else entirely — and underneath, the two can look almost identical in the code.

### QUESTION 4 — accountability

**B05** · remotion · 23s
> Question four: who's accountable when it's wrong? Was it the training data? The model provider? The team that shipped the feature? The person who approved the default? If the honest answer is nobody, really, that's not a footnote. If your team can't answer that clearly, that's a design gap — not just a legal one you can hand off to someone else.

### TAKEAWAY

**B06** · remotion · 25s
> These questions don't have one single right answer. But not asking them is itself a decision, and it's usually the wrong one. Asking them early costs you one uncomfortable meeting. Not asking them costs you later, after the product has already shipped, to people who never agreed to be part of the experiment. Treat these four questions like a checklist you actually run, not a poster on the wall.

### CLOSE

**B07** · bookend (outro) · 4s
> The ethics questions every AI product designer should ask. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (est) |
|---|---|---|---|
| Open | B00 | 32 | 12 |
| Hook | B01 | 48 | 18 |
| Question 1 | B02 | 72 | 27 |
| Question 2 | B03 | 69 | 25 |
| Question 3 | B04 | 79 | 29 |
| Question 4 | B05 | 62 | 23 |
| Takeaway | B06 | 69 | 25 |
| Close | B07 | 12 | 4 |
| **Total** | **8** | **443** | **163 (2:43)** |

~2.72 words/second average, consistent across beats (2.6–2.9 wps range).
User requested ~3 minutes (180s); this draft lands at 2:43 — within normal
word-count-estimate variance, and the real clock is whatever Kokoro measures
once audio is generated.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk`; the ask lands
  answered (`output`: "Every AI feature makes a decision like this." /
  "Most designers never stop to notice." / "Four questions make it
  visible.").
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.** Beat
  2 (B01) is `FormACard` stating the hook directly, not `BrutalistHesitantWriter`.
  Same deliberate omission as `ai-design-in-healthcare`, `high-stakes-ai-rules`,
  and every other user-specified-exact-beat-count reel built this session —
  the user supplied a fixed 7-beat structure (B01–B07) and B00 was added on
  top as the cold open; inserting a mandatory hesitant-writer BLUF beat would
  mean an 8th added beat not in the brief. Flagged rather than silently
  skipped. If this matters, the fix is cheap: B01 could be rebuilt on
  `BrutalistHesitantWriter` with the hook text as its `text` prop.
- **ASK→RESULT LAW** — N/A for this reel. No beat shows a generated
  Manim/chart visual requiring a prompt-shown step first; every body beat is
  a static `FormACard`/`MedhavyTwoColumnCard` concept card, not a
  generation output needing its own ask micro-beat.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI
  (`ClaudeComposerAsk` / `ClaudeTitleOutro`) appears ONLY in the two bookend
  beats (B00, B07). Every middle beat (B01–B06) illustrates the question/
  concept generically (`FormACard` cards, one `MedhavyTwoColumnCard`
  contrast) — Claude's UI is never shown mid-reel.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied, pending render. Every beat's
  `shot.show` block names concrete on-screen events (lines typing in,
  terracotta emphasis on the key clause, a two-column fill for B04) rather
  than narration alone.
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel.
- **REBUILD LAW** — N/A. The one real-world reference (B03, Amazon 2018) is
  narrated and captioned as text, not rebuilt as a chart or data
  visualization — no figure or statistic is drawn from a source that would
  require a "Redrawn (simplified) from…" caption.
- **DOUBLE-CHECK LAW** — ✓ satisfied. The one real claim (B03) is verified
  and sourced in `FACTCHECK.md` (Gate F PASS) against five independent
  sources before being spoken; every other beat is labeled
  generic/illustrative in that same document.
- **FILL-THE-CANVAS** — pending. Cannot be checked until the beats are
  actually rendered — known risk category this session (FormACard and
  MedhavyTwoColumnCard have both required content-density fixes on prior
  reels); every beat here was drafted with 4+ real-content lines per that
  lesson, and B04's two-column card uses 2 items per side (the itemBoost
  threshold confirmed reliable on prior reels) rather than 3.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B07 uses
  `ClaudeTitleOutro` with the title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — not yet applicable; no beats are rendered.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat is present — same reasoning as the EXECUTIVE-SUMMARY LAW gap
  above (user's exact 7-beat spec didn't include one, and B00 was already
  the one beat added beyond the brief). Flagged as an accepted trade-off,
  not an oversight.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the framework claim (every AI
  feature is an ethical decision) before B02–B05 give the four specific
  questions.
- **Worked example** — ⚠ **partial.** Only one of the four questions (B03,
  fairness) carries a real, citable worked example (Amazon 2018). B02, B04,
  and B05 use generic/illustrative scenarios rather than named real cases —
  consistent with the brief's explicit instruction to keep examples generic
  unless a real one "fits cleanly," but worth naming as an intentional
  asymmetry, not an oversight.
- **Generalization beyond the single example** — ✓ B06 explicitly widens the
  claim beyond the Amazon case back to all four questions as a general
  practice ("treat these four questions like a checklist you actually run").
- **Falsifiability** — ⚠ **not present.** No beat states what would make the
  four-questions framework wrong or insufficient (e.g., a case where asking
  all four still doesn't surface the real harm). At this length (2:43) a
  dedicated falsifiability beat likely doesn't fit without exceeding the
  ~3-minute target; `ai-explainer` has no falsifiability requirement in its
  own governing laws (that's a `deep-explainer` requirement), so this is a
  legal omission for the genre, flagged for the record.
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap above.
- **Bookends** — ⚠ partial. Cold open (B00) and title-restate outro (B07)
  are present and correctly typed; the hesitant-writer BLUF and Your Turn
  bookends are absent (both flagged above as deliberate, brief-driven
  omissions).
- **No-source-no-verdict** — ✓ satisfied. The one claim that could carry a
  verdict-without-a-source risk (B03) is fully sourced in FACTCHECK.md before
  the reel's own editorial judgment ("test for who gets the worst outcome")
  is layered on top of it.

**VERDICT: PASS — approved by Harshita Nimbal, 2026-10-19 (human override).**
Script structure, pacing, and ILLUSTRATE/DOUBLE-CHECK LAW compliance are
signed off.

**Note on scope:** three items were flagged open at the time of approval and
are accepted as-is rather than resolved: (1) no `BrutalistHesitantWriter`
executive-summary beat, (2) no "Your Turn" handoff beat (both because the
user's fixed 7-beat brief left no room for either beyond B00, the one beat
already added as the cold open), and (3) only Q2 (B03) carries a real worked
example — Q1/Q3/Q4 stay generic/illustrative per the brief's own instruction.
Flagging here so the record is accurate, not to relitigate the approval just
given.
