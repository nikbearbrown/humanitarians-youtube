# Weekly Report — Backfill: September 28 – October 4, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done September 28 – October 4, 2026. Written from that week's [hours record](../../weekly-hours/2026-09-28-weekly-hours.md) and the work folders it links.

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 23 · [weekly-hours/2026-09-28-weekly-hours.md](../../weekly-hours/2026-09-28-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (21 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *Graph Databases and Cypher* and *Why AWS Bedrock Exists*.
2. **Final masters for the first six videos — outro fix, type-check fixes, Drive uploads** (2 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| Graph Databases and Cypher | 12 | [16:9](https://drive.google.com/file/d/1ZBYDP9I0G9hrcCbxuebPeMMlmiEXtgwA/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1s8YVoHdLYlYsF6XkhGooEqrOq3bYlZMT/view?usp=sharing) | [2026-10-02-graph-databases-and-cypher/](../../2026-10-02-graph-databases-and-cypher/) | [Fact-check](../../2026-10-02-graph-databases-and-cypher/FACTCHECK.md) (signed off) · [Sources](../../2026-10-02-graph-databases-and-cypher/SOURCES.md) · [Evidence](../../2026-10-02-graph-databases-and-cypher/evidence/) · [Script](../../2026-10-02-graph-databases-and-cypher/SCRIPT.md) · [Build log](../../2026-10-02-graph-databases-and-cypher/BUILD-LOG.md) · [Frictional log](../../2026-10-02-graph-databases-and-cypher/FRICTIONAL.md) |
| Why AWS Bedrock Exists | 9 | [16:9](https://drive.google.com/file/d/18Dg_jwDBVlHofRh__-Fj7wJFvooQIGWy/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1cyE9aTY_gxsksV0QLW05Z5upQzbyUEpX/view?usp=sharing) | [2026-10-03-why-aws-bedrock-exists/](../../2026-10-03-why-aws-bedrock-exists/) | [Fact-check](../../2026-10-03-why-aws-bedrock-exists/FACTCHECK.md) (signed off) · [Sources](../../2026-10-03-why-aws-bedrock-exists/SOURCES.md) · [Evidence](../../2026-10-03-why-aws-bedrock-exists/evidence/) · [Script](../../2026-10-03-why-aws-bedrock-exists/SCRIPT.md) · [Build log](../../2026-10-03-why-aws-bedrock-exists/BUILD-LOG.md) · [Frictional log](../../2026-10-03-why-aws-bedrock-exists/FRICTIONAL.md) |

- **Graph Databases and Cypher.** A 60-second explainer on graph databases: they store nodes and edges directly and follow those edges when you query, so a three-hop question is a pattern in Cypher instead of three joins in SQL. Sources: Neo4j Cypher Manual, Neo4j's graph database guide, openCypher.
- **Why AWS Bedrock Exists.** A 60-second explainer on Amazon Bedrock: a managed service that gives one API to foundation models from many providers, with no servers to run, so switching models is mostly a change of model ID. Sources: AWS documentation for Amazon Bedrock, the Converse API, Guardrails, model customization and Agents.

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. Other work

| Work | Hours | Evidence |
|---|---:|---|
| Final masters for the first six videos — outro fix, type-check fixes, Drive uploads | 2 | [Jev build log](../../2026-09-26-system-one-models-and-jev/BUILD-LOG.md) · [Spec build log](../../2026-09-26-spec-driven-development/BUILD-LOG.md) |

## Records

- Hours: [weekly-hours/2026-09-28-weekly-hours.md](../../weekly-hours/2026-09-28-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [Graph Databases and Cypher](../../2026-10-02-graph-databases-and-cypher/FRICTIONAL.md) · [Why AWS Bedrock Exists](../../2026-10-03-why-aws-bedrock-exists/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)
