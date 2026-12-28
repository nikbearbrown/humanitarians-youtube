# Why 99% Accuracy Can Be a Terrible Model

**Series:** AI/STEM Explainers  
**Channel:** @HumanitariansAI  
**Date:** 2026-09-25  

## Description

An AI/STEM explainer on the accuracy paradox: how a model can score 99% and be useless, and why precision and recall matter more than raw accuracy on imbalanced problems.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | A fraud detector with 99% accuracy — built live, in one minute. It never flags any fraud at all. |
| B01 | BLUF | Accuracy = fraction correct. When one class is rare, always predicting the majority scores high and does nothing. |
| B02 | Illustrate | Precision: of everything I flagged, how many were real? Recall: of all real cases, how many did I catch? |
| B03 | Mechanism | Precision and recall trade off — flag more and recall rises, but precision falls, and vice versa. |
| B04 | Consequence | The metric choice is a decision: cancer screening should favor recall; spam filters should favor precision. |
| BVDT | Verdict | Accuracy is a trap on imbalanced problems — high numbers can hide a model that never detects the rare thing. |
| BHTF | Your Turn | For any classifier with a great accuracy score, ask: what fraction of the data is the rare class? |
| BOUT | Outro | On rare problems, trust precision and recall, not accuracy. |

## Key Takeaway

> "A high accuracy score can hide a model that does absolutely nothing useful."
