# Himanshu L.

**Role:** Fellow, Data & Knowledge (individual project lead)
**GitHub:** [@Himanshu-Laddhad](https://github.com/Himanshu-Laddhad)
**Individual project:** Pipeline-Induced Alpha: reinforcement-learning trading agents on point-in-time SEC data ([project folder](https://github.com/Nenyax-AI/team-work/tree/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha) · [tracking issue #48](https://github.com/Nenyax-AI/team-work/issues/48))
**Group project:** None. Pipeline-Induced Alpha is assigned to me as an individual project.
**Project manager:** Dev S. ([program roster](../project-managers/README.md#program-roster))

**Reporting period covered here:** 30 Nov 2026 – 3 Jan 2027 (project Weeks 1–5 of 14).

## What this folder is

Pipeline-Induced Alpha builds three reinforcement-learning agents (a trader, a risk
manager and a hedger) that learn in a simulated US stock market built from free SEC
XBRL filings and free daily prices. Every number is stored with the date it became
public, so a backtest never uses a figure before it was filed. Each agent must beat
simple rule-based baselines on a held-out 2022–2026 test period that is used once.

The code lives in the project repository, linked above, on the
`pipeline-induced-alpha` branch of the Nenyax-AI `team-work` repository, which is
private to the organization. This folder holds the weekly reports, hours,
presentations and Frictional logs that point to that code.

## Weekly reports

| Week | Report | Presentation | Frictional log |
|---|---|---|---|
| 1 · 30 Nov – 6 Dec 2026 | [Stack set up, SEC data tested, scope revised](2026-12-06-pia-week-1-stack-and-sec-test/README.md) | None. I did not present slides this week. | [log](2026-12-06-pia-week-1-stack-and-sec-test/FRICTIONAL.md) |
| 2 · 7 – 13 Dec 2026 | [Full SEC history loaded through Airflow](2026-12-10-pia-week-2-sec-backfill/README.md) | [slides.html](2026-12-10-weekly-presentation/slides.html), for the 10 Dec team meeting | [log](2026-12-10-pia-week-2-sec-backfill/FRICTIONAL.md) |
| 3 · 14 – 20 Dec 2026 | [Every number dated; prices and coverage](2026-12-15-pia-week-3-bitemporal-prices/README.md) | [slides.html](2026-12-17-weekly-presentation/slides.html), for the 17 Dec team meeting | [log](2026-12-15-pia-week-3-bitemporal-prices/FRICTIONAL.md) |
| 4 · 21 – 27 Dec 2026 | [What was known about any firm, on any day](2026-12-28-pia-week-4-point-in-time/README.md) | [slides.html](2026-12-31-weekly-presentation/slides.html), Weeks 4 and 5 together | [log](2026-12-28-pia-week-4-point-in-time/FRICTIONAL.md) |
| 5 · 28 Dec 2026 – 3 Jan 2027 | [Features built, rules written, data frozen](2026-12-28-pia-week-5-features-freeze/README.md) | [slides.html](2026-12-31-weekly-presentation/slides.html), Weeks 4 and 5 together | [log](2026-12-28-pia-week-5-features-freeze/FRICTIONAL.md) |

## Other work folders

- [2026-12-10-weekly-presentation/](2026-12-10-weekly-presentation/): the Week 2
  meeting deck, with its own [Frictional log](2026-12-10-weekly-presentation/FRICTIONAL.md).
- [2026-12-17-weekly-presentation/](2026-12-17-weekly-presentation/): the Week 3
  meeting deck, with its own [Frictional log](2026-12-17-weekly-presentation/FRICTIONAL.md).
- [2026-12-31-weekly-presentation/](2026-12-31-weekly-presentation/): the Weeks 4 and 5
  meeting deck, with its own [Frictional log](2026-12-31-weekly-presentation/FRICTIONAL.md).

## Hours

[HOURS.md](HOURS.md) lists hours for every week.

## Brutalist videos

Weeks 1–2 made on 9 Dec 2026, Week 3 on 15 Dec and Weeks 4–5 on 28 Dec, with the Brutalist toolkit (Kokoro voice `af_bella`, 4K).
The Weeks 1–3 renders are uploaded to the shared fellows Drive folder `RL-Environment-Himanshu-Laddhad`; the Weeks 4–5 uploads are pending. Script, sources and
fact-check for each are in its folder.

| Week | Type | Video | Folder |
|---|---|---|---|
| 1 | STEM / AI | Look-Ahead Bias, Explained (2 min 38 s) | [2026-12-06-look-ahead-bias-video](2026-12-06-look-ahead-bias-video/) |
| 1 | Progress | Pipeline-Induced Alpha, Week 1 (2 min 15 s) | [2026-12-06-pia-week-1-progress-video](2026-12-06-pia-week-1-progress-video/) |
| 2 | STEM / AI | Reward: How an RL Agent Learns to Trade (2 min 31 s) | [2026-12-10-rl-reward-video](2026-12-10-rl-reward-video/) |
| 2 | Progress | Pipeline-Induced Alpha, Week 2 (2 min 12 s) | [2026-12-10-pia-week-2-progress-video](2026-12-10-pia-week-2-progress-video/) |
| 3 | STEM / AI | Two Clocks: Bitemporal Data, Explained (2 min 38 s) | [2026-12-15-bitemporal-data-video](2026-12-15-bitemporal-data-video/) |
| 3 | Progress | Pipeline-Induced Alpha, Week 3 (2 min 9 s) | [2026-12-15-pia-week-3-progress-video](2026-12-15-pia-week-3-progress-video/) |
| 4 | STEM / AI | Zero Errors in Fifty: What a Clean Check Proves (2 min 16 s) | [2026-12-28-zero-errors-video](2026-12-28-zero-errors-video/) |
| 4 | Progress | Pipeline-Induced Alpha, Week 4 (2 min 10 s) | [2026-12-28-pia-week-4-progress-video](2026-12-28-pia-week-4-progress-video/) |
| 5 | STEM / AI | The Split Trap: Prices That Know the Future (2 min 32 s) | [2026-12-28-split-trap-video](2026-12-28-split-trap-video/) |
| 5 | Progress | Pipeline-Induced Alpha, Week 5 (2 min 9 s) | [2026-12-28-pia-week-5-progress-video](2026-12-28-pia-week-5-progress-video/) |

Two toolkit quality checks were waived for these videos (frame fill, minimum
label size); each folder's FRICTIONAL.md says why.

## Notes on how the work was done

I used Claude (Claude Code) as a coding assistant throughout. In Week 2, Claude
wrote most of the pipeline code at my direction while I was preparing for
interviews. In Weeks 3, 4 and 5, Claude wrote the code at my request. I have reviewed
the code for all of these weeks. The Frictional logs say what Claude contributed and what I accepted, changed
or left open.
