# Data Leakage: The Bug That Makes Your Model Look Brilliant

**Series:** AI/STEM Explainers  
**Channel:** @HumanitariansAI  
**Date:** 2026-09-18  

## Description

An AI/STEM explainer on data leakage: when test-set or future information secretly enters training, producing fake-perfect results that collapse in production. The teach: if it looks too good, suspect leakage before you celebrate.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | 99% accuracy. You celebrate. You ship it. It fails immediately in production. |
| B01 | BLUF | Data leakage: information the model shouldn't have during training sneaks in and inflates every metric. |
| B02 | Illustrate | A patient-disease predictor with a hidden "treatment received" column — the model learns the outcome, not the signal. |
| B03 | Mechanism | Leakage hides in features known only after the outcome, global scaling before splitting, or a leaky target proxy. |
| B04 | Consequence | No error, no warning — just suspiciously good numbers that collapse the moment real data arrives. |
| BVDT | Verdict | When a model looks too good to be true, leakage is the first thing to check. |
| BHTF | Your Turn | Take your highest-performing feature; ask — could this only be known after the outcome has already happened? |
| BOUT | Outro | Split your data first, and question the scores that make you smile. |

## Key Takeaway

> "If it looks too good to be true, suspect leakage before you celebrate."
