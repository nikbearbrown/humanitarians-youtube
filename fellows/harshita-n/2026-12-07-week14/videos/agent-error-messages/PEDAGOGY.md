# PEDAGOGY — Why AI Agents Need a Different Kind of Error Message
# (claude-liam ai-explainer, 16:9, ~3-minute cut)

Narration sign-off for `agent-error-messages`. Full script below, in beat
order, followed by the register/law check. Audio is already generated
(Kokoro af_bella); timings below are the REAL measured durations.

**Status: DRAFT, standalone-verified, awaiting user approval.** Audio
generated (three passes — see pacing note below). Gate L (`./art scenes`)
run before drafting — see `beat_sheet.json` →
`metadata.lane_histogram_plan`. All components (`ClaudeComposerAsk`,
`FormACard` ×4, `FormBCard`, `MedhavyTwoColumnCard`, `ClaudeTitleOutro`)
confirmed RENDERABLE 16:9; zero new components authored. Every beat was
standalone-rendered at its own correct sample frames (see the render-timing
note below) and measured against the real `final_frame_check.analyze_frame()`
function before this sign-off — see FILL-THE-CANVAS below.

**Important build note:** this reel is 16:9 landscape — the pipeline's
default aspect, no `--height`/aspect flags needed, unlike this session's
usual native-9:16 reels.

**Format note:** this is a notably different shape from this session's
usual ~50s 9:16 shorts — an explicit ~3-minute, 8-beat, 16:9 long-form cut.
Body-beat narration runs 73–91 words per beat, deliberately well past the
`ai-explainer` SKILL's usual ~45–70 word NARRATION BUDGET guidance for a
short — appropriate here because the brief calls for a longer-form cut, not
because the budget was ignored by accident.

**Pacing note (three audio passes to hit the ~3-minute target):** the
first narration draft (~96–116 words across six body beats) produced only
127.37s (2:07) of real Kokoro audio — short of the ~3-minute target. A
second pass lengthened each body beat to ~70–80 words, producing 153.85s
(2:34) — still short. A third pass appended one more closing clause to
each of B01–B06, landing at the final real total below (3:04), closely
matching the ~3-minute target. Kokoro's real clock ran slower per word
than this session's usual shorts, likely because of this reel's
longer, more clause-dense sentences.

**Render-timing note (why standalone test frames differ by beat):**
`render_beat()` always renders each Remotion composition first at its OWN
registered native `durationInFrames`, then `extend_clip_to_duration()`
freeze-extends (if real duration > native) or truncates (if real < native)
to match the real Kokoro duration. For this reel, B01–B06's real durations
(700–960 frames) vastly exceed their native caps (`FormACard`/`FormBCard` =
300 frames, `MedhavyTwoColumnCard` = 450 frames) — so those beats were
tested at the native composition's own settled last frame (295 for the
300-frame natives, 445 for the 450-frame native), since that's the frozen
hold Gate V's real sample points actually display. B00 (real 242 frames <
native 900) and B07 (real 138 frames < native 180) fall in the opposite,
truncating regime, so those were tested at 50%/85% of their own REAL frame
counts (121/206 for B00; 69/117 for B07).

---

## Full narration script

### OPEN

**B00** · bookend · 8.06s (real)
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: why do AI agents need a different kind of error message?

*(On-screen `ClaudeComposerAsk` `segment`/output text differs from the
narration line above — standard practice for this component; see
FILL-THE-CANVAS below for the final on-screen copy.)*

### OLD ERROR MODEL

**B01** · remotion · 31.65s (real)
> Traditional software errors are simple, because the action itself was simple. A function runs, and it either succeeds or it fails. When it fails, you get a stack trace — a precise record of exactly where the code broke, and exactly what state the program was in when it did. There's one action, one outcome, and one clear place to go looking for the bug. That's the whole problem a traditional error message ever had to solve. That predictability is exactly what made the earliest debugging tools possible.

### WHY AGENTS BREAK THIS

**B02** · remotion · 31.95s (real)
> An AI agent doesn't do one thing — it does a sequence. Check the calendar. Draft an email. Attempt to send it. Each of those is its own small action, chained together, and each one can succeed or fail independently of the others. So when something fails partway through, a generic 'an error occurred' doesn't tell you which step actually failed, which steps came before it, or whether any of those earlier steps already went through. None of that is visible from the outside, unless the error message actually says so.

### WHAT A GOOD AGENT ERROR NEEDS

**B03** · remotion · 30.20s (real)
> A good agent error needs to say what it was actually trying to accomplish, in plain language anyone can follow — not a technical label. How far it got before things went wrong. Which steps genuinely completed, not just attempted. And critically, what state everything is in right now: did anything partially happen, is it safe to simply retry, or did something already go through that can't just be undone. Not as one vague summary, but as clear, separate answers to each of those questions.

