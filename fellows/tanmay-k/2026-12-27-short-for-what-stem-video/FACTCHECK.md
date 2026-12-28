# FACTCHECK (2026-12-24)

| # | Claim | Verdict | Source |
|---|---|---|---|
| 1 | A Claude Code subagent runs in its own context window and returns only the summary | SUPPORTED (quoted by fetch agent) | code.claude.com/docs/en/sub-agents, introduction |
| 2 | "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries" | SUPPORTED | anthropic.com/engineering/multi-agent-research-system, 2025-06-13 |
| 3 | Subagents may store work externally and pass lightweight references back | SUPPORTED | same, appendix |
| 4 | Overly aggressive compaction can lose context "whose importance only becomes apparent later" | SUPPORTED. It is said of compaction, not of subagent reports; narrate it that way | anthropic.com/engineering/effective-context-engineering-for-ai-agents, 2025-09-29 |
| 5 | Sub-agent summaries are often 1,000 to 2,000 tokens | SUPPORTED; not narrated | same |
| 6 | Information bottleneck: relevant information in one signal is defined relative to another | SUPPORTED from the abstract only | Tishby, Pereira, Bialek, arXiv physics/0004057 (1999 paper, posted 2000) |
| 7 | 20%, 3%, fewer than 1 in 200, 40%, 15%, 89%, 1.25 documents | MODEL | MEASUREMENTS.md |

The claim 1 and 6 pages were re-fetched before upload (below). The claim 6 citation was confirmed by search of bibliographic records: 37th Allerton Conference, 1999, pp. 368-377 (proceedings not opened).

**Not claimed:** that real subagents fail at these rates; that any product behaves like the model; that the idea is new.

## Page re-check before upload (2026-12-25)
The four cited pages were fetched again by a fetch agent (not read by eye in a browser). All on-screen quotes appear verbatim: Claude Code sub-agents docs, Anthropic multi-agent research post (both sentences),
Anthropic context-engineering post, and the arXiv 0004057 abstract (X and Y are math markup there). arXiv shows a 2000 submission date; the "1999" on screen is the Allerton conference year confirmed earlier.
