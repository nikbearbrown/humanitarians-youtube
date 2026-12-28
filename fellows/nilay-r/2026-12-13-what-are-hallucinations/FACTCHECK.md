# FACTCHECK — hai-what-are-hallucinations

Every factual claim in the narration and on the cards, the evidence behind it, and its status.
Maynez page numbers are the ACL proceedings pages (1906–1919), read in full text on 2026-12-13.

Status key:
- **verified**: checked against a primary source.
- **my own finding**: comes from my own work or records.
- **illustrative**: a made-up example, not a factual claim.
- **general**: a plain description, no number or result claimed.

| Beat | Claim | Evidence | Status |
|---|---|---|---|
| B01 | A 2020 Google Research study of AI-written news summaries defines a hallucination as any part of the output the input document doesn't support. | Maynez et al., "On Faithfulness and Factuality in Abstractive Summarization", ACL 2020, [aclanthology 2020.acl-main.173](https://aclanthology.org/2020.acl-main.173/), §2.1, p. 1908: a summary is hallucinated "if it has a span(s) … that is not supported by the input document". Data: XSum (BBC), §3, p. 1909. All four authors list Google Research (p. 1906). The narration doesn't say the authors' names (no reliable source for how "Maynez" is pronounced); the card credits Maynez et al. | verified |
| B02 | Intrinsic hallucinations twist information in the source; extrinsic ones add information that can't be inferred from it. | Same paper, p. 1907: "manipulating the information present in the input document (intrinsic hallucinations) or … adding information not directly inferable from the input document (extrinsic hallucinations)"; §2.1, p. 1908. | verified |
| B02 | "Source: the talk is on Monday; the workshop is on Tuesday. Output: the talk is on Tuesday (intrinsic) / on Monday, and it's free (extrinsic)." | Made up for the diagram. Built to fit the paper's test (§2.1, p. 1908): intrinsic uses "terms or concepts from the document but misrepresent[s]" them ("Tuesday" is in the source); extrinsic terms "are not introduced in the document" ("free"). | illustrative (fits the definition) |
| B03 | Library passage and answer. | Made up; card says "Illustrative example". "1989" is in the passage (the fire) but attached to the opening, so intrinsic by §2.1; "largest in the city" isn't in the passage, so extrinsic. | illustrative (fits the definition) |
| B04 | 63 to 72% of model summaries had an extrinsic hallucination, 17 to 20% an intrinsic one; human-written summaries 73% extrinsic. Chart values. | Same paper, Table 2, p. 1911: I / E = PTGen 19.9 / 63.3, TConvS2S 17.7 / 71.5, TranS2S 19.1 / 68.1, BertS2S 16.9 / 64.1, Gold 7.4 / 73.1. % of summaries where all three annotators marked at least one word. 500 sampled XSum test articles (§4, p. 1910). Gold summaries "were written by journalists" (§3, p. 1910). 16.9 is rounded to "17". | verified |
| B05 | A model added that a London mayoral election was in 2016; the article never said so, but it was correct. | Same paper, §2.2 and Fig. 1, p. 1908: "the input document does not mention that the discussed 'London mayoral election' is from '2016'; but … GPT-TUNED correctly predicts this information". | verified |
| B05 | Journalists add context like this. | p. 1912: journalists "tend to add color and have a high number of extrinsic (but valid) hallucinations". The first draft said "on purpose", which the paper doesn't say; changed to "often add context like this". | verified |
| B05 | Over 90% of extrinsic hallucinations in the study were wrong. | p. 1907: "our study found that over 90% of extrinsic hallucinations were erroneous". | verified |
| B06 | Asked "what is the eurozone crisis in simple terms", a model said these countries "use the euro as their common currency"; none of the passages say so. | RAGTruth response 16556 (QA task, mistral-7B-instruct): span labeled Subtle Baseless Info with `implicit_true`. The three passages discuss debt and overspending, not the currency. Checked in `data/raw/response.jsonl` and `source_info.jsonl` on 2026-12-13; noted in [research/ragtruth-notes.md](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md), Open question 3. | my own finding |
| B06 | About three in four subtle unsupported labels are marked true by the annotators (1,861 of 2,527). | Same notes, label table. RAGTruth: Niu et al., ACL 2024, [arXiv 2401.00396](https://arxiv.org/abs/2401.00396). | my own finding |
| B07 | The paper says the field has no consensus on whether true additions are acceptable. | p. 1908: "there is no consensus in the research community if the summary should be faithful … or if there is tolerance for factual hallucinations". | verified |
| B07 | Strict vs lenient rule. | Describes the two grounding rules in my research plan. No result claimed. | general |
| B08 | Ask two questions: does the source say it, is it true. | Follows from B05–B07. | general |

Scope note: Maynez's numbers come from one-sentence BBC summaries and 2020-era models. The narration ties them to "the study" and doesn't generalize them to current LLMs.