### RETRY DANGER

**B04** · remotion · 26.09s (real)
> If you don't know what already succeeded, retrying blindly becomes genuinely dangerous. Hit 'try again,' and you might send the same email twice, or book the same flight twice, duplicating something that already went through the first time around. A button that used to feel completely harmless in ordinary software turns into something that can actively make a bad situation worse. And the more consequential the action, the more that risk actually matters.

### CONCRETE CONTRAST

**B05** · remotion · 26.92s (real)
> Picture the difference directly. 'Error: operation failed' tells you absolutely nothing useful about what to do next. Now compare that to this: 'I checked your calendar and drafted the email, but sending failed — nothing was sent, it's safe to retry.' Underneath, it's the exact same failure. One version leaves you guessing and hesitant to act. The other tells you precisely where you stand, and what to do about it. That gap is the entire difference this reel is actually about.

### TAKEAWAY

**B06** · remotion · 24.45s (real)
> Here's the takeaway: a good agent error isn't just admitting that something failed somewhere along the way. It's a status report — one that tells you exactly where you stand, what already happened, what's still in progress, and what's genuinely safe to do next. That's the real job a different kind of error message has to do, every single time something goes wrong. Get that right, and retrying stops being a guessing game.

### CLOSE

**B07** · bookend (outro) · 4.59s (real)
> Why AI Agents Need a Different Kind of Error Message. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (real, Kokoro) |
|---|---|---|---|
| Open | B00 | 21 | 8.06 |
| Old error model | B01 | 88 | 31.65 |
| Why agents break this | B02 | 91 | 31.95 |
| What a good agent error needs | B03 | 85 | 30.20 |
| Retry danger | B04 | 73 | 26.09 |
| Concrete contrast | B05 | 81 | 26.92 |
| Takeaway | B06 | 73 | 24.45 |
| Close | B07 | 13 | 4.59 |
| **Total** | **8** | **525** | **183.91 (3:04)** |

