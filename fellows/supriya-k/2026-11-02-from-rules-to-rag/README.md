# Week 14: From Rules to RAG: A Short History

**Date:** 2026-11-02

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-11-02-from-rules-to-rag.mp4 (16:9) | ce994ac9f1d24c9b7579ce0a590f960a5aa6f80091d5cf1df1b6fc60bfc3aa43 |
| 2026-11-02-from-rules-to-rag-vertical.mp4 (9:16) | e39a602641cd997512fb31945b9a83e7c32a221391ac300071b9174dd115f686 |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (four real demo scripts + saved
outputs: one ELIZA rule rebuilt, a bigram counter on NLTK's Penn Treebank
sample, GloVe word similarity, BERT attention), PLAN.md, PEDAGOGY.md
(signed), FACTCHECK.md, NARRATION-SCRIPT.md, FRICTIONAL.md.

How machines learned to choose the next word, in six eras: hand-written
rules (ELIZA, 1966), counting (IBM, 1990), word vectors (word2vec, 2013),
attention (the Transformer, 2017), scale (GPT-3, 2020) and lookup (RAG,
2020). Each era gets its real mechanism and the specific failure that led
to the next, with every date and quote checked against the original
papers. The four demos actually run -- verified deterministic and
reproducible.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))
