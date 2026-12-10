# The Week I Tried to Break My Own Tool

**Series:** Runway Risk Scorer — Week 4  
**Channel:** @HumanitariansAI  
**Date:** 2026-09-04  

## Description

Week 4 progress on the AI-Vendor Runway-Risk Scorer: adding two time-aware metrics, then proving the tool is trustworthy by pre-registering predictions and deliberately feeding it bad data. The break tests caught a real crash bug. The teach is rigor as a discipline: you earn "it works" with evidence, not confidence.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | Running the scorer is not the same as trusting it — week four is about rigor. |
| B01 | Problem | Testing your own tool is biased; your brain quietly validates what it wants to see. |
| B02 | Ask | Add two time-aware metrics and pre-register predictions before running anything. |
| B03 | Code | The pre-registration note: write down expected outputs and commit before running. |
| B04 | Output | Seven break tests with bad inputs — a garbage money string, a year-3000 date, etc. |
| B05 | Change | Old code crashed on one bad date string; new version isolates malformed records instead. |
| BVDT | Verdict | Rigor is a set of moves: predict before you run, break it on purpose, fix what breaks. |
| BHTF | Your Turn | Take any tool you trust. Write down what you expect before you run it next time. |
| BOUT | Outro | Next week: the honest write-up and shipping it. |

## Key Takeaway

> "You earn 'it works' with evidence, not confidence."