Lands close to the user's explicit ~3-minute target, after the two
lengthening passes documented in the pacing note above.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk`; the ask
  lands answered across three output lines (agent = sequence, not one
  action; traditional vs. agent error report different things; that
  difference changes what counts as good and what retry means).
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  No `BrutalistHesitantWriter` BLUF beat — the brief specifies an exact
  8-beat structure with no room for one, same deliberate omission pattern
  as every fixed-beat-count reel this session.
- **ASK→RESULT LAW** — N/A. No generated Manim/chart visual requiring a
  prompt-shown step first; every body beat is a static concept card
  (`FormACard`/`FormBCard`/`MedhavyTwoColumnCard`).
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI appears ONLY
  in the two bookend beats (B00, B07). Every middle beat (B01–B06)
  illustrates the concept generically (no real named agent product).
- **SHOW-DON'T-TELL LAW** — ✓ satisfied. Every beat's `shot.show` block
  names concrete on-screen events (lines/items revealing in sequence).
- **SPARK-LINE LAW** — ✓ satisfied where applicable. B05
  (`MedhavyTwoColumnCard`) carries a `sparkLine` ("Same failure,
  underneath. Totally different answer.") framing the side-by-side
  contrast.
- **REBUILD LAW** — N/A. No real-world figure, chart, or statistic is
  rebuilt from a source — every example (calendar/email agent) is
  generic/illustrative.
- **DOUBLE-CHECK LAW** — see FACTCHECK.md. No real company, product, or
  incident is named or implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ verified against real standalone renders at each
  beat's correct sample frames (see render-timing note above). Final
  shipped props and measured fill:
  - **B00** (`ClaudeComposerAsk`): `segment` "A Different Kind of Error"
    (26 chars, kept short to avoid the `ClaudeComposerAsk` segment
    edge-bleed bug found and worked around on prior reels this session).
    85.57% fill, identical at frames 121/206 (50%/85% of 242 real
    frames) — clean, fully settled.
  - **B01** (`FormACard`, 7 lines, ending "...made the earliest debugging
    tools possible."): an initial 7-line draft of shorter, choppier lines
    measured 44.7% (MAJOR underfill). Fixed by rewriting to fuller,
    less-choppy phrasing modeled on the known-good `handoff-when-ai-cant-help`
    reference pattern: "Traditional errors are refreshingly simple" /
    "because the action itself was so simple." / "One function runs,
    start to finish." / "It either succeeds, or it clearly fails." /
    "When it fails, you get a stack trace —" / "exactly where the code
    broke," / "and exactly what state it was in when it did." Re-verified
    at 57.99% — clean, no BLOCKER/MAJOR, both sample frames.
  - **B02** (`FormACard`, 7 lines, ending "...it does a sequence of
    steps."): initial draft measured 44.3% (MAJOR underfill). Fixed the
    same way: "An agent doesn't just do one thing —" / "it runs an entire
    sequence of steps." / "Check the calendar, first." / "Then draft an
    email." / "Then attempt to send it." / "When one step fails partway
    through," / "\"an error occurred\" tells you nothing useful." Re-verified
    at 58.51% — clean.
  - **B03** (`FormBCard`, 4-item checklist: what it was trying to do / how
    far it got / which steps completed / current state, all `icon: "BOX"`
    placeholder per confirmed toolkit-wide convention — no
    `form-b-icons` directory exists anywhere in the repo, so every
    `FormBCard` icon request falls back to the labeled placeholder box):
    68.3% fill — already clean on first standalone test, no fix needed.
  - **B04** (`FormACard`, 6 lines, ending "...becomes risky."): 60.9%
    fill — already clean on first standalone test, no fix needed.
  - **B05** (`MedhavyTwoColumnCard`): initial 2-items-per-side draft
    measured 52.2% (MAJOR underfill). Fixed by lengthening the
    `sparkLine` and both sides' item text — while deliberately keeping
    `maxItems<=2` per side to retain this component's `itemBoost=1.35`
    multiplier (a mechanic discovered earlier this session while fixing
    `ai-feature-nobody-uses`): `sparkLine`: "Same failure, underneath.
    Totally different answer."; left ("A traditional error"):
    "“Error: operation failed.”" / "gives you no idea what to do
    next"; right ("A good agent error"): "checked your calendar, drafted
    the email" / "sending failed — nothing sent, safe to retry".
    Re-verified at 57.03% — clean.
  - **B06** (`FormACard`, 6 lines, ending "...safe to do next."): initial
    draft measured 41.4% (MAJOR underfill — the worst of the four failing
    beats). Fixed: "Here's the real takeaway:" / "a good agent error" /
    "isn't just admitting something failed." / "It's a genuine status
    report —" / "exactly where you stand right now," / "and exactly
    what's safe to do next." Re-verified at 59.82% — clean.
  - **B07** (`ClaudeTitleOutro`): full 56-char title restated verbatim
    ("Why AI Agents Need a Different Kind of Error Message"), confirmed to
    wrap cleanly to two lines with no edge-bleed, 92.75% fill, identical
    at both sample frames — clean, fully settled.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied. B07 uses `ClaudeTitleOutro` with
  the full title restated verbatim and `slug` set to
  `agent-error-messages`.
- **VISUAL QC LAW / GATE V** — pre-verified standalone for all 8 beats
  (see FILL-THE-CANVAS above, four fix cycles on B01/B02/B05/B06); full-reel
  Gate V still pending the real `./art run`.
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat — same reasoning as the EXECUTIVE-SUMMARY LAW gap above; the
  brief's fixed 8-beat structure left no room for one.

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01–B02 state the mechanism (simple
  one-action errors vs. multi-step agent sequences) before B03–B06 state
  the design requirement, the risk, the contrast, and the payoff.
- **Worked example** — ⚠ **partial.** The calendar/email-agent example
  (checking a calendar, drafting an email, sending it) is used
  consistently across B02–B05 as a running illustrative thread, though it
  is generic/hypothetical rather than a named real-world case —
  consistent with every other explainer this session.
- **Generalization beyond the single example** — ✓ B06 generalizes to a
  portable principle ("a good agent error isn't admitting failure, it's a
  status report").
- **Falsifiability** — ✗ **not present**, same genre-level omission flagged
  on every reel this session (`deep-explainer`-only requirement).
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap.
- **Bookends** — ⚠ partial, same pattern as every other fixed-beat-count
  reel this session (cold open + outro present; BLUF + handoff absent).
- **No-source-no-verdict** — ✓ satisfied. See FACTCHECK.md: no real-world
  fact or named product requires sourcing.

**VERDICT: pending user approval.** Script structure, pacing (three audio
passes to hit the ~3-minute target), visual-polish standalone
pre-verification (four fix cycles on B01/B02/B05/B06, all now clean), and
ILLUSTRATE/FILL-THE-CANVAS LAW compliance are drafted and ready for
sign-off.

**Note on scope:** two items are flagged open, consistent with every other
exact-beat-count reel this session: (1) no `BrutalistHesitantWriter`
executive-summary beat and (2) no "Your Turn" handoff beat (both because
the brief's fixed 8-beat structure left no room for either).
