# FACTCHECK — rlm-repl
Source: Zhang, Kraska & Khattab, Recursive Language Models, arXiv 2512.24601 (v3).


| Claim | Source | Verdict |
|---|---|---|
| RLM: prompt stored as a variable in a persistent Python REPL; model writes code to examine and decompose it; recursive sub-calls over snippets | arXiv 2512.24601 abstract + §2 | ✅ |
| Model sees constant-size metadata (length, short prefix); only a truncated printout returns each turn | arXiv 2512.24601 §2 | ✅ |
| Sub-calls made from inside code loops; results kept in variables; answer finalized from a variable | arXiv 2512.24601 §2 | ✅ |
| Context rot: performance degrades as inputs grow, worse on harder tasks | cited in paper's intro (Hong et al., 2025); Fig. 1 | ✅ (B02 curve is labelled schematic) |
| BrowseComp-Plus (1K docs, 6–11M tokens), GPT-5: base 0.0, CodeAct+BM25 51.0, compaction 70.5, RLM depth 1 91.3 | arXiv 2512.24601 Table 1 | ✅ ("summarizing agent" = compaction; "search agent" = CodeAct + BM25) |
| Limits: needs strong coding ability; first decomposition matters; sub-call costs can grow | arXiv 2512.24601, limitations | ✅ (partly from a summarized section of the paper) |
| Critique: no reliable advantage over keyword search on multi-document search | RESEARCH_PLAN.md §2 (NeurIPS 2026, OpenReview EP6juBg2Vz) | ⚠️ not independently fetched; worded as one critique's finding |
| Project: REPL loop with search, grep, notes, submit with citations | agentic-repl-v2 RESEARCH_PLAN.md §4.3 | ✅ |
| "8,000,000 characters" in B04 | illustrative | ✅ labelled as an example |
