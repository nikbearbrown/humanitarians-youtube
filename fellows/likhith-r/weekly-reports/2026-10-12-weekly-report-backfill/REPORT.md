# Weekly Report — Backfill: October 12 – 18, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done October 12 – 18, 2026. Written from that week's [hours record](../../weekly-hours/2026-10-12-weekly-hours.md) and the work folders it links.

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 21 · [weekly-hours/2026-10-12-weekly-hours.md](../../weekly-hours/2026-10-12-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (19 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *How Coding Agents Navigate Code* and *Monorepos vs. Polyrepos*.
2. **YouTube review-pipeline automation** (2 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| How Coding Agents Navigate Code | 10 | [16:9](https://drive.google.com/file/d/1Rf-OmOW3hoj99Ar-LsFMMEgC9V5DNUrl/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1_8_BpXzeBqm8JzLfnpPIdl_SPbnfpsjQ/view?usp=sharing) | [2026-10-15-how-coding-agents-navigate-code/](../../2026-10-15-how-coding-agents-navigate-code/) | [Fact-check](../../2026-10-15-how-coding-agents-navigate-code/FACTCHECK.md) (signed off) · [Sources](../../2026-10-15-how-coding-agents-navigate-code/SOURCES.md) · [Evidence](../../2026-10-15-how-coding-agents-navigate-code/evidence/) · [Script](../../2026-10-15-how-coding-agents-navigate-code/SCRIPT.md) · [Build log](../../2026-10-15-how-coding-agents-navigate-code/BUILD-LOG.md) · [Frictional log](../../2026-10-15-how-coding-agents-navigate-code/FRICTIONAL.md) |
| Monorepos vs. Polyrepos | 9 | [16:9](https://drive.google.com/file/d/16tJUixU1YwyD2Td6-qA0RSeTmZx3AcTd/view?usp=sharing) · [9:16](https://drive.google.com/file/d/13Gg8e8KlvQ_1x2zRWFWQU2cIXaA5VNUo/view?usp=sharing) | [2026-10-17-monorepos-vs-polyrepos/](../../2026-10-17-monorepos-vs-polyrepos/) | [Fact-check](../../2026-10-17-monorepos-vs-polyrepos/FACTCHECK.md) (signed off) · [Sources](../../2026-10-17-monorepos-vs-polyrepos/SOURCES.md) · [Evidence](../../2026-10-17-monorepos-vs-polyrepos/evidence/) · [Script](../../2026-10-17-monorepos-vs-polyrepos/SCRIPT.md) · [Build log](../../2026-10-17-monorepos-vs-polyrepos/BUILD-LOG.md) · [Frictional log](../../2026-10-17-monorepos-vs-polyrepos/FRICTIONAL.md) |

- **How Coding Agents Navigate Code.** A 60-second explainer on how AI coding agents navigate a codebase they have never seen: map the project, search for what the bug mentions, make a small edit, run the tests, and loop on the result. Sources: Anthropic's Claude Code documentation, "Claude Code: Best practices for agentic coding" and "Building effective agents".
- **Monorepos vs. Polyrepos.** A 60-second explainer on monorepos versus polyrepos: one repository with a single history and atomic cross-project commits, versus one repository per project with independent ownership, and the tooling (sparse checkout, build caching) monorepos need at scale. Sources: Google's 2015 description of its monorepo, git sparse-checkout documentation, Bazel remote caching documentation.

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. Pipeline and other work

| Work | Hours | Evidence |
|---|---:|---|
| YouTube review-pipeline automation | 2 | — |

## Records

- Hours: [weekly-hours/2026-10-12-weekly-hours.md](../../weekly-hours/2026-10-12-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [How Coding Agents Navigate Code](../../2026-10-15-how-coding-agents-navigate-code/FRICTIONAL.md) · [Monorepos vs. Polyrepos](../../2026-10-17-monorepos-vs-polyrepos/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)
