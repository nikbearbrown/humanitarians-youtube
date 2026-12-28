# Frictional Log — GPT-6.3 Astra: The AI That Works All Day

> Append dated entries as you go; never rewrite an earlier one.

## 2026-12-24 — Build a 60-second explainer on GPT-6.3 Astra, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I wanted a video about the week's biggest AI release that explains how an AI can work on one task all day, and leaves people knowing which limits to set first.

- **Where it resisted, and what I did next:**
  OpenAI says what Persistent mode does, not how. Only context compaction is in its docs, so planning and checkpoints are shown as general techniques, labelled on screen. Two press figures didn't hold up: KernelGen has a different number in the system card, and the "29.3 % skipped permission checks" figure means something else there, so it was left out. Speech-to-text heard "So fence it in" as "Don't fence it in", so B09 was reworded, and the voice read "6.3" as "six. three" until it got a pronunciation entry. In 9:16 several beats sat too low and were raised above the safe line.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the toy models, built the scenes, read OpenAI's post, system card and API docs and corrected the brief where they disagreed, and fixed the layout issues. I accepted the corrections and kept the flagged KernelGen row as worded.

- **What I understand now, and what I still do not:**
  I understand why small error rates wreck long jobs and why checkpoints and checking each step fix most of it. I still don't know how Persistent mode is built inside, because OpenAI hasn't published it.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
