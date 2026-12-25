# A Memory for the Machine — Sprint 6

**Series:** Agentic Runway-Risk Intelligence Pipeline — Sprint 6  
**Channel:** @HumanitariansAI  
**Date:** 2026-10-23  

## Description

Sprint 6 of the Agentic Runway-Risk Intelligence Pipeline: giving the pipeline a memory by persisting every run to DuckDB, adding an honest per-brief confidence score, and showing how a company's risk moves over time. The teach: a single snapshot can't show a trend — you have to remember.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | The pipeline produces good snapshots — but every run vanishes; there's no memory of yesterday. |
| B01 | Problem | Without persistence, every run is an island — no trend, no history, no way to see risk moving. |
| B02 | Ask | Three deliverables: persist runs to DuckDB, add a per-brief confidence score, show trend over time. |
| B03 | Code | Confidence score kept transparent: starts from signal count, penalized for unvalidated signals — no black box. |
| B04 | Output | First run stored: OpenAI brief confidence at 17/100 — low, because nothing is validated yet. |
| B05 | Change | Could have rounded up the score or hidden the unvalidated flag; left it honest instead. |
| BVDT | Verdict | A snapshot answers "what now?" A trend answers "which direction?" You need memory for the second. |
| BHTF | Your Turn | For any metric you report: are you showing a snapshot or a trend? Do you need both? |
| BOUT | Outro | Next week: a snapshot becomes a direction, and an honest low score tells you when not to trust it. |

## Key Takeaway

> "A single snapshot can't show a trend — you have to remember."
