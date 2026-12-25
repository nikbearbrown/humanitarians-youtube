# Saurabh K.

**Agreement end date (per Fellows roster):** January 31, 2027

**Role:** AI Software Engineer  
**Project:** Known Unknowns — Iacon Optimus Program, from 2026-11-01  
**Previous project:** Brutalist — explainer and progress videos (trial month, complete)  
**GitHub:** [@K-sau07](https://github.com/K-sau07)  
**Organization:** [Humanitarians AI](https://www.humanitarians.ai) (Iacon Optimus Program — Prof. Nik Bear Brown & Dev Shah)  
**Group:** Brutalist team (through 2026-10)  
**Reports to:** Shilpa V. (Iacon Optimus, from 2026-11)  
**Kokoro voice:** `am_onyx` — chosen for this series and kept across every episode  
**Last updated:** 2026-12-20

## Status

On the **Iacon Optimus Program** since 2026-11-01, working on **Known Unknowns** — a research
project in the Cognitive Architectures vertical of the Nenyax `team-work` repository, proposed
2026-11-12 and approved by Dhruv (@dhruv0206) on 2026-11-13.

The question I am working on: when a system does not have enough to answer, can it say what it is
missing by name, instead of giving a confidence score? Four parts so far. The first three build the
measuring tools and check them. The fourth puts the question to a model, and the model scores 0 out
of 58 on the test that matters.

The research has its own video series as well: eight reels covering Parts 1 to 4, four STEM AI
explainers and four weekly progress reels, on the shared Drive since the week of 8 December.

The Brutalist trial month before it is complete — six videos across three weeks, all
documented in this folder.

## What the role covers

Building the explainer and progress reels in this folder end to end — research, beat
sheet, narration, figures, and every gate the toolkit runs before a master is cut. The
week-3 progress reel adds hand-authored Manim figures, so the scene code is part of the
work rather than only the writing.

Alongside the production work: reviewing finished videos and handling upload, submitted
for the professor's approval.

## What's in this folder

One folder per reporting week. Each holds every video made that week, and each video keeps
its own `beat_sheet.json`, README, evidence trail and `FRICTIONAL.md`.

- [`week-1/`](week-1/README.md) — 2026-10-14 to 2026-10-20. Two videos:
  - `explainer-mcp-explained/` — MCP, Explained. 2:41, 11 beats.
  - `progress-week-1/` — Brutalist, Week One. 1:52, 9 beats.
- [`week-2/`](week-2/README.md) — reporting week **[TODO — confirm]**. Two videos:
  - `explainer-agents-on-their-own/` — Agents, On Their Own. 2:14, 10 beats.
  - `progress-week-2/` — Brutalist, Week Two. 2:00, 9 beats.
- [`week-3/`](week-3/README.md) — reporting week **[TODO — confirm]**. Two videos:
  - `explainer-calling-voice-ai/` — Calling Voice AI. 1:59, 10 beats.
  - `progress-week-3/` — Repo Sensei, Week Three. 2:27, 20 beats, 13 drawn in Manim.

Iacon Optimus work, from 2026-11-01, is filed in dated folders rather than numbered weeks. One
folder per reporting week, each with its README, its Frictional log, and the slides presented that
week where slides were presented:

- [`2026-11-01-optimus-onboarding/`](2026-11-01-optimus-onboarding/README.md) — period opened.
- [`2026-11-03-optimus-week-1-onboarding/`](2026-11-03-optimus-week-1-onboarding/README.md) —
  3–9 Nov. Brutalist close-out and Arkenos onboarding. A light week, and I say so.
- [`2026-11-10-optimus-week-2-known-unknowns-part-1/`](2026-11-10-optimus-week-2-known-unknowns-part-1/README.md) —
  10–16 Nov. Project proposed and approved. Part 1: the required evidence can be computed for about
  a third of cases, at a coverage the tool measures and reports. 0.33 to 0.79–0.92 over 4,815
  definitions.
- [`2026-11-17-optimus-week-3-known-unknowns-part-2/`](2026-11-17-optimus-week-3-known-unknowns-part-2/README.md) —
  17–23 Nov. Part 2: a census of 3,263 closures shows the quality filter's bias reverses sign
  between repositories, so nothing can be pooled.
- [`2026-11-24-optimus-week-4-known-unknowns-part-3/`](2026-11-24-optimus-week-4-known-unknowns-part-3/README.md) —
  24–30 Nov. Part 3: built the task harness and the grader, then measured the grader. A static
  analyser solves the obvious task outright, so I built the `occluded` condition where it cannot.
- [`2026-12-01-optimus-week-5-known-unknowns-part-4/`](2026-12-01-optimus-week-5-known-unknowns-part-4/README.md) —
  1–7 Dec. Part 4: the first model measurements. The model names the occluded definition in 0 of 58
  tasks, 0.000 in every repository. With slides.
- [`2026-12-08-optimus-week-6-known-unknowns-part-5/`](2026-12-08-optimus-week-6-known-unknowns-part-5/README.md) —
  8–14 Dec. Part 5: a second model family, from a different vendor, on identical tasks. Also 0 —
  0 of 55 and 0 of 56. The two models separate on the easy condition and are indistinguishable on
  the hard one. Also found that week 5's tasks could not be rebuilt, and fixed the sampler. The
  eight reels covering Parts 1 to 4 went up on the shared Drive this week.
- [`2026-12-15-optimus-week-7-closing-part-5/`](2026-12-15-optimus-week-7-closing-part-5/README.md) —
  15–21 Dec. No new result, by choice: finished the `k = 0` control arm Part 5 had left at 14 tasks
  and the figures held, 0.532 to 0.533. Finishing it turned up two tools that could not reopen their
  own committed files, which is Part 5's lesson one layer down. Cleared the last factcheck rows on
  the four explainers, so the reels can go out. A short working week.

Weekly hours records live in [`weekly-hours/`](weekly-hours/README.md).
Renewal requests live in [`renewal-requests/`](renewal-requests/README.md).

**Reporting weeks for weeks 2 and 3 are not yet confirmed.** Week 1 is dated from the
render timestamps on disk. Weeks 2 and 3 were both built on 2026-10-26, so the calendar
boundary between them is the fellow's to set rather than inferred here.

## Renders

Per the collection rule, rendered media is not committed here. Everything is on the shared Drive:
<https://drive.google.com/drive/folders/1LEVPhkELBUQBtHTcdykCaaczGpYg38-q>

- The six Brutalist videos — twelve masters, a 4K landscape and a 4K vertical of each.
- The eight Known Unknowns reels — sixteen masters, again in both orientations. Four STEM AI
  explainers (Confidently Wrong, The Average That Lies, Who Grades the Grader?, What a Zero Means)
  and four weekly progress reels, one pair for each of research Parts 1 to 4. Every figure on
  screen is my own measurement, and the responses behind it are committed in the project folder.
  Their sources — beat sheets, shot lists, factchecks and gate reports, landscape and vertical —
  are in [`known-unknowns-videos/`](known-unknowns-videos/README.md).

Each video README still carries a per-video viewing-link slot marked NOT PROVIDED; those are
pending the PM's pre-approval of the individual links.

## Frictional log

Every work subfolder here carries its own `FRICTIONAL.md` — a dated record of the process
behind that specific piece of work, kept beside the evidence it describes: what was tried
and expected, where it resisted and what was done next, what Claude or another person
contributed and what was accepted, changed or rejected, and what is now understood or
still open. Append as you go; never rewrite an earlier entry. It is not graded and not a
performance review. See <https://www.humanitarians.ai/fellows> for what an entry contains.
