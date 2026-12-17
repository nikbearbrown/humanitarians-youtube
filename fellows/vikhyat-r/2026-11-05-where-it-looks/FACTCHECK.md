# FACTCHECK.md — hai-where-it-looks

Every claim that reaches the screen or the narration. Verified 2026-11-05 against the PDF of the
source, fetched that day and read as text (`pdftotext -layout`); quotes below are from it.

Verdicts: **SUPPORTED (primary)** · **ARITHMETIC** · **AUTHOR'S FRAMING / ILLUSTRATION**.

Primary source: [Vaswani et al., *Attention Is All You Need*, arXiv 1706.03762](https://arxiv.org/abs/1706.03762)
(v7, 2 Aug 2023; first posted June 2017; NIPS 2017). Google Brain, Google Research, University of
Toronto.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | In 2017 a team at Google described the Transformer, built almost entirely on attention | SUPPORTED (primary) | Abstract: "a new simple network architecture, the Transformer, based solely on attention mechanisms". Google Brain / Google Research (one author at Toronto). "Almost entirely": the model also has feed-forward layers (§3.3) |
| B01 | Older models read one word at a time, passing a summary along; each step waited for the last; distant words were many steps apart | SUPPORTED (primary) | §1: recurrent models "generate a sequence of hidden states h_t, as a function of the previous hidden state h_t−1"; "This inherently sequential nature precludes parallelization". Table 1: recurrent maximum path length O(n) |
| B02 | Attention lets every word look at every other directly, all at once; any two words are one step apart | SUPPORTED (primary) | §4: "a self-attention layer connects all positions with a constant number of sequentially executed operations"; Table 1: self-attention path length O(1), sequential operations O(1) |
| B03 | "The Law will never be perfect, but its application should be just" | SUPPORTED (primary) | Figure 4 sentence (it continues "- this is what we are missing, in my opinion.") |
| B04 | The model scores every other word for relevance, then turns the scores into weights that add up to one | SUPPORTED (primary) | §3.2: "the weight assigned to each value is computed by a compatibility function of the query with the corresponding key"; §3.2.1: dot products, scaled, then "a softmax function to obtain the weights" (softmax weights sum to 1) |
| B04 | The individual scores and weights on screen | ILLUSTRATION | Labelled "illustrative"; the paper shows attention as lines, not numbers |
| B05 | Attention from "its" is very sharp, landing on Law and application | SUPPORTED (primary) | Figure 4 caption: heads "apparently involved in anaphora resolution… Isolated attentions from just the word 'its'… Note that the attentions are very sharp for this word"; the figure's strong links run to "Law" and "application" |
| B05 | It builds a new version of "its" mostly from those two words | SUPPORTED (primary) | §3.2: "The output is computed as a weighted sum of the values" |
| B06 | Each word has a query, a key and a value | SUPPORTED (primary) / FRAMING | §3.2: "mapping a query and a set of key-value pairs to an output". "What it's looking for / what it offers / what it passes on" is our plain-language gloss |
| B07 | Eight attention heads side by side | SUPPORTED (primary) | §3.2.2: "we employ h = 8 parallel attention layers, or heads" |
| B07 | Different heads learn to track different things | SUPPORTED (primary) | §4: "individual attention heads clearly learn to perform different tasks"; Figures 3–5 |
| B08 | English→German: 28.4, more than 2 points above the best earlier results | SUPPORTED (primary) | §6.1: "outperforms the best previously reported models (including ensembles) by more than 2.0 BLEU, establishing a new state-of-the-art BLEU score of 28.4" (WMT 2014). On screen, the earlier-best line is drawn at 28.4 − 2.0 and labelled "more than 2 points lower", not given a value |
| B08 | Trained in 3.5 days on eight graphics chips | SUPPORTED (primary) | §6.1: "Training took 3.5 days on 8 P100 GPUs" (the big model) |
| B09 | Every word looks at every other, so doubling the length means four times the pairs | SUPPORTED (primary) / ARITHMETIC | Table 1: self-attention complexity per layer O(n²·d). (2n)² = 4n²; on screen 4 words → 16 pairs, 8 → 64 |
| B10 | The paper's title: "Attention Is All You Need" | SUPPORTED (primary) | Title |
| — | Word boxes, link lines, head patterns | ILLUSTRATION | Shapes; the "its" links follow Figure 4 |

## Cut, and why

- **"It's the T in GPT" / "every chatbot is built on it."** Probably true, but not in this
  paper; it would need its own source.
- **English→French 41.8.** The abstract (v7) says 41.8 and §6.1 says 41.0 — a known discrepancy
  between versions, so the reel quotes only the English→German result.
- **Positional encodings, residual connections, layer norm.** Real parts of the model, but
  beyond a 100-second explainer of attention itself.
- **"Attention weights explain the model's decisions."** Contested in later work; the reel shows
  what the paper shows, not what attention proves.
