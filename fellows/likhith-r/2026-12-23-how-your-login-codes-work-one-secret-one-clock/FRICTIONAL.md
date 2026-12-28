# Frictional Log — How Your Login Codes Work: One Secret, One Clock

> Append dated entries as you go; never rewrite an earlier one.

## 2026-12-24 — Build a 60-second explainer on How Your Login Codes Work, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I wanted to explain something everyone uses every day: how the 6-digit login code can be right without the phone ever talking to the server.

- **Where it resisted, and what I did next:**
  Two points in my brief didn't survive the sources: "usually" for accepting neighbouring windows, and "a few tries per window" as a strong limit, which still adds up to 0.86 % over a day. RFC 6238's own test table only reproduced with the longer seeds in its sample code, not the 20-byte secret its text describes. In the stills and frames, several labels crossed the safe edge or overlapped, and one beat showed a hash byte before its turn; all were fixed before the masters.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the TOTP code and the guessing arithmetic, read the RFCs, NIST and CISA directly, built the scenes, and fixed the layout and type-check issues. I approved the three reworded lines and signed off the fact-check.

- **What I understand now, and what I still do not:**
  I understand why the codes match without any messages, and why a relayed code still works on a fake site while a passkey doesn't. I still don't know how many services accept neighbouring windows by default, because it differs by library and server.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
