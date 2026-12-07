# Gomathy S.

**Role:** AI Engineer  
**Project:** Mycroft insider-trading signal agent (AI agents) and Brutalist videos  
**Project manager:** Sanjana R.  
**GitHub:** [@GomathySelvamuthiah](https://github.com/GomathySelvamuthiah)

AI Engineer fellow working on the Mycroft insider-trading signal agent, financial data engineering, AI agents, and Brutalist technical explainers. My work includes building data pipelines, defining research rules, developing signal-generation and agent workflows, and creating technical video content.

## What's in this folder

This folder contains the supporting project files, weekly reports, research documentation, and evidence for my fellowship work.

- Mycroft insider-trading signal agent development and research documentation.
- Brutalist video project folders, including supporting production files.
- Weekly reports and summary decks.
- [Weekly hours summary](HOURS.md) · [Detailed weekly breakdowns](weekly-hours/README.md)

## Week of 2026-11-30 — PR #530

- Looked up all 4,005 issuers on EDGAR, including 508 funds, and registered Rules 12–14 before any cluster existed.
- Built SIGNALS: 4,341 clusters, including 518 STRONG and 3,823 WATCH signals. Cleared G4.
- Built the LangGraph agent stage and cleared G5: all 25 sampled filing links resolve on sec.gov.

## Week of 2026-11-16 — PR #529

- Committed Rules 10–11.
- Retried the no-data price symbols once, with a SPY control; 4 symbols recovered.
- Added the `unpriced_current` halting check and cleared G3 at 81.96% in-scope coverage.
- Brought this folder in line with `fellows/README.md` (PR #430).

## Week of 2026-11-09 — PR #528

- Registered Rules 7–9 before any return was viewed; built ENRICH (80.09% price coverage after Rule 9).
- Drafted the share-type classifier and Rules 10–11 (committed November 20).
- Created the project-update video *Most Insider Trades Aren't Buys* (PR #386).
- Opened `nikbearbrown/mycroft` PR #86.

## Week of 2026-11-02 — PR #527

- Built INGEST, PARSE, and GIGO for the insider-signals module.
- Pre-registered Rules 1–6, 2a, and 2b before any price or return existed.
- Cleared G1 and G2 for the study period 2023 Q2–2026 Q3 (78,495 buys promoted).
- Wrote the research plan.

## Frictional log

Every work subfolder carries its own `FRICTIONAL.md` — a dated record of the process behind that specific piece of work, kept beside the evidence it describes.

Entries document what was tried and expected, where the work encountered resistance, what was done next, what Claude or another person contributed, what I accepted, changed, or rejected, and what is now understood or still open.

Append as you go; never rewrite an earlier entry. It is not graded and not a performance review. See [Humanitarians AI Fellows](https://www.humanitarians.ai/fellows) for what an entry contains.
