# FACTCHECK — agent-rework
All numbers re-computed from version 1 scorecards, the LongBench v2 paper and the version 2 plan. No version 2 results in this video.

| Claim | Source | Status |
|---|---|---|
| LongBench v2 55.3% (278/503) | longbench_v2_scorecard.json | ✅ |
| Human experts 53.7% (15 min); 4 options | LongBench v2 abstract | ✅ |
| BABILong 93% (186/200) | babilong_grand_200_scorecard.json | ✅ |
| No no-document baseline on LongBench | run_longbench_benchmark.py; no scorecard | ✅ |
| All 503 used in development; 50 re-run after changes | both LongBench scorecards (same IDs) | ✅ |
| 112 answers named 2+ options, 41 scored correct | scorecard + regex (runner line 35) | ✅ |
| Same 50 rerun: 14 answers changed | both scorecards | ✅ |
| BABILong-style worked example in prompt | agent/prompts.py (committed) | ✅ |
| 88% (176/200) without it | babilong_grand_200_domain_agnostic.json | ✅ (other wording also changed) |
| Version 2 design, datasets, sealed runs, tuning split | RESEARCH_PLAN.md §4–§8; once_runs.json | ✅ |
