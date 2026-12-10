# PEDAGOGY — The Cold Start Problem: Designing AI for a User With No History Yet
# (claude-liam ai-explainer, 16:9, ~3-minute cut)

Narration sign-off for `cold-start-problem`. Full script below, in beat
order, followed by the register/law check. Audio is already generated
(Kokoro af_bella); timings below are the REAL measured durations.

**Status: DRAFT, standalone-verified, awaiting user approval.** Audio
generated in a single pass (no re-lengthening needed this time — the
initial narration draft already landed at 185.86s, close to the ~3-minute
target). Gate L (`./art scenes`) run before drafting — see
`beat_sheet.json` → `metadata.lane_histogram_plan`. All components
(`ClaudeComposerAsk`, `FormACard` ×4, `BinaryBranch`,
`MedhavyTwoColumnCard`, `ClaudeTitleOutro`) confirmed RENDERABLE 16:9;
zero new components authored. Every beat was standalone-rendered at its
own correct sample frames (see the render-timing note below) and measured
against the real `final_frame_check.analyze_frame()` function before this
sign-off — see FILL-THE-CANVAS below.

**Important build note:** this reel is 16:9 landscape — the pipeline's
default aspect, no `--height`/aspect flags needed, same as
`agent-error-messages`.

**Format note:** another ~3-minute, 8-beat, 16:9 long-form cut, same shape
as `agent-error-messages`. Body-beat narration runs 70–83 words per beat,
deliberately past the `ai-explainer` SKILL's usual ~45–70 word NARRATION
BUDGET guidance for a short — appropriate for this longer-form brief.

**New finding this reel (line-count vs. fill, refining the understanding
from `agent-error-messages`):** `FormACard`'s auto-fit sizes its font from
`heightBudget / (R * CSS_LEADING)`, where `R` is the total row count and
`heightBudget` shrinks as `gapTotal` (proportional to `lines.length - 1`)
grows (confirmed by reading `FormACard.tsx` lines ~122–136). So **more
lines directly shrinks the font and lowers fill** — this is the opposite
knob from the one found on `agent-error-messages`, where short/choppy
lines (not line *count*) were the underfill cause. B01's first draft (7
balanced-length lines) measured only 54.0% — lengthening the same 7 lines
in place barely moved it (53.9%), and adding an 8th line made it
measurably *worse* (46.3%, triggering the width clamp on top of the
line-count penalty). The fix was the opposite of `agent-error-messages`'s
fix: **fewer, fuller lines** — cutting from 7 to 5 lines (same content,
consolidated) raised fill to 62.3% cleanly. **Practical rule going
forward:** when a `FormACard`/`FormACard916` beat underfills, check line
count first — 5–6 lines usually reads fuller than 7–8 for the same amount
of content, because each added line directly taxes the auto-fit font size.

