# Friction Log: Encoder-Decoder — The Shape of Seq2Seq

**Week:** Week 23, November 29 – December 5, 2026

## 1. Date and focus
A video on the encoder-decoder architecture:
- why translation and summarization share one shape
- the encoder
- the bottleneck
- the decoder
- how attention removes the bottleneck

## 2. What was tried, and what was expected
- The narration and the brief were expected to use the same examples.
- Every claim was expected to be measurable on screen.

## 3. Where things got stuck, and what was done next
- **Different input lengths:** the narration says "five tokens or five hundred", but the brief draws five and fifty. 
- **Attention:**
  - Each output step's focus is found from its attention weights, and it lands on four different input positions.
- **Ending:** the video ends on the title card instead of fading to dark.
- **Length:** all five sections ran long, and they were kept as written.

## 4. What Claude contributed, and what was kept or changed
- **Original work:** concept, brief and main narration.
- **Claude:**
  - assembled the video using the video generation tool created by Humanitarians AI
  - wrote the opening, summary, viewer prompt and outro
- **Kept as written:** all narration.

## 5. What is understood now, and what is still open
**Understood:**
- The concepts: encoder-decoder structure, hidden states, the fixed-size bottleneck, step-by-step decoding with a stop signal, and attention.

**Open:**
- None