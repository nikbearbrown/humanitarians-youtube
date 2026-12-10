# Frictional Log — Constrained Decoding: Forcing Valid JSON

> Append dated entries as you go; never rewrite an earlier one.

## 2026-12-04 — Build a 60-second explainer on constrained decoding, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I gave eight points, from the parse crash to the format-vs-reasoning debate, and wanted a toy that shows a masked step and the parse rate with and without the mask.

- **Where it resisted, and what I did next:**
  The first toy model was far too weak: only 5 of 1,000 free outputs parsed, so it didn't look like a real model that sometimes slips. The strength setting was raised once and frozen, and that is disclosed. Whisper also kept mishearing short openers, so several lines were reworded, and in the 9:16 cut the type check read a thin bar as text, so the bars got thicker.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the toy model and FSM and the scenes, checked the claims against the Outlines paper, OpenAI's post, the llama.cpp docs and the Tam et al. study, and fixed the audio, layout and type-check issues. I accepted showing the disputed study as one study and keeping the draft run in the evidence, and I re-checked the key quotes on the live pages before signing off.

- **What I understand now, and what I still do not:**
  I understand how a grammar becomes a mask on the next-token probabilities, and why precomputing the index makes it cheap. I'm still curious how much a strict format really costs reasoning, since the evidence is split.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
