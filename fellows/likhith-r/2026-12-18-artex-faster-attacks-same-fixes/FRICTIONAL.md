# Frictional Log — ARTEX: Faster Attacks, Same Fixes

> Append dated entries as you go; never rewrite an earlier one.

## 2026-12-18 — Build a 60-second explainer on ARTEX, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I wanted a video about AI-run attacks that leaves people knowing what to do, not scared.

- **Where it resisted, and what I did next:**
  The press coverage disagreed with itself on dates, numbers and victims, so every claim was checked against the FBI, CISA, Microsoft, Mandiant and CrowdStrike directly, and several brief points were corrected or dropped. Keeping it calm meant showing attack stages only by name. In 9:16 several labels crossed the safe edge and the summary line didn't finish typing before the cut; all were fixed before the masters.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the toy models, built the scenes, read the primary sources and corrected the brief where they disagreed, and fixed the layout and type-check issues. I accepted the corrections, crediting CISA for the advice to individuals, and asked for the hidden-instructions finding to be added with a clear label.

- **What I understand now, and what I still do not:**
  I understand why automation speeds up attacks without making them smarter, and why every defence in a chain multiplies. I still don't know how widely ARTEX's forks are used now, because the counts in different reports don't agree.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)

## 2026-12-20 — Took every country and group name out of the video

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  On review, I decided the video shouldn't name any country or group, even though Microsoft and CrowdStrike do.

- **Where it resisted, and what I did next:**
  B04 said ARTEX "turned up in real attacks by China-linked groups", and its two cards named the groups. B04 was re-recorded as "Built for authorised testing, it soon turned up in real attacks", and the cards now show only each source, its date and the counts. B04 became about a second shorter, so the outro holds longer to keep the video at exactly 60 seconds. Both masters were exported again and passed GATE T and GATE V, and I replaced the videos on Drive.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code made the change, re-checked the new line with speech-to-text, re-ran the gates and updated the shot list, build log and fact-check. The fact-check keeps the Microsoft and CrowdStrike attribution quotes as a record, with a note that the video names no country or group.

- **What I understand now, and what I still do not:**
  The defensive message doesn't depend on who is attacking, so leaving the names out loses nothing. Attribution stays in the fact-check for anyone who wants it.

- **Evidence:** [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [shot list](SHOTLIST.md) · [script](SCRIPT.md)
