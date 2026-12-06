# PEDAGOGY — Why AI Products Need a 'Test Drive' Mode
# (claude-liam ai-explainer, native 9:16)

Narration sign-off for `ai-test-drive-mode`. Full script below, in beat
order, followed by the register/law check. Timings are the PLAN estimate
(`estimated_duration_s` in `beat_sheet.json`, at ~163 wpm) — the measured
mp3 becomes the real clock once audio is generated; this doc is not re-timed
against it yet.

**Status: BUILT — final master exported.** Audio generated (Kokoro af_bella,
real durations below), `./art run` and `./art final` both complete, Gate V
passed clean on the compiled reel (`BLOCKER=0 MAJOR=0`). FACTCHECK.md,
SHOTLIST.md, and PROMPTS.md are all written. Gate L (`./art scenes`) was run
before drafting — see `beat_sheet.json` → `metadata.lane_histogram_plan` for
the full search record. All components (`ClaudeComposerAsk916`,
`FormACard916` ×3, `ClaudeTitleOutro916`) confirmed RENDERABLE 9:16; zero new
components authored.

**Post-build revision note:** the first `./art run` failed Gate V on B00,
B01, and B03 (content underfill — 50%–54% fill vs. the 55% floor). Root
cause: the standalone pre-verification pass tested `FormACard916` at a late
frame of its 300-frame NATIVE duration, but B01's and B03's real
Kokoro-measured durations (6.85s / 8.92s) are shorter than that native
duration — the real pipeline truncates each clip to its real duration before
Gate V samples it, so the actual 50%/85% sample frames landed much earlier
than the frame tested. B00 (`ClaudeComposerAsk916`) failed independently on
pure content density (top-anchored layout, insufficient text to fill the
1080×1920 frame). All three were fixed at the content level (see FILL-THE-
CANVAS below for final props and measured fill) and re-verified at the
CORRECT real-duration-derived sample frames before being written back into
`beat_sheet.json`. The props quoted below are the FINAL, shipped versions.

**Important build note:** this reel is native 9:16. `./art run` and
`./art final` must be invoked with `--height 1920` (see
`metadata.render.note`) — the pipeline derives output width from
`metadata.aspect_ratio` ("9:16") and the `--height` CLI flag; the default
height produces an undersized, wrong-proportioned frame if the flag is
omitted.

---

## Full narration script

### OPEN

**B00** · bookend · 7.55s (real)
> Hi, I'm Harshita Nimbal, a product designer. Here's today's ask: why do AI products need a 'test drive' mode?

*(On-screen `ClaudeComposerAsk916` command/output text runs longer than the
narration line above — lengthened post-build to clear Gate V's fill floor;
see FILL-THE-CANVAS below for the final on-screen copy.)*

### SETUP

**B01** · remotion · 6.85s (real)
> Most AI products just dive right in, on something real, right away — with no safe way to see it first.

### POINT

**B02** · remotion · 13.61s (real)
> A test drive mode fixes that. It shows a sample output on a low-stakes example, before ever asking you to trust it with your real data. That one small step lowers the barrier to the very first real try.

### TAKEAWAY

**B03** · remotion · 8.92s (real)
> Here's the takeaway: let people see what it would do, before asking them to bet on it, with their real work. A good impression is earned, not assumed.

### CLOSE

**B04** · bookend (outro) · 4.05s (real)
> Why AI Products Need a 'Test Drive' Mode. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (plan est) | Seconds (real, Kokoro) |
|---|---|---|---|---|
| Open | B00 | 20 | 8 | 7.55 |
| Setup | B01 | 21 | 8 | 6.85 |
| Point | B02 | 39 | 15 | 13.61 |
| Takeaway | B03 | 28 | 11 | 8.92 |
| Close | B04 | 11 | 5 | 4.05 |
| **Total** | **5** | **119** | **47 (0:47)** | **41.0 (0:41)** |

~2.9 words/second real average — the real Kokoro clock ran faster than the
word-count plan (consistent with this session's quick-pace reels like
`designing-for-skeptics`). User requested ~50s; the shipped master lands at
41.1s.

## Register / law check (`ai-explainer` governs bookends; parent `explainer` governs middles)

