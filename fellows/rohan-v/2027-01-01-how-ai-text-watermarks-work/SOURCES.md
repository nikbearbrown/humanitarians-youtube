# SOURCES — How AI Text Watermarks Work

Pages fetched and read 2026-12-31 and 2027-01-01. No person is named here, in the narration or on screen (fellows-repo rule).

## The method this film rebuilds

- "A Watermark for Large Language Models", arXiv 2301.10226 (2023). Splitting the vocabulary into green and red with a secret seed,
  leaning toward green, the counting test and its false-alarm rate, and why text with one right answer is hard to mark.
  <https://arxiv.org/abs/2301.10226>

## What companies say about their own

- "Scalable watermarking for identifying large language model outputs", Nature (2024). Google's SynthID-Text: used in Gemini, a
  different sampling method; no loss of quality over about 20 million live answers; weakened by edits such as having an AI
  rewrite the text; says nothing about text from systems that don't use it. <https://www.nature.com/articles/s41586-024-08025-4>
- Google DeepMind, "SynthID": text from the Gemini app is watermarked. <https://deepmind.google/models/synthid/>
- OpenAI, "Understanding the source of what we see and hear online": its own text watermark is easy to get round by rewording with
  another model, and could stigmatise people who use AI to help them write in a second language.
  <https://openai.com/index/understanding-the-source-of-what-we-see-and-hear-online/>

## Rewriting

- "Paraphrasing evades detectors of AI-generated text, but retrieval is an effective defense", arXiv 2303.13408 (2023).
  <https://arxiv.org/abs/2303.13408>

## The model and the texts used in the test

- Qwen2.5-1.5B-Instruct (Apache 2.0), 4-bit file, run on this computer with llama.cpp build b13673. The model file is not in
  this folder; everything it wrote is, in `evidence/answers.jsonl`.
- Human writing: "Alice's Adventures in Wonderland" (1865, public domain), from Project Gutenberg, ebook 11.
  <https://www.gutenberg.org/ebooks/11>
