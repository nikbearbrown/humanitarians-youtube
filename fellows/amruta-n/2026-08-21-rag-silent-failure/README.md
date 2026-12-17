# Why Your RAG Confidently Retrieves the Wrong Thing

**Series:** AI STEM Explainer  
**Channel:** @HumanitariansAI  
**Date:** 2026-08-21  

## Description

An AI/STEM explainer on the four silent-failure modes of RAG retrieval: similarity is not relevance, embeddings have no clock, chunks lose their context, and nothing checks for contradictions. The teach is a reusable four-axis diagnostic a viewer can run on their own RAG system.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | Retrieval scores look healthy — but the model answers with confident nonsense. |
| B01 | Framework | Standard RAG: chunk, embed, retrieve by similarity, generate — four steps, four places to fail silently. |
| B02 | Axis 1 | Similarity is not relevance: a password-reset query retrieves the most similar-sounding unhelpful doc. |
| B03 | Axis 2 | Embeddings have no clock: outdated docs score high because semantic similarity is timeless. |
| B04 | Axis 3 | Chunks lose context: splitting at 500 tokens tears sentences from the paragraph that explains them. |
| B05 | Axis 4 | No contradiction check: even perfect retrieval can return chunks that disagree with each other. |
| BEDGE | Falsifiability | More compute does not fix these — they are architectural, not performance, problems. |
| BHTF | Your Turn | Take one real query your RAG gets wrong; pull the top five chunks and run all four axes. |
| BOUT | Outro | Four axes: relevance, freshness, context, conflict. Fix retrieval before you build anything on top. |

## Key Takeaway

> "Retrieval quality sets the ceiling — fix it before you build anything on top."