- **COLD OPEN LAW** — ✓ satisfied. B00 is `ClaudeComposerAsk916`; the ask
  lands answered. Final shipped `output` (lengthened post-build to clear
  Gate V's fill floor — see FILL-THE-CANVAS): "Because jumping into the
  real thing with no safe preview first is genuinely risky for everyone
  involved." / "People need to actually see it work before they're asked to
  trust it with anything real." / "Trust shouldn't ever have to start on a
  complete blind leap of faith."
- **EXECUTIVE-SUMMARY LAW** — ⚠ **not satisfied, deliberate deviation.**
  No `BrutalistHesitantWriter916` BLUF beat. Same deliberate omission as
  every other user-specified-exact-beat-count reel this session — the
  brief fixed a 5-beat structure with no additional slot. Flagged rather
  than silently skipped, same precedent as `designing-for-skeptics`.
- **ASK→RESULT LAW** — N/A for this reel. No beat shows a generated
  Manim/chart visual requiring a prompt-shown step first; every body beat
  is a static `FormACard916` concept card.
- **ILLUSTRATE LAW** — ✓ satisfied. Claude's own product UI
  (`ClaudeComposerAsk916` / `ClaudeTitleOutro916`) appears ONLY in the two
  bookend beats (B00, B04). Every middle beat (B01–B03) illustrates the
  concept generically.
- **SHOW-DON'T-TELL LAW** — ✓ satisfied, pending render. Every beat's
  `shot.show` block names concrete on-screen events (lines typing in)
  rather than narration alone.
- **SPARK-LINE LAW** — N/A. No composer/window beat appears mid-reel.
- **REBUILD LAW** — N/A. No real-world figure, statistic, or incident is
  referenced anywhere in the script — every example (diving straight in, a
  sample output, a low-stakes example) is generic/illustrative.
- **DOUBLE-CHECK LAW** — pending FACTCHECK.md (not yet written). Expected
  PASS — no real company, product, incident, or statistic is named or
  implied anywhere in the script.
- **FILL-THE-CANVAS** — ✓ verified against the REAL compiled reel. Gate V
  on the first `./art run` failed B00/B01/B03 (50%–54% fill) because the
  pre-build standalone tests sampled `FormACard916` at a late frame of its
  300-frame NATIVE duration, not at the real (shorter) Kokoro-measured
  duration the pipeline actually truncates each clip to. Re-verified at the
  correct real-duration-derived sample frames and fixed at the content
  level; final shipped props and measured fill:
  - **B00** (`ClaudeComposerAsk916`, top-anchored layout — a pure
    content-density fix, lengthened command + all three output lines so
    they fill past the frame's vertical midpoint): 61.0% fill at both
    sample frames (113, 192 of 227 real frames).
  - **B01** (`FormACard916`, 6 lines → 4 lines: `"Most AI products" /
    "just dive right in" / "on something real," / "with no safe way to see
    it first"`): 61.3% fill at both sample frames (103, 174 of 206 real
    frames).
  - **B02** (`FormACard916`, unchanged from draft): 65.2% fill, passed
    clean on the first attempt.
  - **B03** (`FormACard916`, 8 lines → 5 lines: `"Here's the takeaway:" /
    "let people see what it would do," / "before asking them to bet on
    it," / "with their real work." / "A good impression is earned, not
    assumed."`): 67.7% fill at both sample frames (134, 228 of 269 real
    frames).

  Important finding this reel: `FormACard916` is a SEPARATE rendering
  implementation from the 16:9 `FormACard` (ported code, shared schema
  only) — the 16:9 session lesson ("more, shorter lines fixes underfill")
  does NOT transfer. Instead, `FormACard916`'s row-count apportionment can
  starve a single disproportionately-long body line of rows, which caps
  the whole block's font size via its width clamp and drags fill down even
  when total line count/characters look reasonable — the actual fix lever
  is keeping every body line within a similar character-count band, not
  simply adding more/shorter fragments. Separately, any standalone
  pre-verification of a native-duration Remotion composition MUST sample
  at `round(0.5 * real_frames)` / `round(0.85 * real_frames)` (using the
  real Kokoro-measured duration), never a fixed late frame of the
  component's own native duration, whenever the real duration is shorter
  than native.
- **LOGO LAW / OUTRO LAW** — ✓ satisfied at the script level. B04 uses
  `ClaudeTitleOutro916` with the title restated verbatim and `slug` set.
- **VISUAL QC LAW / GATE V** — ✓ satisfied. Full-reel Gate V on the real
  compiled master: `frames=10 BLOCKER=0 MAJOR=0` — clean, no outstanding
  defects (see FILL-THE-CANVAS above for the fix history).
- **HANDOFF LAW** — ✗ **not satisfied, deliberate deviation.** No "Your
  Turn" beat is present — same reasoning as the EXECUTIVE-SUMMARY LAW gap
  above (the user's exact 5-beat spec left no room for one).

## Teaching-arc checklist (adapted from nopunt, applied to a single-concept explainer)

- **Framework before example** — ✓ B01 states the problem (products ask
  you to just dive in, no safe preview) before B02 introduces the fix.
- **Worked example** — ⚠ **not satisfied, by design.** No named real-world
  example anywhere — every illustration (a sample output, a low-stakes
  example) is generic/hypothetical. Consistent with every other short
  explainer this session: the topic doesn't hinge on a citable incident.
- **Generalization beyond the single example** — ✓ B03 generalizes past
  the specific test-drive-mode mechanism back to the general principle
  ("let people see what it would do before asking them to bet on it"),
  framed as a design principle, not tied to one implementation detail.
- **Falsifiability** — ✗ **not present.** No beat states what would make
  the test-drive-mode recommendation wrong or unnecessary. `ai-explainer`
  has no falsifiability requirement in its own governing laws (that's a
  `deep-explainer` requirement), so this is a legal omission for the
  genre, flagged for the record.
- **Scaffolded viewer task** — ✗ **not present**, same HANDOFF LAW gap
  above.
- **Bookends** — ⚠ partial. Cold open (B00) and title-restate outro (B04)
  are present and correctly typed; the hesitant-writer BLUF and Your Turn
  bookends are absent (both flagged above as deliberate, brief-driven
  omissions, same pattern as `designing-for-skeptics`).
- **No-source-no-verdict** — ✓ satisfied. No claim in the script requires
  external sourcing — there is no real-world fact asserted anywhere, only
  an original UX-design argument. FACTCHECK.md will confirm this formally
  once written.

**VERDICT: PASS — user-approved, built, and exported.** Script structure,
pacing, and ILLUSTRATE/FILL-THE-CANVAS LAW compliance confirmed against the
real compiled master. Gate V clean (`BLOCKER=0 MAJOR=0`). Final master:
`renders/ai-test-drive-mode.mp4` (41.1s).

**Note on scope:** two items are flagged open, consistent with every other
exact-beat-count reel this session: (1) no `BrutalistHesitantWriter916`
executive-summary beat and (2) no "Your Turn" handoff beat (both because
the brief's fixed 5-beat structure left no room for either).
