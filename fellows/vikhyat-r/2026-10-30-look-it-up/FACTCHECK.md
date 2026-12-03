# FACTCHECK.md — hai-look-it-up

Every claim that reaches the screen or the narration. Verified 2026-10-30 against the PDF of the
source, fetched that day and read as text (`pdftotext -layout`); quotes below are from it.

Verdicts: **SUPPORTED (primary)** · **ARITHMETIC** · **AUTHOR'S FRAMING / ILLUSTRATION**.

Primary source: [Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP
Tasks*, arXiv 2005.11401](https://arxiv.org/abs/2005.11401) (v4, 12 Apr 2021; first posted May
2020; NeurIPS 2020). Facebook AI Research, UCL, NYU.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | A model answers from memory, fixed when training ends; in 2020 researchers gave one a library to look things up in first | SUPPORTED (primary) | §1: parametric models "cannot easily expand or revise their memory"; RAG adds "a dense vector index of Wikipedia". Posted May 2020 |
| B01 | What a model learns is stored in its parameters, set in training; it can't easily add to that memory or show where an answer came from | SUPPORTED (primary) | Abstract: models "store factual knowledge in their parameters"; "providing provenance for their decisions and updating their world knowledge remain open research problems" |
| B02 | Retrieval-augmented generation (RAG) adds a second memory, a library of text | SUPPORTED (primary) | Abstract: "combine pre-trained parametric and non-parametric memory"; the non-parametric memory is the Wikipedia index |
| B02 | Wikipedia, cut into 21 million passages of 100 words each | SUPPORTED (primary) | §3: "the December 2018 dump. Each Wikipedia article is split into disjoint 100-word chunks, to make a total of 21M documents" |
| B03 | A retriever turns the question into numbers and finds the passages whose numbers are the closest match; it keeps a handful | SUPPORTED (primary) | §2/Fig. 1: query encoder q(x), document index d(z), Maximum Inner Product Search for the top-K; k ∈ {5, 10} in training (15 or 50 at test time for QA, Appendix) |
| B04 | A writer, a language model, reads the question with those passages and writes its answer | SUPPORTED (primary) | §1: "the seq2seq model (BART) then conditions on these latent documents together with the input to generate the output" |
| B05 | On real search-engine questions, RAG got 44.5% exactly right | SUPPORTED (primary) | Table 1, Natural Questions, exact match: RAG-Sequence 44.5 (RAG-Token 44.1). NQ questions are real Google search queries |
| B05 | A memory-only model with about 18× the parameters got under 37 | SUPPORTED (primary) / ARITHMETIC | Table 1: closed-book T5-11B+SSM 36.6 (T5-11B 34.5). Appendix G: RAG has 626M trainable parameters; T5-11B has 11 billion. 11,000 / 626 = 17.6 |
| B06 | On a writing task, people rated RAG more factual in 43% of cases, the memory-only model in 7% | SUPPORTED (primary) | §4.3, Jeopardy question generation, BART vs RAG-Token: "BART was more factual than RAG in only 7.1% of cases, while RAG was more factual in 42.7%". BART is the 400M memory-only baseline |
| B07 | The team built a second library from Wikipedia 2016 and asked about 82 world leaders who had changed since | SUPPORTED (primary) | §4.5 Index hot-swapping: an index from "the DrQA Wikipedia dump from December 2016"; "82 world leaders who had changed between these dates"; template "Who is {position}?" |
| B07 | With the matching library, about 70% right | SUPPORTED (primary) | "70% correctly using the 2016 index for 2016 world leaders and 68% using the 2018 index for 2018 world leaders" |
| B08 | With the wrong year's library, 12% and 4% | SUPPORTED (primary) | "12% with the 2018 index and 2016 leaders, 4% with the 2016 index and 2018 leaders" |
| B08 | It answers from what it finds, even when that is out of date | AUTHOR'S FRAMING | Reading of the B07–B08 result; the authors: "we can update RAG's world knowledge by simply replacing its non-parametric memory" |
| B09 | Retrieval is only as good as the search and the library; a wrong or biased source can give a wrong answer | SUPPORTED (primary) / FRAMING | Broader Impact: "Wikipedia, or any potential external knowledge source, will probably never be entirely factual and completely devoid of bias". Ablations (Table 6): weaker retrieval (BM25, frozen) lowers QA scores |
| B10 | The answer is only as current and reliable as its sources; check what it found | AUTHOR'S FRAMING | Summary of B07–B09 |
| — | The question, passages and answer cards on screen | ILLUSTRATION | Shapes, not the paper's data, except where a number is cited |

## Cut, and why

- **"Many AI tools now search before they answer."** Probably true, but no single source covers
  it, so the takeaway talks about answers from sources instead.
- **RAG answered 11.8% of NQ questions correctly when no retrieved passage held the answer.**
  True and interesting, but it complicates the "answers from what it finds" point in 100 seconds.
- **RAG-Sequence vs RAG-Token.** The two variants differ in how they mix passages; the reel
  quotes the better NQ number (RAG-Sequence, 44.5) and doesn't explain the split.
- **"Both factual: 17%."** The text and Table 4 lay out the remaining cases differently in the
  extracted PDF, so the reel only says the rest were ties or no majority.
