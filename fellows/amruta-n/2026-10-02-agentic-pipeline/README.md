# Teaching a Model to Read the News — Sprint 3

**Series:** Agentic Runway-Risk Intelligence Pipeline — Sprint 3  
**Channel:** @HumanitariansAI  
**Date:** 2026-10-02  

## Description

Sprint 3 of the Agentic Runway-Risk Intelligence Pipeline: using an LLM (via LangChain) to turn raw news headlines into precise, typed signals — while the human still validates. The teach: let the model read and structure, but never let it decide.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | Agent gathers headlines — but a raw headline tagged "news mention" is useless to the scorer. |
| B01 | Problem | Every headline comes in the same generic type; the scorer needs signal type, confidence, and structure. |
| B02 | Ask | Use an LLM to extract structure — read, classify, rate confidence — but never to make the final call. |
| B03 | Code | Forced schema: not a paragraph of text, but typed fields — signal type, confidence 0–1, reasoning. |
| B04 | Output | Two real headlines extracted: one high-confidence layoff signal, one low-confidence ambiguous one. |
| B05 | Change | Both extracted signals still UNVALIDATED — the model reads, the human decides what scores. |
| BVDT | Verdict | The right way to use an LLM in a serious pipeline: let it read, never let it decide. |
| BHTF | Your Turn | Is your LLM reading (pulling structure from text) or deciding (making the final call)? Know which. |
| BOUT | Outro | Next week: swap the cloud model for a free local one — and honestly measure what it costs. |

## Key Takeaway

> "Let the model read and structure, but never let it decide."
