# FACTCHECK — BERT: Reading a Sentence in Both Directions

Status: claims checked by Claude Code against the sources below and the evidence run. Signed off by Likhith: I watched both the 16:9 and 9:16 cuts, went through each claim below against the linked sources, and I'm satisfied the video is accurate and looks good.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix / note |
|---|---|---|---|---|---|
| 1 | B02 | The search "2019 brazil traveler to usa need a visa"; Google used to ignore "to" and showed results about U.S. citizens traveling to Brazil | PASS | S2: Google's own example. The post says the word "to" and its relationship to the other words matter, and that earlier Search did not understand that connection and returned results about U.S. citizens traveling to Brazil | "For years" is our wording: Google's post says only "previously"; the screen shows no date for the old behaviour |
| 2 | B03 | Older models read left to right, knowing only what came before each word | PASS | S1 §1: standard language models are unidirectional; OpenAI GPT uses "a left-to-right architecture" where each token attends only to previous tokens | Simplified: ELMo combined two one-way models; S1 calls that a shallow concatenation, not joint both-way reading |
| 3 | B04 | In 2018, Jacob Devlin and colleagues at Google released BERT; Bidirectional Encoder Representations from Transformers; reads the whole sentence at once | PASS | S1: Devlin, Chang, Lee, Toutanova (Google AI Language), arXiv:1810.04805, submitted 11 Oct 2018. Title: "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding" | — |
| 4 | B05 | Training hides 15 % of the words and guesses them from both sides | PASS | S1 §3.1 Task 1: "mask 15% of all WordPiece tokens in each sequence at random" | Detail left off screen: of the chosen tokens, 80 % become [MASK], 10 % a random token, 10 % unchanged. The tokens are WordPiece pieces, not always whole words. The 2-of-11 masked tiles are an illustration |
| 5 | B05 | It also guessed whether one sentence follows another | PASS | S1 §3.1 Task 2: Next Sentence Prediction; sentence B is the real next sentence 50 % of the time | — |
| 6 | B05 | RoBERTa later dropped that (screen: "RoBERTa (2019): this second task wasn't needed") | PASS | S3: Liu et al., arXiv:1907.11692 (26 Jul 2019), §4.2: removing the NSP loss "matches or slightly improves downstream task performance" | — |
| 7 | B06 | In our numpy toy, both sides got 76 % of blanks right; left only, 61 % | PASS (our run) | `evidence/mlm_toy.py` → 75.9 % (649/855) vs 61.1 % (522/855) | See "Our run" below. Toy result, not a BERT result |
| 8 | B07 | BERT read about 3.3 billion words (English Wikipedia 2.5 B + books 0.8 B) | PASS | S1 §3.1: BooksCorpus (800M words) and English Wikipedia (2,500M words) | — |
| 9 | B07 | 340 million parameters (BERT-Large; Base 110 million) | PASS | S1 §3: BERT-BASE 110M, BERT-LARGE 340M total parameters | Spoken "340 million" is the larger version; the screen says so |
| 10 | B07 | Fine-tuned with one small extra layer, it set records on 11 tasks, including question answering | PASS | S1 abstract: "new state-of-the-art results on eleven natural language processing tasks", including SQuAD v1.1 and v2.0 question answering; fine-tuning adds "just one additional output layer" | The 11 tiles are labelled GLUE ×8 (MNLI, QQP, QNLI, SST-2, CoLA, STS-B, MRPC, RTE), SQuAD 1.1, SQuAD 2.0, SWAG, as in S1 §4 |
| 11 | B08 | In October 2019, Google said BERT helped with 1 in 10 U.S. English searches | PASS | S2 (25 Oct 2019, Pandu Nayak): BERT "will help Search better understand one in 10 searches in the U.S. in English" | Google's wording is about understanding queries |
| 12 | B08 | The visa search finally worked (screen: U.S. visa information for travelers from Brazil) | PASS | S2 shows the before/after: with BERT the top result is about a Brazilian traveler getting a U.S. visa | The screen's result card paraphrases the result. It does not copy Google's screenshot |
| 13 | B09 | BERT understands but doesn't write; GPT reads left to right and writes; chatbots grew from it; BERT-style models still power search | PASS (framing) | S1 (encoder, bidirectional, built for understanding tasks); S4 (GPT: a forward, left-to-right Transformer language model, June 2018). Chatbots like ChatGPT come from the GPT line; BERT-style encoders are still used for search ranking and classification | "Grew from it" is a lineage simplification, not a single-paper claim |
| 14 | B10 | Viewer prompt: "Write sentences where only the words after a blank reveal the missing word." | EXEMPT | Handoff prompt | — |

## Our run (every number shown on screen that isn't a citation)

`evidence/mlm_toy.py` (numpy 2.5.3, seed 2018, about 21 s): a toy masked-word guesser.

- Corpus: **built-in synthetic** sentences from a small toy grammar in the script (articles, places and activities, in/on containers, singular/plural agreement, travel sentences). Nothing was downloaded. 3,000 sentences, 87 words: 2,400 to train on, 600 held out to test.
- Two guessers with the same capacity: softmax regression over the vocabulary on one-hot (slot, word) features, 4 context slots each. **Left only** sees the 4 words before the blank. **Both sides** sees 2 words before and 2 after. Both use the same training: full-batch gradient descent, 800 epochs, a fresh random 15 % mask every epoch.
- Test: a fixed seeded 15 % mask over the 600 held-out sentences gives 855 blanks.
- Result: **left only 61.1 % (522/855) · both sides 75.9 % (649/855)** (`mlm_toy.out.txt`).
- Worked example on screen: "the student left the keys __ the shelf". Left only guesses "in", both sides guesses "on" (correct).

Disclosure: the first run (300 epochs, learning rate 0.5) was **undertrained**. Neither guesser had converged (training accuracy 53 % / 60 %), and both got the on-screen examples wrong. Its outputs are kept as `evidence/run1_undertrained.*`. Before the second run, the step size and epoch count were chosen by **training-set** accuracy only (a scratch probe of lr 0.5/5/20 and 300/800 epochs). The test set was not used to choose them. The second run (lr 5, 800 epochs) is the one shown on screen. The toy grammar was written before either run and was not changed afterwards.

Honesty note: the gap depends on the toy grammar, because some of its blanks can only be solved from the right side (a/an before a food, in/on before a container, a place named before its activity). The toy shows the mechanism. It does not measure BERT.

## Sources

- S1 — Devlin, Chang, Lee, Toutanova, "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding", arXiv:1810.04805 (v1 11 Oct 2018; v2 24 May 2019); NAACL 2019. https://arxiv.org/abs/1810.04805 · https://arxiv.org/html/1810.04805v2
- S2 — Pandu Nayak, "Understanding searches better than ever before", Google Search blog, 25 Oct 2019. https://blog.google/products/search/search-language-understanding-bert/
- S3 — Liu et al., "RoBERTa: A Robustly Optimized BERT Pretraining Approach", arXiv:1907.11692 (26 Jul 2019). https://arxiv.org/abs/1907.11692
- S4 — Radford et al., "Improving Language Understanding by Generative Pre-Training" (OpenAI, 11 Jun 2018). https://openai.com/index/language-unsupervised/ · https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf
