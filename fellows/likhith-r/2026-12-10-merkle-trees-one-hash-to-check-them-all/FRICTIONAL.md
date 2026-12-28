# Frictional Log — Merkle Trees: One Hash to Check Them All

> Append dated entries as you go; never rewrite an earlier one.

## 2026-12-10 — Build a 60-second explainer on Merkle Trees, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I wanted to show why one root hash can vouch for a whole dataset, and that proving one item is inside costs almost nothing.

- **Where it resisted, and what I did next:**
  The brief had more dated facts than 60 seconds could narrate, so before building I chose one idea per beat with the dates as captions. Two brief claims needed care: the 1987 date (the proceedings say 1988) and Git's SHA-256 move (Git 3.0 is still planned). In 9:16 the hook's question ran past the safe edge and a popped tile sat on the frame edge in 16:9; both were moved.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the evidence run and the scenes, checked the claims against the patent, the papers, the RFC and Git's release notes, and fixed the layout issues. I accepted the captions-not-narration pacing and the corrected dates, and kept the three flagged lines as worded.

- **What I understand now, and what I still do not:**
  I understand why only log₂ n hashes are needed for a proof and why one changed byte shows up all the way to the root. I still don't know how Git will handle mixed SHA-1 and SHA-256 repositories in practice.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
