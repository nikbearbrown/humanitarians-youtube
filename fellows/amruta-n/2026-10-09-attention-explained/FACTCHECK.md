# FACTCHECK — attention-explained

Status: **GATE F OPEN — pending author sign-off (2026-11-03).**

Checked by Claude against `beat_sheet.json` (verbatim props + narration). The reel makes
**no numeric claims**. Its claims are conceptual: what the attention mechanism computes and
why it displaced earlier sequence models. Checked against well-established ML literature from
Claude's own knowledge (no sources were fetched; nothing was installed or executed).

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Standard, well-established ML fact or plainly true statement. |
| ⚠️ AUTHOR-ATTESTED | Illustrative example offered by the author; not a measured fact. |
| 📝 NOTE | Holds as a simplification, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta" | ✅ VERIFIED | `metadata.hello` matches B00 `greeting` verbatim |
| 2 | B00 / B04 | "Attention is all you need" is the famous line | ✅ VERIFIED | Title of Vaswani et al., *Attention Is All You Need* (NeurIPS 2017), the paper that introduced the transformer |
| 3 | B01 | To predict the next word, the model weights every earlier word by relevance | ✅ VERIFIED | Causal (decoder) self-attention: each position attends to all earlier positions with softmax-normalised weights |
| 4 | B01 | "'The' barely matters; the subject matters a lot" | ⚠️ AUTHOR-ATTESTED | Illustration. Real weights vary by head and layer; some heads put a lot of weight on function words or punctuation |
| 5 | B02 | In "The dog that chased the cat was tired", attention weights "dog" over the closer "cat" | ⚠️ AUTHOR-ATTESTED · 📝 | The linguistics is right ("dog" is the subject of "was tired"). Attention heads that track such subject–verb links are documented (Clark et al., *What Does BERT Look At?*, 2019), but no single weight is guaranteed; the picture is illustrative |
| 6 | B03 | Query, key, match, blend | ✅ VERIFIED · 📝 | Scaled dot-product attention: softmax(QKᵀ/√d)·V. 📝 Strictly, each word also has a *value* vector and the blend mixes values, not the words themselves; omitting it is a fair simplification for this audience |
| 7 | B03 | "who is my subject?" / "I might be a subject" | ⚠️ AUTHOR-ATTESTED | Anthropomorphic gloss on learned query/key vectors. Learned queries are not human-readable questions |
| 8 | B04 | Older models read word by word and, by a long sentence's end, had forgotten the start | ✅ VERIFIED · 📝 | RNNs/LSTMs process sequentially and struggle with long-range dependencies (vanishing gradients). 📝 Attention was first added *to* RNNs (Bahdanau et al., 2014); the transformer's step was dropping recurrence entirely |
| 9 | B04 / BVDT | Attention connects any two words directly, no matter how far apart | ✅ VERIFIED | Path length between any two positions is 1 in self-attention (Vaswani et al., Table 1) |
| 10 | B04 | This is why transformers beat everything before; "attention is all you need turned out to be true" | 📝 NOTE | Transformers do dominate language modelling. "All you need" is rhetorical: transformers also need feed-forward layers, positional information and normalisation, and parallel training was as decisive as attention itself |
| 11 | BVDT | "Every word scores how much every other word matters" | 📝 NOTE | True for encoders (bidirectional). In a next-word predictor each word scores only *earlier* words (B01 says this correctly) |
| 12 | BHTF | Trace the weights on a simple sentence yourself | ✅ VERIFIED | Advice; attention visualisers (e.g. BertViz) let viewers do exactly this |
| 13 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` and ignores `handle`/`subline`. Swapped to `HaiTitleOutro`, as sibling STEM reels use |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Requested by the author 2026-11-03.
- BVDT `artifactLines` lengthened to full sentences (126–141 chars) so the card clears the 55%
  fill check. Each line keeps its claim and adds only facts already in the narration:
  line 1 ↔ rows 3–4, line 2 ↔ row 6, line 3 ↔ rows 5 and 9, line 4 ↔ row 6 (BVDT narration).
  No narration changed; no claims added.
- B03 `code` prop: the match/blend comment lines turned into pseudo-code
  (`weights = match(queries, keys)`, `output = blend(words, weights)`) so the pane passes the
  contrast check. Same claims as row 6. No narration changed.
