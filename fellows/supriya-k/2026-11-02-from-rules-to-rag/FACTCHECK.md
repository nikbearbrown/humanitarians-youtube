# Sources & Fact-Check — from-rules-to-rag

**Checked:** 2026-12-05. Every date, number and mechanism claim traces to a primary source below (the
paper itself, read on arXiv, the ACL Anthology or a hosted copy of the original) or to the saved output of
a script in `py/` that was actually run. Nothing is approximated: where a source couldn't be read, it's
said so.

## Sources

| # | Source | Read via | Used for |
|---|---|---|---|
| S1 | Weizenbaum, J. "ELIZA — A Computer Program For the Study of Natural Language Communication Between Man and Machine." *Communications of the ACM* 9(1):36–45, January 1966. DOI 10.1145/365153.365168 | Hosted full text, [UMBC](https://courses.cs.umbc.edu/331/papers/eliza.html) | Era 1: the rule, the example |
| S2 | Brown, Cocke, Della Pietra, Della Pietra, Jelinek, Lafferty, Mercer, Roossin. "A Statistical Approach to Machine Translation." *Computational Linguistics* 16(2):79–85, June 1990 (IBM T. J. Watson) | [ACL Anthology J90-2002](https://aclanthology.org/J90-2002/), scanned PDF rendered to images and read page by page (pp. 79–80) | Era 2: counting, n-grams |
| S3 | Bengio, Ducharme, Vincent, Jauvin. "A Neural Probabilistic Language Model." *JMLR* 3:1137–1155, 2003 | [JMLR](https://www.jmlr.org/papers/v3/bengio03a.html) | Era 2→3 bridge (background; not spoken) |
| S4 | Mikolov, Chen, Corrado, Dean. "Efficient Estimation of Word Representations in Vector Space." arXiv [1301.3781](https://arxiv.org/abs/1301.3781), v1 16 Jan 2013 | arXiv abstract + [ar5iv](https://ar5iv.labs.arxiv.org/html/1301.3781) full text | Era 3: word2vec |
| S5 | Pennington, Socher, Manning. "GloVe: Global Vectors for Word Representation." EMNLP 2014, pp. 1532–1543 | [ACL Anthology D14-1162](https://aclanthology.org/D14-1162/); vectors' metadata from gensim-data (`information.json`) | Era 3 demo: the vectors used |
| S6 | Bahdanau, Cho, Bengio. "Neural Machine Translation by Jointly Learning to Align and Translate." arXiv [1409.0473](https://arxiv.org/abs/1409.0473), v1 1 Sep 2014 | arXiv | Era 4: attention predates 2017 (Flag D) |
| S7 | Vaswani et al. "Attention Is All You Need." arXiv [1706.03762](https://arxiv.org/abs/1706.03762), v1 12 Jun 2017 (NeurIPS 2017) | arXiv | Era 4: the Transformer |
| S8 | Devlin, Chang, Lee, Toutanova. "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding." arXiv [1810.04805](https://arxiv.org/abs/1810.04805), v1 11 Oct 2018 | arXiv | Era 4 demo: the model used |
| S9 | Kaplan, McCandlish, Henighan, et al. "Scaling Laws for Neural Language Models." arXiv [2001.08361](https://arxiv.org/abs/2001.08361), v1 23 Jan 2020 | arXiv | Era 5: the smooth curve |
| S10 | Brown, Mann, Ryder, Subbiah, et al. "Language Models are Few-Shot Learners." arXiv [2005.14165](https://arxiv.org/abs/2005.14165), v1 28 May 2020 | arXiv | Era 5: GPT-3 |
| S11 | Lewis et al. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." arXiv [2005.11401](https://arxiv.org/abs/2005.11401), v1 22 May 2020 | ar5iv (verified for `why-rag-came-into-picture`) | Era 6 |
| S12 | `why-rag-came-into-picture` (this series), `py/memory_only.out` and `py/with_page.out` | brutalist.art branch `why-rag-came-into-picture` | B11 callback |

### What the sources say (verbatim)

- **S1.** Decomposition rule "(0 YOU 0 ME)" with reassembly rule "(WHAT MAKES YOU THINK I 3 YOU)", applied to
  the input "It seems that you hate me." "0" matches any number of words; "3" means the third piece.
- **S2 (p. 79, abstract).** "In this paper, we present a statistical approach to machine translation."
  **(p. 80).** "we can recast the language modeling problem as one of computing the probability of a
  single word given all of the words that precede it in a sentence." · "in a bigram model, two histories
  are equivalent if they end in the same word" · "While n-gram models are linguistically simpleminded,
  they have proven quite valuable" · "We used a trigram language model".
- **S3.** "a word sequence on which the model will be tested is likely to be different from all the word
  sequences seen during training" (the curse of dimensionality).
- **S4.** "continuous vector representations of words from very large data sets"; Skip-gram tries to
  "predict words within a certain range before and after the current word"; trained on a "Google News
  corpus" of about 6B tokens; vector("King") − vector("Man") + vector("Woman") "is closest to the vector
  representation of the word Queen".
- **S6.** "allowing a model to automatically (soft-)search for parts of a source sentence that are
  relevant to predicting a target word".
- **S7.** "based solely on attention mechanisms, dispensing with recurrence and convolutions entirely" ·
  "more parallelizable and requiring significantly less time to train".
- **S8.** "BERT, which stands for Bidirectional Encoder Representations from Transformers."
- **S9.** "The loss scales as a power-law with model size, dataset size, and the amount of compute used for
  training".
- **S10.** "we train GPT-3, an autoregressive language model with 175 billion parameters" · "tasks and
  few-shot demonstrations specified purely via text interaction with the model" · "without any gradient
  updates or fine-tuning".

## Run provenance

| | |
|---|---|
| Python | 3.13.1 (system). `eliza_rule.py`, `bigram.py`: standard library + NLTK 3.9.1. `vectors.py`: numpy 2.3.5. `attention.py`: torch 2.6.0, transformers 4.48.3 |
| Data | `bigram.py`: NLTK's Penn Treebank sample (README: "a ~5% fragment of Penn Treebank, (C) LDC 1995", *Wall Street Journal*, 99 files, "non-commercial use only"); 94,084 tokens after dropping the treebank's empty markers, of which 82,026 are words and the rest punctuation. `vectors.py`: `glove-twitter-50` from gensim-data (2B tweets, 27B tokens, 50 numbers per word, PDDL license), read directly from the `.gz`. `attention.py`: `bert-base-uncased` from the local Hugging Face cache, snapshot `86b5e09…`, offline |
| Repeatability | All four scripts run twice on 2026-12-05; outputs byte-identical. To verify, run each `py/*.py` yourself and compare to `py/*.out` |
| Code width | On-screen code (`eliza_rule.py`; `bigram.py` down to `predict()`) is ≤ 35 characters per line, so the cards show it verbatim. The `__main__` blocks of `bigram.py`, `vectors.py` and `attention.py` are not shown and run wider |
| Known quirk | `transformers` hangs on this machine unless TensorFlow is disabled; `attention.py` sets `USE_TF=0` |

## Claim-by-claim

| Beat | Claim (spoken or on screen) | Traces to | Status |
|---|---|---|---|
| B01 | Six eras; each fixed the last one's failure | Structure of this reel; each link below | CONFIRMED as framing (Flag F) |
| B02 | ELIZA, Joseph Weizenbaum, 1966 | S1 (Comm. ACM, Jan 1966) | CONFIRMED (Flag K) |
| B03 | Pattern "anything, you, anything, me"; find, cut, paste the middle into a fixed reply | S1 rule (0 YOU 0 ME) → (… I 3 YOU); `eliza_rule.py` | CONFIRMED |
| B04 | "It seems that you hate me" → "what makes you think I hate you" | S1 example; `eliza_rule.out` | CONFIRMED |
| B04 | "You are not like me" → "I are not like you"; "I feel hated by you" matches nothing | `eliza_rule.out` (our rebuild of one rule, labeled as such; the real ELIZA used a whole script of rules) | CONFIRMED for the rebuilt rule (Flag A) |
| B06 | IBM's translation team built on this (counting) in 1990 | S2: word probability given preceding words; bigram/trigram models | CONFIRMED (Flag B) |
| B06 | "A real sample of the Wall Street Journal" | NLTK Treebank README | CONFIRMED (Flag H) |
| B07 | After "new" → "york", 107 of 328 | `bigram.out` | CONFIRMED |
| B07 | "About half the word pairs in fresh text never appeared once" | `bigram.out`: 50.2% of pairs in the last 10% of the sample were never seen in the first 90% | CONFIRMED (Flag G) |
| B07 | "stock fell" seen, "shares fell" never | `bigram.out`: 1 vs 0 | CONFIRMED |
| B08 | 2013, word2vec | S4 v1 16 Jan 2013 | CONFIRMED |
| B08 | A list of numbers per word, tuned over billions of words to predict its neighbors | S4: Skip-gram "predict words within a certain range before and after"; ~6B tokens | CONFIRMED |
| B08 | stock–shares 0.66, stock–banana 0.36 | `vectors.out` (0.656, 0.358), **GloVe vectors**, not word2vec's own | CONFIRMED (Flag C) |
| B08 | One fixed list per word, in every sentence | S4/S5: one vector per word type | CONFIRMED |
| B09 | 2017, the Transformer | S7 v1 12 Jun 2017 | CONFIRMED |
| B09 | Older models read one word at a time into one running memory | S7: "dispensing with recurrence"; recurrent models carry one hidden state along the sentence | CONFIRMED as simplification (Flag D) |
| B09 | Sees every word at once; scores each other word's relevance; rebuilds as a weighted mix | S7 (scaled dot-product attention: weights from query·key, output = weighted sum of values; parallel) | CONFIRMED |
| B09 | In BERT, "it" here draws most from "animal" | `attention.out`: average of all 12 layers × 12 heads, "animal" 0.091 is the largest of any word ([SEP] 0.247 and [CLS] 0.097 are markers, not words) | CONFIRMED (Flag E) |
| B10 | 2020, GPT-3, 175 billion adjustable numbers | S10 | CONFIRMED |
| B10 | Error falls on a smooth, predictable curve as size, data and computing grow | S9 ("power-law"), Jan 2020, before GPT-3 | CONFIRMED |
| B10 | Learned new tasks from a few typed examples, with no retraining | S10 | CONFIRMED |
| B10 | Knowledge freezes when training ends | S11 motivation; shown in this series (llama3.2, Dec 2023 cutoff) | CONFIRMED |
| B11 | RAG looks up pages when the question arrives | S11 | CONFIRMED |
| B11 | One page moved the same model from López Obrador to Claudia Sheinbaum | S12 | CONFIRMED |

## Demo disclosures

- **Attention, the counter-example (`attention.out`, last block).** In the famous contrast sentence "…because
  it was too **wide**", the textbook story says "it" should switch to "street". In BERT (all-layer average),
  it doesn't: "it" leans most on "wide" (0.085), then "." (0.078), "because" (0.076); "street" gets 0.042.
  Layer by layer the pattern varies. So the reel shows what attention *computes*, a weighted mix with real
  learned weights, and does **not** claim BERT works out what "it" refers to.
- **Attention, the layer choice.** During planning I first looked at a single layer (layer 10 of 12, where
  "animal" gets 0.201). The reel uses the average of all layers instead, so the number isn't picked from the
  layer that looks best. Both are in `attention.out`.
- **Word vectors.** The analogy king − man + woman puts "queen" only third in these Twitter-trained GloVe
  vectors (planning probe, not saved in `py/`), so the reel shows similarity only, not the analogy.

## Flags for Supriya

**Resolved 2026-12-05 (GATE P PASS):** D and E: the suggested on-screen lines are added. H: no change
(educational, non-monetized reel). A, B, C, F, G, K: no change.

- **Flag A, B04, our rebuild.** One rule, rebuilt from the paper's notation, not Weizenbaum's full DOCTOR
  script. "I are" is what *this rule* produces; the real ELIZA ran a whole script of
  keywords and rules. Labeled on screen as "one ELIZA-style rule, rebuilt". I suggest no change.
- **Flag B, B06, "built on".** IBM's 1990 system used a trigram language model plus a translation model;
  our demo is the simplest member of the same family (one previous word). I suggest no change.
- **Flag C, B08, GloVe not word2vec.** Same idea (one learned vector per word), a 2014 follow-up from
  Stanford, trained on tweets. Narration says "in real vectors"; the screen names GloVe. I suggest no change.
- **Flag D, B09, attention predates 2017.** Bahdanau et al. 2014 introduced attention alongside recurrent
  models. The Transformer's step was using attention *only*, which made it parallel. The narration says
  "2017, the Transformer … That's attention", which could be heard as "attention was invented in 2017". I
  suggest one on-screen line, "attention: 2014 · attention-only: 2017", with no narration change.
- **Flag E, B09, overclaim risk.** "'it' here draws most from 'animal'" is true of the average, but
  viewers may read it as understanding. The counter-example is in the disclosures above. I suggest keeping
  the line, with the on-screen disclosure "average of 12 layers · not proof it understands".
- **Flag F, B01, ELIZA isn't a next-word predictor.** The question is framed as "what should the machine
  say next?", which covers both a rule's reply and a model's next word. I suggest no change.
- **Flag G, B07, "fresh text".** "Fresh" means the last 10% of the same sample, held out from counting;
  pairs include punctuation. I suggest no change.
- **Flag H, data license.** NLTK's Treebank sample is "for non-commercial use only", "under fair use for
  the purposes of illustrating NLTK tools". The reel shows counts and two-word phrases only, in an
  educational video. If the channel is monetized, this is worth a second look; swapping to a
  public-domain text (e.g. a Project Gutenberg book) is an hour's work and would change the numbers.
- **Flag K, "1966 program".** 1966 is the publication date (Comm. ACM, January 1966). I didn't verify
  when Weizenbaum started building it. I suggest no change.
