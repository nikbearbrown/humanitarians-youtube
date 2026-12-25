# The Temperature Trap

**Series:** AI/STEM Explainers  
**Channel:** @HumanitariansAI  
**Date:** 2026-09-04  

## Description

An AI/STEM explainer on the "temperature" setting: widely used to make model output "more creative," but few understand it reshapes the probability distribution — trading accuracy for variety. The teach is that temperature buys diversity by spending correctness.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Ask | Folk wisdom says "turn up temperature = more creative" — but that's not quite what's happening. |
| B01 | BLUF | At each step the model has a ranked list of next words; temperature reshapes that distribution. |
| B02 | Illustrate | "The capital of France is ___": at low temp, Paris wins easily; at high temp, other words get a real chance. |
| B03 | Mechanism | Temperature divides logit scores before softmax — small divisor sharpens, large divisor flattens. |
| B04 | Consequence | Raising temp for "more interesting" product descriptions also raises the chance of wrong facts. |
| BVDT | Verdict | Temperature is a diversity-for-accuracy trade, not a magic creativity dial — know which you're buying. |
| BHTF | Your Turn | Run one prompt at low, medium, and high temperature; measure accuracy vs. variety, don't just feel it. |
| BOUT | Outro | Temperature trades truth for surprise — next: why a language model can't count. |

## Key Takeaway

> "Temperature buys diversity by spending correctness."
