# Frictional Log — How Google Flow Makes Realistic Video

> Append dated entries as you go; never rewrite an earlier one.

## 2026-12-05 — Build a 60-second explainer on how Google Flow makes realistic video, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I wanted to explain why Flow's clips look filmed, with a toy that shows why denoising the whole clip together beats denoising frame by frame.

- **Where it resisted, and what I did next:**
  The facts had moved: Flow's default model is no longer Veo, so the script had to say what powers it today while explaining the mechanism Google actually published (Veo 3). The toy's exact denoiser memorises its training clips, which is disclosed. Before the review cut, the type check read warm thumbnail tiles as accent text, so they were recoloured. At the master stage, cards sliding in from the side crossed the 9:16 safe edge mid-animation, so they now slide vertically.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the toy and the scenes, checked the claims against the diffusion papers, Google DeepMind's Veo 3 report and model cards and Google's Flow pages, and fixed the layout and type-check issues. I accepted the correction about Gemini Omni, labelling the toy as not Veo, and saying on screen what Google hasn't published.

- **What I understand now, and what I still do not:**
  I understand how latent diffusion turns noise into a clip and why joint denoising keeps motion consistent. I still don't know how Gemini Omni works inside, because Google hasn't said.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
