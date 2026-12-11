# Frictional Log — RSA: The Math Behind the Padlock

> Append dated entries as you go; never rewrite an earlier one.

## 2026-12-09 — Build a 60-second explainer on RSA, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I wanted a layman to come away knowing what RSA is and how it keeps data safe, with a toy key small enough to follow every step.

- **Where it resisted, and what I did next:**
  My first review cut failed my own test: the summary line showed a false word before correcting it, and the ideas came too fast to follow. I chose to keep 60 seconds and rebuild with one idea per beat, which meant dropping the derivation, the padding and the history from screen. During the rebuild the type check read the clock's hub and hand as a text run in 9:16, so they were enlarged. Two facts had moved since the brief: NIST IR 8547 went final and TLS 1.3 has a new RFC number.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the toy and the scenes, checked the claims against the RSA paper, the RFCs, the RSA-250 announcement and NIST's documents, and rebuilt the cut after my review. I accepted the layman rebuild, the toy labels and the corrected NIST and RFC citations, and kept the two flagged lines as worded.

- **What I understand now, and what I still do not:**
  I understand why the public key can lock but not unlock, and why the whole scheme rests on factoring being slow. I still don't know when a quantum computer big enough to run Shor's algorithm will exist; nobody does.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
