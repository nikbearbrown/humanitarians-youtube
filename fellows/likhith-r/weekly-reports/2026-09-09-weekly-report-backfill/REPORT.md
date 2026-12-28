# Weekly Report — Backfill: September 9 – 13, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done September 9 – 13, 2026. Written from that week's [hours record](../../weekly-hours/2026-09-09-weekly-hours.md) and the work folders it links.

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 22 · [weekly-hours/2026-09-09-weekly-hours.md](../../weekly-hours/2026-09-09-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (10 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *Why MCP Exists* and *RAG Pipelines, End to End*.
2. **Understanding the Brutalist toolkit — setup, documentation, skills and worked examples** (12 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| Why MCP Exists | 5 | [16:9](https://drive.google.com/file/d/1XgCF1TcB2SXm0boignP44NhPpXfPC4ll/view?usp=sharing) · [9:16](https://drive.google.com/file/d/12da0N5sWIHYEPASazZzt_4JBonPygMEZ/view?usp=sharing) | [2026-09-10-why-mcp-exists/](../../2026-09-10-why-mcp-exists/) | [Fact-check](../../2026-09-10-why-mcp-exists/FACTCHECK.md) (signed off) · [Sources](../../2026-09-10-why-mcp-exists/SOURCES.md) · [Evidence](../../2026-09-10-why-mcp-exists/evidence/) · [Script](../../2026-09-10-why-mcp-exists/SCRIPT.md) · [Build log](../../2026-09-10-why-mcp-exists/BUILD-LOG.md) · [Frictional log](../../2026-09-10-why-mcp-exists/FRICTIONAL.md) |
| RAG Pipelines, End to End | 5 | [16:9](https://drive.google.com/file/d/1bmhecBOWpSr87jRvU2nZN--9O2v5EQKK/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1SYug4iIR2UrcBJieQnkAVLnLj4YSeNYU/view?usp=sharing) | [2026-09-11-rag-pipelines-end-to-end/](../../2026-09-11-rag-pipelines-end-to-end/) | [Fact-check](../../2026-09-11-rag-pipelines-end-to-end/FACTCHECK.md) (signed off) · [Sources](../../2026-09-11-rag-pipelines-end-to-end/SOURCES.md) · [Evidence](../../2026-09-11-rag-pipelines-end-to-end/evidence/) · [Script](../../2026-09-11-rag-pipelines-end-to-end/SCRIPT.md) · [Build log](../../2026-09-11-rag-pipelines-end-to-end/BUILD-LOG.md) · [Frictional log](../../2026-09-11-rag-pipelines-end-to-end/FRICTIONAL.md) |

- **Why MCP Exists.** A 60-second explainer on why the Model Context Protocol exists when APIs already let software talk to software: each tool becomes one MCP server that any agent can discover and call the same way, on top of the real API. Sources: Anthropic, "Introducing the Model Context Protocol" (2024), and the MCP specification.
- **RAG Pipelines, End to End.** A 60-second explainer on retrieval-augmented generation: instead of retraining a model on your documents, embed and store them as vectors, retrieve the closest chunks for each question, and ground the answer in them. Sources: Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (NeurIPS 2020).

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. Other work

| Work | Hours | Evidence |
|---|---:|---|
| Understanding the Brutalist toolkit — setup, documentation, skills and worked examples | 12 | [Fellow index](../../README.md) |

## Records

- Hours: [weekly-hours/2026-09-09-weekly-hours.md](../../weekly-hours/2026-09-09-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [Why MCP Exists](../../2026-09-10-why-mcp-exists/FRICTIONAL.md) · [RAG Pipelines, End to End](../../2026-09-11-rag-pipelines-end-to-end/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)
