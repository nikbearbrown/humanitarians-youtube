# FACTCHECK — Can a Tool Really Tell If AI Wrote Something?

Narration is `SCRIPT.md` verbatim. Sources are only those listed in `SCRIPT.md`.

## Changes you approved

| Beat | Change | Effect |
|---|---|---|
| B03 | Added "I wanted to know what that score really means." | No factual claim |
| B04 | Added the "Spring is a beautiful ... season" example | Illustration from your own sentence |
| BVDT | "It only measures" is now "Many only measure" | No longer covers every detector |
| BVDT | "That's why" is now "That may be why" | Now stated as a possibility |
| BHTF | Added "Then check: does its answer explain why predictable words can fool a detector?" | Viewer task, no new source claim |
| B03 | Moved "I wanted to know what that score really means." before the last sentence | Order only |
| B08 | "the essays" is now "91 essays" | States the size of the set |
| B09 | "The writers stayed the same" is now "The essays started the same" | Matches what was rewritten |

## Claims

| Beat | Claim | Verdict | Basis |
|---|---|---|---|
| B01 | The voice is an AI voice reading the script | SUPPORTED | Kokoro `af_bella` |
| B02 | Your sentence scored 85% AI; an all-AI paragraph scored 85.6% | YOUR TEST | Not checkable by me. "85 percent AI" is how the voice says "85% AI possibility". |
| B02 | "Almost the same" | SUPPORTED | 85 and 85.6, from your test |
| B03 | A detector can't see who wrote something; it can only look at the words | SIMPLIFIED | Your framing, built from B04 and B10. The sources describe detectors that judge text; they do not rule out tools that use other information. |
| B04 | Many detectors look at perplexity, how surprising the word choices are | SUPPORTED | Paper: "Most GPT detectors use text perplexity to detect AI-generated text." Press release: perplexity is how surprising the word choice is. |
| B04 | They try to predict each next word; easy to predict looks more like AI | SIMPLIFIED | Paper: "If a generative language model can predict the next word easily, the text perplexity is low." Low perplexity is what gets text flagged. |
| B04 | After "Spring is a beautiful", the word "season" is easy to guess | ILLUSTRATION | From your own sentence, to show the idea. No model or detector was run to measure it, and no source covers it. |
| B05 | OpenAI, the company behind ChatGPT, built a detector | SUPPORTED | OpenAI's page. It presents ChatGPT as OpenAI's own but has no sentence saying so outright. |
| B05 | 26% of AI-written text flagged "likely AI"; human writing labelled AI 9% of the time; challenge set of English texts | SUPPORTED | OpenAI's page |
| B06 | OpenAI took it down; no longer available due to its low rate of accuracy | SUPPORTED | Note at the top of OpenAI's page |
| B07 | Very unreliable on short texts, under 1,000 characters | SUPPORTED | OpenAI's Limitations section, about its own classifier |
| B07 | Your sentence was 11 words | SUPPORTED | Counted |
| B08 | A Stanford study tested seven widely used detectors | SUPPORTED | Paper: "seven widely used GPT detectors"; all authors list Stanford |
| B08 | More than half of 91 TOEFL essays by non-native English speakers were flagged | SUPPORTED | Paper: "more than half of the TOEFL essays", a set of 91 from a Chinese forum. The average false-positive rate across the seven detectors was 61.3%. |
| B08 | Essays by US 8th graders were classified almost perfectly | SUPPORTED | Paper: "near-perfect accuracy for US eighth-grade essays" (88 essays). The press release says "more than 90%". |
| B09 | Richer word choices by ChatGPT: far fewer TOEFL essays flagged | SUPPORTED | Average false-positive rate fell from 61.3% to 11.6% |
| B09 | Simpler words: far more 8th-grade essays flagged | SIMPLIFIED | Paper: "a substantial increase"; "far more" stands in for it |
| B09 | "The essays started the same. Only the words changed." | SIMPLIFIED | The same essays were given to ChatGPT to make word choices richer or simpler. "Only the words" describes that instruction; the sources do not show nothing else shifted. |
| BVDT | "Not reliably" | SUPPORTED as your verdict | OpenAI: "it is impossible to reliably detect all AI-written text" |
| BVDT | A detector can't see who wrote the words | SIMPLIFIED | Same as B03 |
| BVDT | "Many only measure how predictable they are" | SIMPLIFIED | Paper: "Most GPT detectors use text perplexity". No source says those detectors measure nothing else, so "only" is a simplification. |
| BVDT | "That may be why my own sentence and an AI paragraph got almost the same score" | YOUR INFERENCE, hedged | No source covers the website you used. "May be" presents it as a possibility, not a finding. |
| BHTF | Check whether the answer explains why predictable words can fool a detector | YOUR ADVICE | Rests on the B04 idea. Claude's answer is not checked. |
| BHTF | Keep drafts and version history | YOUR ADVICE | Not a source claim. |
| BOUT | Built with Claude, for Humanitarians AI | SUPPORTED | Production credit |

## Source notes

- The published paper (Patterns, on PMC) was read through a fetch tool that returns quotes and summaries. The arXiv
  preprint body could not be read; only its abstract page loaded.
- The press release labels the paper a peer-reviewed opinion paper (commentary). "Study" is kept as in your script.
- The website you used is not named and none of its claims appear.

## Sources

- OpenAI, "New AI classifier for indicating AI-written text" — https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text
- Liang, Yuksekgonul, Mao, Wu and Zou, "GPT detectors are biased against non-native English writers" — https://arxiv.org/abs/2304.02819 and https://pmc.ncbi.nlm.nih.gov/articles/PMC10382961/
- Cell Press news release — https://www.eurekalert.org/news-releases/994660
