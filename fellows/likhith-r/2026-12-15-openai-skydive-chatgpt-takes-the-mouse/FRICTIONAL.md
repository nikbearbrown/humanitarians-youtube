# Frictional Log — OpenAI Skydive: ChatGPT Takes the Mouse

> Append dated entries as you go; never rewrite an earlier one.

## 2026-12-15 — Build a 60-second explainer on OpenAI Skydive, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I wanted to explain a product that launched the day before, and show why a 17× faster agent doesn't finish tasks 17× faster.

- **Where it resisted, and what I did next:**
  The facts were brand new, so every claim had to come from OpenAI's own post rather than coverage, and several things (the model name, latency, accuracy) simply aren't published. The accessibility example needed a source that actually described it, which turned out to be CNBC. In 9:16 a toy label crossed the right edge and had to be moved before the gates passed.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the toy model and the Amdahl solve, built the scenes, checked the claims against OpenAI's post, the system card and CNBC, and fixed the layout issues. I accepted crediting CNBC for the accessibility example, labelling prompt injection as a general risk, and keeping the derived 13 % on screen as our calculation.

- **What I understand now, and what I still do not:**
  I understand why streaming beats a screenshot loop and why waiting time caps the overall speed-up. I still don't know what model Skydive runs on or how fast each step is in milliseconds, because OpenAI hasn't said.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
