# Drift: Why Your Model Gets Worse While You Do Nothing

**Series:** AI/STEM Explainers  
**Channel:** @HumanitariansAI  
**Date:** 2026-10-02  

## Description

An AI/STEM explainer on data and concept drift: how a deployed model silently degrades as the world changes underneath it, even though the code never changed.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | You train a model, deploy it, move on. Six months later its predictions are quietly wrong. Nothing changed in the code. |
| B01 | BLUF | A model learns the world at training time — but the world keeps moving, and the model stays frozen. |
| B02 | Illustrate | Data drift: inputs change (pre-2020 shopping behavior meets a post-pandemic world). Concept drift: the relationship itself changes. |
| B03 | Mechanism | Standard monitoring watches latency and uptime — not whether predictions still match reality. |
| B04 | Consequence | No crash, no alert — just a slow decline in quality that compounds until someone notices too late. |
| BVDT | Verdict | Shipping a model is the start of its life, not the end — monitor the world, not just the server. |
| BHTF | Your Turn | Take any model in production; check prediction distributions over time, not just error rates. |
| BOUT | Outro | Drift: the model that rots while the code stands still. Monitor the world and retrain. |

## Key Takeaway

> "Shipping a model is the start of its life, not the end."
