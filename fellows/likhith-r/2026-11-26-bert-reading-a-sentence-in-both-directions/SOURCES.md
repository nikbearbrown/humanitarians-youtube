# SOURCES — BERT: Reading a Sentence in Both Directions

## Primary sources
- S1 — Devlin, Chang, Lee, Toutanova, "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding", arXiv:1810.04805 (11 Oct 2018). https://arxiv.org/abs/1810.04805 — authors, date, 15 % masking, next-sentence prediction, BooksCorpus 800 M + English Wikipedia 2,500 M words, BERT-Base 110 M / BERT-Large 340 M parameters, 11 tasks.
- S2 — Pandu Nayak, "Understanding searches better than ever before", Google Search blog, 25 Oct 2019. https://blog.google/products/search/search-language-understanding-bert/ — the visa query and "one in 10 searches in the U.S. in English".
- S3 — Liu et al., "RoBERTa: A Robustly Optimized BERT Pretraining Approach", arXiv:1907.11692 (26 Jul 2019). https://arxiv.org/abs/1907.11692 — removing NSP matches or slightly improves results.
- S4 — Radford et al., OpenAI GPT (11 Jun 2018). https://openai.com/index/language-unsupervised/ — a forward (left-to-right) Transformer language model.

## Corrections applied (DOUBLE-CHECK LAW)
- "Older models read left to right" simplifies: ELMo joined two one-way models. S1 calls that shallow and contrasts it with BERT's joint both-way reading.
- "Hide 15 % of the words": BERT actually masks 15 % of WordPiece tokens (80 % [MASK] / 10 % random / 10 % kept). The screen says "words" for a general audience. FACTCHECK row 4 records the detail.
- "340 million parameters" is BERT-Large, and the screen says so. BERT-Base is 110 M.

## Executable evidence
`evidence/mlm_toy.py`: numpy toy masked-word guesser on a built-in synthetic corpus, left only 61.1 % vs both sides 75.9 % on 855 held-out blanks. Details and the rejected undertrained first run are in FACTCHECK.md, under "Our run".
