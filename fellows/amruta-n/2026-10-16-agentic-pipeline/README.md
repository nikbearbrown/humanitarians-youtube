# One Event, Counted Once — Sprint 5

**Series:** Agentic Runway-Risk Intelligence Pipeline — Sprint 5  
**Channel:** @HumanitariansAI  
**Date:** 2026-10-16  

## Description

Sprint 5 of the Agentic Runway-Risk Intelligence Pipeline: using embeddings to merge duplicate signals (one event, counted once), wiring the full pipeline into the scorer, and keeping the human gate so only validated signals are scored. The teach: automate the plumbing, but let the human decide what counts.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | Pipeline gathers and structures signals — but the same event covered by five sources looks like five events. |
| B01 | Problem | Duplicates in a risk tool inflate scores — the same layoff counted three times triples the apparent severity. |
| B02 | Ask | Two parts: deduplicate by meaning using embeddings, then wire the full pipeline into the scorer. |
| B03 | Code | Embedding dedup: each headline becomes a point in meaning-space; cosine similarity catches same-event duplicates. |
| B04 | Output | Full chain runs for the first time — and the most important line: scorer shows "no validated signals yet." |
| B05 | Change | Could have auto-scored everything for a demo-friendly number; kept the human gate instead. |
| BVDT | Verdict | Deduplicate by meaning, not words. And automate the plumbing, not the judgment. |
| BHTF | Your Turn | In any pipeline: am I counting the same thing more than once? And where is the human check? |
| BOUT | Outro | Next week: give the pipeline a memory — persist runs, track trends over time. |

## Key Takeaway

> "Automate the plumbing, but let the human decide what counts."
