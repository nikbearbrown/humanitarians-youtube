# Frictional Log — The Fellows YouTube Publishing Script

> Append dated entries as you go; never rewrite an earlier one.

## 2026-11-29 — Build a 60-second project update on my Fellows YouTube publishing script, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I wanted a 60-second update that shows how my Part 2 script really behaves, with every state on screen coming from my code instead of a mock-up.

- **Where it resisted, and what I did next:**
  Running my code in node turned up a title bug: a run of capitals isn't split, so "MCPProtocol" stays as one word. I chose a cleaner example for the video and noted the finding. Keeping the video private-safe took care too: no ids, no real names. The narration also started long (258 words) and had to be cut to fit exactly 60 seconds.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  I wrote the Apps Script. Claude Code copied it into `evidence/`, wrote the node runs and the simulation with mocked Google services, drafted the beat sheet, built the scenes and ran the pipeline and gates. I accepted the measured 5.3–10.3 MB, chose the example names, and asked for the people's names to come out of the status beat.

- **What I understand now, and what I still do not:**
  Seeing my own state machine run step by step made it clear why saving the video id before the playlist step matters. I still need to decide how to handle capital-letter runs in titles.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
