# Run It Twice, Get the Same Answer

**Series:** AI/STEM Explainers  
**Channel:** @HumanitariansAI  
**Date:** 2026-11-20  

## Description

An AI/STEM explainer on idempotency in data pipelines: why retries create duplicate data, and how to design jobs that can safely run again. The teach: every pipeline will rerun, so make reruns harmless.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Ask | A nightly job fails halfway. The scheduler retries it. The job succeeds — and now the data is loaded twice. |
| B01 | BLUF | A pipeline is idempotent if running it twice gives the same result as running it once — reruns are inevitable. |
| B02 | Illustrate | A plain insert job times out halfway, retries, and loads the first half twice — duplicates with no error message. |
| B03 | Mechanism | Two fixes: "insert or replace" that overwrites existing rows on a matched key, or deleting the partition before every load. |
| B04 | Consequence | Duplicate data is one of the quietest bugs in data engineering — it inflates metrics, double-counts events, corrupts totals. |
| BVDT | Verdict | Assume every job will run more than once — eventually it will. Make the write step safe to repeat from the start. |
| BHTF | Your Turn | Find the write step in one pipeline you own. Is it a plain insert? If yes, ask what happens if it runs twice. |
| BOUT | Outro | Run it twice, get the same answer — that's a pipeline you can trust. |

## Key Takeaway

> "Every pipeline will rerun eventually — make reruns harmless from the start."
