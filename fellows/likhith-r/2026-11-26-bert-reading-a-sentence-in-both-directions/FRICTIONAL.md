# Frictional Log — BERT: Reading a Sentence in Both Directions

> Append dated entries as you go; never rewrite an earlier one.

## 2026-11-26 — Build a 60-second explainer on BERT, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I gave eight points, from Google's visa search to BERT vs GPT, and expected a small masked-word toy to show why reading both sides helps.

- **Where it resisted, and what I did next:**
  The first toy run was undertrained and got its own showcase examples wrong. Rather than tweak until it looked right, the step size and length were chosen on training accuracy only and the first run was kept. Whisper kept hearing "BERT" as "Burt" or "bird", which is the same sound, but two lines were reworded so the name lands. At the master stage the type check flagged the wide terracotta bars.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the toy guesser and the scenes, checked the claims against the BERT paper, Google's 2019 post, RoBERTa and GPT, and fixed the layout and type-check issues. I accepted calling the 76 % vs 61 % a toy result and keeping the rejected run in the evidence.

- **What I understand now, and what I still do not:**
  I understand why masking lets a model learn from both sides, and why that suits search better than writing. I'm still curious how much of BERT's gain came from both-way reading versus sheer data and size.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
