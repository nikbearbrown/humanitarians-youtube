# PROMPTS — Ep. 24, *Bring It Aboard.*

## Generative image prompts used

**None.** No generated imagery, no stock photography, no screenshots, and —
for the first time in this run — no plates either. Every chart is drawn by
`scenes.py` from `assets/crewq.py`, imported at render time.

- Ten Manim scenes: `scenes.py`, rendered twice — 3840×2160 and 2160×3840.
- Four Remotion beats: shipped library compositions, rendered through
  `runtime/scripts/remotion_scenes.py`.

## Library check before authoring (Rule 8)

| Beat | Asked for | Result |
|---|---|---|
| B00, B12 | the Claude composer with a typed ask | HIT — `ClaudeComposerAsk` (+ `…916`) |
| B02 | typed-then-corrected overview | HIT — `BrutalistHesitantWriter` (+ `…916`) |
| B11 | a one-page verdict artifact | HIT — `ClaudeVerdictArtifact` (+ `…916`) |
| B03 | dot plot on a log time axis | LEAD `FinanceDotPlot` — finance-specific props, no log axis, **no 916 composition**. Drawn in Manim. |
| B04 | node flow with a return path | LEAD `SkillTeardownPipeline` — one-way INPUT→OUTPUT, no return leg, **no 916**. Drawn in Manim. |
| B06, B07, B09 | labelled horizontal bars, two-colour segments | LEAD `BarChart` (Codex template) — teal accent and one colour per bar, so it cannot carry "answered aboard / waiting on Earth" inside one bar; **no 916**. Drawn in Manim. |
| B08 | two 100% stacked bars | LEAD `FinanceStackedBar` — finance periods/segments schema, **no 916**. Drawn in Manim. |
| B13 | a title outro carrying a HANDLE, both aspects | **PUNT** — `ClaudeTitleOutro` is locked to @NikBearBrown. Authored in Manim. Already logged in `TEMPLATE-MISSES.md`. |

## Remotion props

All four Remotion beats checked against the live zod schemas: **0 unknown
props**. Duration is passed as `durationSeconds`, the key `Root.tsx` reads.

## Your-turn prompt (B12), as spoken and typed

> Here are the questions my team asked this week. Sort them into ones with an
> answer written down somewhere and ones that need a judgment, and tell me
> how long we waited for each kind.

What to look for in the answer: two lists, not one answer — and then decide
which list a fast answer is allowed to touch.