**Render-timing note (why standalone test frames differ by beat):**
`render_beat()` always renders each Remotion composition first at its OWN
registered native `durationInFrames`, then `extend_clip_to_duration()`
freeze-extends (if real duration > native) or truncates (if real < native)
to match the real Kokoro duration. This reel's native caps:
`FormACard` = 300 frames (10s) @ 3840×2160, `BinaryBranch` = 900 frames
(30s) @ 1280×720, `MedhavyTwoColumnCard` = 450 frames (15s) @ 1920×1080,
`ClaudeComposerAsk` = 900 frames (30s) @ 1920×1080, `ClaudeTitleOutro` =
180 frames (6s) @ 1920×1080. B01/B03/B04/B06 (`FormACard`, real 25–32s ≫
10s native) and B05 (`MedhavyTwoColumnCard`, real 26.73s ≫ 15s native)
fall in the freeze-extending regime, tested at the native composition's
own settled last frame (295 for the 300-frame natives, 445 for the
450-frame native). B02 (`BinaryBranch`, real 32.68s > 30s native, only
just past the boundary) also falls in the freeze-extending regime —
tested near its own settled last frame (895 of 900), well past the
component's own full-animation settle point (~frame 828, where its
resolver box finishes revealing). B00 (real 9.49s < 30s native) and B07
(real 6.04s, essentially equal to the 6s native) were tested at 50%/85%
of their own REAL frame counts (142/242 for B00; 175 for B07, near its
native's own settled point since real ≈ native here).

---

## Full narration script

### OPEN

**B00** · bookend · 9.49s (real)
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: the cold start problem, designing AI for a user with no history yet.

*(On-screen `ClaudeComposerAsk` `segment`/output text differs from the
narration line above — standard practice for this component; see
FILL-THE-CANVAS below for the final on-screen copy.)*

### SETUP

**B01** · remotion · 31.35s (real)
> Personalization is the whole promise of modern AI products — recommendations, predictions, results that feel tailored just for you. But every bit of that depends on having data about the person using it: what they've clicked before, what they've searched, what they've responded to. A brand-new user hasn't done any of that yet. There's no history to learn from, no pattern to draw on, nothing at all to personalize around. On day one, the product genuinely doesn't know anything real about this person.

### FAILURE MODE

**B02** · remotion · 32.68s (real)
> So what actually happens on day one? Many products pick one of two paths. The first shows something completely generic and bland, ignoring personalization entirely until enough data finally accumulates. The second goes the opposite way — it guesses boldly from almost nothing, trying to look smart immediately. Sometimes that guess lands. Often it doesn't, and it gets things visibly, embarrassingly wrong, right at the exact moment a brand-new user is forming their very first impression of the whole product.

### WHAT WORKS 1

**B03** · remotion · 24.94s (real)
> One thing that actually works: ask a few deliberate, low-effort questions upfront. Not a long survey nobody wants to sit through — just two or three quick, well-chosen prompts. Enough signal to make the very first experience meaningfully better than a completely blank slate. The goal isn't to fully know this person yet. It's just to replace a total guess with a slightly informed one, for almost no added effort on their part.

### WHAT WORKS 2

**B04** · remotion · 31.14s (real)
> A second thing that works: lean on population-level patterns as a reasonable starting point — what most new users, in this particular context, actually tend to want. That's not personalization yet — it's closer to an educated average. The key is being honest about that distinction: tell the user, implicitly or explicitly, that this is a starting guess, not a verdict about them specifically. That honesty is what keeps the guess from quietly damaging trust the way a wrong one would.

### TRANSITION

**B05** · remotion · 26.73s (real)
> But the real design challenge isn't day one by itself — it's the transition after it. As real data starts coming in, the product has to shift smoothly from a best guess for someone like you, toward something genuinely personalized for you specifically. Done carelessly, that shift feels like a jarring switch, and the user notices the seams. Done well, it feels like the product is quietly, continuously getting to know them better, one small signal at a time.

### TAKEAWAY

**B06** · remotion · 23.49s (real)
> Here's the takeaway: you can't personalize for someone you don't actually know yet. There's no way around that, no clever trick that invents data which doesn't exist. But you can be honest about that gap instead of hiding it, and you can get smarter, fast, the moment real signal starts to arrive. That honesty, paired with speed, is what the cold start problem is actually asking a product to solve.

### CLOSE

**B07** · bookend (outro) · 6.04s (real)
> The Cold Start Problem: Designing AI for a User With No History Yet. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (real, Kokoro) |
|---|---|---|---|
| Open | B00 | 23 | 9.49 |
| Setup | B01 | 83 | 31.35 |
| Failure mode | B02 | 80 | 32.68 |
| What works 1 | B03 | 73 | 24.94 |
| What works 2 | B04 | 81 | 31.14 |
| Transition | B05 | 79 | 26.73 |
| Takeaway | B06 | 70 | 23.49 |
| Close | B07 | 16 | 6.04 |
| **Total** | **8** | **505** | **185.86 (3:06)** |

Landed close to the ~3-minute target on the first narration draft — no
lengthening passes needed this time (unlike `agent-error-messages`, which
needed three).

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk`; the ask
  lands answered across three output lines (personalization needs data a
  new user lacks; bland-vs-wild-guess failure modes; what actually works
  and why).
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  No `BrutalistHesitantWriter` BLUF beat — the brief specifies an exact
  8-beat structure with no room for one, same deliberate omission pattern
  as every fixed-beat-count reel this session.
- **ASK→RESULT LAW** — N/A. No generated Manim/chart visual requiring a
  prompt-shown step first; every body beat is a static concept card or
  rhetorical-pattern diagram (`FormACard`/`BinaryBranch`/`MedhavyTwoColumnCard`).
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI appears ONLY
  in the two bookend beats (B00, B07). Every middle beat (B01–B06)
  illustrates the concept generically (no real named product).
- **SHOW-DON'T-TELL LAW** — ✓ satisfied. Every beat's `shot.show` block
  names concrete on-screen events (lines typing in; branches drawing on;
  columns revealing side by side).
- **SPARK-LINE LAW** — ✓ satisfied where applicable. B05
  (`MedhavyTwoColumnCard`) carries a `sparkLine` ("From a reasonable
  guess, to something that is genuinely yours.") framing the
  early-on/over-time contrast.
- **REBUILD LAW** — N/A. No real-world figure, chart, or statistic is
  rebuilt from a source — every example is generic/illustrative.
- **DOUBLE-CHECK LAW** — see FACTCHECK.md. No real company, product, or
  incident is named or implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ verified against real standalone renders at each
  beat's correct sample frames (see render-timing note above). Final
  shipped props and measured fill:
  - **B00** (`ClaudeComposerAsk`): `segment` "The Cold Start Problem" (23
    chars, kept short to avoid the found `ClaudeComposerAsk` segment
    edge-bleed bug documented on prior reels this session). 85.51% fill,
    identical at both sample frames — clean, fully settled.
  - **B01** (`FormACard`, 5 lines, ending "...has none of it yet."): an
    initial 7-line draft measured 54.0% (MAJOR underfill, just under the
    55% floor). Lengthening the same 7 lines in place barely moved it
    (53.9%); adding an 8th line made it worse (46.3%, triggering the width
    clamp). Fixed by consolidating to 5 fuller lines — see the new
    line-count finding above. Re-verified at 62.31% — clean.
  - **B02** (`BinaryBranch`, two failure-mode branches + resolver): 81.30%
    fill — clean on first standalone test, no fix needed. Confirms the
    `ai-ethics-questions` precedent that this component reads cleanly at
    body-beat-length durations.
  - **B03** (`FormACard`, 6 lines, ending "...than a blank slate."): 74.57%
    fill — clean on first standalone test, no fix needed.
  - **B04** (`FormACard`, 6 lines, ending "...a personalized result yet."):
    57.59% fill — clean on first standalone test, no fix needed.
  - **B05** (`MedhavyTwoColumnCard`): an initial 2-items-per-side draft
    measured 53.3% (MAJOR underfill). Fixed by lengthening the
    `sparkLine` and both sides' item text — while deliberately keeping
    `maxItems<=2` per side to retain this component's `itemBoost=1.35`
    multiplier (the mechanic discovered on `ai-feature-nobody-uses` and
    reused on `agent-error-messages`). Re-verified at 56.37% — clean.
  - **B06** (`FormACard`, 6 lines, ending "...safe to do next."): initial
    draft measured 54.7% (MAJOR underfill, right at the floor). Fixed by
    lengthening the lines slightly while keeping the same 6-line count.
    Re-verified at 62.90% — clean.
  - **B07** (`ClaudeTitleOutro`): full 67-char title restated verbatim
    ("The Cold Start Problem: Designing AI for a User With No History
    Yet"), confirmed to wrap cleanly to two lines with no edge-bleed,
    92.75% fill, identical at both sample frames — clean, fully settled.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied. B07 uses `ClaudeTitleOutro` with
  the full title restated verbatim and `slug` set to `cold-start-problem`.
- **VISUAL QC LAW / GATE V** — pre-verified standalone for all 8 beats
  (see FILL-THE-CANVAS above, three fix cycles on B01/B05/B06); full-reel
  Gate V still pending the real `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat — same reasoning as the EXECUTIVE-SUMMARY LAW gap above; the
  brief's fixed 8-beat structure left no room for one.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01–B02 state the mechanism
  (personalization needs data; new users lack it; two common failure
  responses) before B03–B06 state the two things that actually work, the
  transition challenge, and the payoff.
- **Worked example** — ⚠ **not satisfied, by design.** No named real-world
  example — every illustration is generic/hypothetical, consistent with
  every other short explainer this session.
- **Generalization beyond the single example** — ✓ B06 generalizes to a
  portable principle ("you can't personalize for someone you don't know
  yet, but you can be honest about that and get smarter fast").
- **Falsifiability** — ✗ **not present**, same genre-level omission flagged
  on every reel this session (`deep-explainer`-only requirement).
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap.
- **Bookends** — ⚠ partial, same pattern as every other fixed-beat-count
  reel this session (cold open + outro present; BLUF + handoff absent).
- **No-source-no-verdict** — ✓ satisfied. See FACTCHECK.md: no real-world
  fact or named product requires sourcing.

**VERDICT: pending user approval.** Script structure, pacing (single
narration pass hit the ~3-minute target), visual-polish standalone
pre-verification (three fix cycles on B01/B05/B06, all now clean), and
ILLUSTRATE/FILL-THE-CANVAS LAW compliance are drafted and ready for
sign-off.

**Note on scope:** two items are flagged open, consistent with every
other exact-beat-count reel this session: (1) no `BrutalistHesitantWriter`
executive-summary beat and (2) no "Your Turn" handoff beat (both because
the brief's fixed 8-beat structure left no room for either).
