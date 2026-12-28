# PROOF — Review Results: "Mind the 100% Line." (resource over-allocation)

*Reviewed with the PROOF protocol from the rendered 4K frames + narration of both cuts.
Creator: for Sanjana / @HumanitariansAI. Genre: cli-explainer (project management) — full
teaching rubric plus the production gate and no-fabrication rules.*

---

## Verdict

**clear-for-public.** Production gate **PASS**. Teaching rubric **strong**. No fabrication.

> The averaging trap, made visible. A 96%-utilized team "has room" — until you sum each person's
> load across projects and three of five are over 100%. The film shows the aggregate number
> passing first, then regroups the exact same data per person; the real `resources.py` runs both
> views, and the 100%-line chart makes the hidden double-booking impossible to miss, with the
> rebalance (move work to Raj's slack) sitting right in the picture.

Both the 16:9 and 9:16 cuts earn the same verdict.

## Production gate (binary)

| Check | Result | Note |
|---|---|---|
| Evidence legible at assertion | **PASS** | Names, load %, the 100% line, OVER/slack flags and code all read as named. GATE T passes on both cuts. |
| Sources on screen | **PASS** | Bars are the exact output of `src/resources.py` (480/500 = 96%; 125/125/110/85/35). See `../FACTCHECK.md`. |
| No fabrication | **PASS** | No invented metrics. The scenario is a labelled worked example; owner names are fictional placeholders. |
| Show over say | **PASS** | The aggregate→per-person reveal is *shown*; the overage past 100% is a distinct terracotta segment. |
| Native 4K | **PASS** | 16:9 = 3840×2160, 9:16 = 2160×3840, H.264 yuv420p +faststart. |

## Teaching rubric

| Criterion | Score | Note |
|---|---|---|
| Framework before examples | **2** | B01 states the per-person rule before any numbers. |
| Show over say | **2** | The 100%-line chart is the argument. |
| One honest revision | **2** | "team total" → "per person" is a single regrouping of the same data. |
| Falsifiability / limits | **2** | B08: percentages are planned not actual; 100% is a ceiling, not a target. |
| Scaffolded task | **2** | B09 gives Sanjana the exact per-person sum + rebalance-to-slack step. |
| Register / brand | **2** | Claude palette; terracotta marks only the over-100% overage; @HumanitariansAI throughout. |

## The one thing to watch

**Planned ≠ actual.** The bars are allocation plans; without real time data they drift. The film
says this — treat an over-100% bar as a prompt to go ask the person, not a proven fact. And don't
plan anyone to a flat 100%: leave slack for meetings and context-switching.

## What works (keep)

- **The reveal:** same 96% team, three people over the line — the whole point, and it's shown.
- **The 100% line + terracotta overage** make over-allocation a glance, not a calculation.
- **The rebalance is in the chart** (Raj's slack), so the "so what" is obvious.
- **Honest limits stated; legible and on-brand** at native 4K in both aspects.

### Scorecard

| | 16:9 | 9:16 |
|---|---|---|
| Production gate | PASS | PASS |
| Teaching rubric | strong | strong |
| Verdict | clear-for-public | clear-for-public |
| Resolution | 3840 × 2160 | 2160 × 3840 |
