# FACTCHECK — inside-agent
| Beat | Claim | Source | Status |
|---|---|---|---|
| B02 | One Python block per step; session holds collection; output cut to ~3,000 characters; collection never in the model's context | RESEARCH_PLAN §4.1, §4.4 | ✅ |
| B03 | Tools: search, grep, read, llm/llm_map, note/notes, submit | RESEARCH_PLAN §4.3; src/arepl/repl/worker.py | ✅ |
| B04 | grep(pattern, ids=...) composes, e.g. grep("B", ids=grep("A")) | RESEARCH_PLAN §4.3; worker.py grep signature | ✅ |
| B05 | Separate worker, no API key; files/network/processes blocked by audit hook; 30 s timeout; every model call through the harness | RESEARCH_PLAN §4.4 | ✅ |
| B06 | Fact-by-fact check: each fact needs a word-for-word quote found in the cited passage, else rejected | RESEARCH_PLAN §14 (support check made fact by fact) | ✅ |
| B07 | 15-step limit (the only visible limit); final answer from notes; checked once, no retry | RESEARCH_PLAN §4.5; src/arepl/agent/loop.py _final_answer | ✅ |
| B08 | Change 4 kept; change 5 reverted (correct-and-supported fell); agent frozen 2026-11-23 | RESEARCH_PLAN §14 | ✅ |
| B06 example | "the kitchen", passages p3780/p6021 | illustrative | ✅ labelled example |
