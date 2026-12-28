# PROMPTS — finding-why-the-agent-misses-debt-outside-ai-companies

AI Debt Tracker, week 11. GATE F expects beat-prefixed prompts for every **open slot** — a beat
whose picture has to be sourced or generated rather than drawn by the build.

## There are no open slots in this reel

All ten beats resolve to a rendered Remotion composition. There are no slates, no stills to
source, no AI video beats and nothing to prompt for.

| Kind of open slot | Count | Why |
|---|---|---|
| Slates awaiting a picture | 0 | every beat carries a `shot.remotion.pattern` and all 20 renders reported `ok:` |
| Stock / archive stills | 0 | nothing in this reel is photographic |
| Smithsonian / pantry fetches | 0 | the week's evidence is numeric and is drawn, not photographed |
| Higgsfield AI video beats | 0 | Fellow Tier is free by default; no beat was offered to the optional path |
| Manim beats | 0 | no Manim beat in this reel's beat sheet |

**Spend on this reel is `$0.00`.** Kokoro, Remotion and ffmpeg all run locally.

## Why the four PNGs in this folder are not slots

`adt-w11-practice.png`, `adt-w11-result.png`, `adt-w11-misses.png` and `adt-w11-week.png` (and
their SVGs) are the author's own saved figures. They are **reference** — the numbers in
`figdata.json` were transcribed and re-derived from them — and are deliberately **not** slotted
as media. Every body beat rebuilds its figure as a native animated scene, because a still of a
chart cannot reveal in time with the narration, cannot re-time itself when a beat is re-voiced,
and cannot be re-laid out for the 9:16 cut. Lifting them in would also put a second,
differently-styled type system on screen.

One beat has no source figure at all. **B04 `W11Kinds`** draws the 240 / 108 / 79 / 53 split and
Devon's quoted ledger row from `report.md` §5, which the author's figures reference in prose but
never plot. It was authored for this reel rather than traced.

## The six scenes this reel added

New reel-local compositions in `runtime/remotion/src/FindingWhyItMisses.tsx`, each registered
twice in `Root.tsx` — landscape and a `916` portrait variant that **re-lays out** rather than
crops.

| Composition | Beat | What it draws |
|---|---|---|
| `W11Gap` | B01 | three bars on one scale, the middle one a visible nought |
| `W11Result` | B02 | two bars, then two interval panels with opposite chip treatments |
| `W11Misses` | B03 | a total, five cause bars, two of them accent, summed in the foot |
| `W11Kinds` | B04 | one split bar, a quoted ledger row, an outline-chipped Hertz band |
| `W11Week` | B05 | five plates, the last bordered in accent because it is a plan |
| `W11Open` | B06 | a one-token gate box beside the three fixes and four unknowns |

Shared toolkit components used unchanged: `ClaudeComposerAsk` (B00, B08),
`ClaudeVerdictArtifact` (B07), `ClaudeTitleOutro` (B09).

## Voice

Kokoro `am_onyx`, local, `$0.00`. Ten beats, 135.89s. `voice_policy: persistent` — the fellow's
persistent narrator for the whole series, unchanged since week 0.
