# Lost in the Middle: Why a Bigger Context Window Doesn't Fix Everything

**Series:** AI/STEM Explainers  
**Channel:** @HumanitariansAI  
**Date:** 2026-10-16  

## Description

An AI/STEM explainer on the "lost in the middle" effect: models attend well to the start and end of a long input but miss information buried in the middle.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | You paste a huge document, ask a question, and the answer is wrong — even though the right answer is right there. |
| B01 | BLUF | A model's attention isn't uniform across a long input — it's strongest at the start and end, weakest in the middle. |
| B02 | Illustrate | A 20-item to-do list read once: people nail items 1 and 20, forget items 10–14. Models have the same shape. |
| B03 | Mechanism | A bigger context window fits more text — but the attention-weight distribution stays u-shaped regardless of size. |
| B04 | Consequence | The critical clause buried on page 12 of a contract gets underweighted even if it fits in context. |
| BVDT | Verdict | Where you put information in a long prompt changes whether the model uses it — position matters, not just presence. |
| BHTF | Your Turn | If a long prompt gives a disappointing answer, don't lengthen it — move the key information to the start or end. |
| BOUT | Outro | Models under-weight the center of a long input, so position what matters at the edges. |

## Key Takeaway

> "Where you put information in a long prompt changes whether the model actually uses it."
