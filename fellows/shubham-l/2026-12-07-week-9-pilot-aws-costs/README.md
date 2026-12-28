# Week 9: Sizing the Medhavy Pilot on AWS

**Weekly progress update (Medhavy)** · **Reporting week:** 2026-12-07 · **Fellow:** Shubham L.

## Executive Summary

What Chaitanya and I are working out this week: what the Medhavy two point oh pilot will cost on A W S, how to cut that cost, and how often to take snapshots.

**Takeaway:** On AWS the safe pilot is also the cheap one: a separate small instance costs about what scaling prod up does.

## Evidence — Open Directly

- **Watch (16:9, 4K):** _Week9PilotAwsCosts_ShubhamL.mp4: Drive link to add after upload_
- **Watch (9:16, 4K):** _Week9PilotAwsCosts_ShubhamL.mp4: Drive link to add after upload_
- [All renders on Drive](https://drive.google.com/drive/folders/1wGT_paFqo03H4KRqjkETQ5ESL5Rw_ELP)
- [Beat sheet](beat_sheet.json) (10 beats) · [vertical beat sheet](vertical/beat_sheet.json)
- [Fact check](FACTCHECK.md) · [Sources](SOURCES.md) · [Shot list](SHOTLIST.md) · [Prompts](PROMPTS.md)
- [Frictional log](FRICTIONAL.md)
- [2026-12-08 pilot proposal, with Chaitanya](2026-12-08-pilot-proposal.md)

## Human and AI work

- **Mine:** topic and framing, review of every claim against the cited sources, final approval.
- **Claude (Claude Code):** drafted the beat sheet, narration, demo code and figure layouts.
- **Kokoro `am_onyx` (Liam):** AI narration, disclosed in the first beat.
- **Corrected during the build:**
  - Accent text darkened to pass the WCAG contrast check.
  - Type enlarged on every card to meet the 4K minimum glyph size.
  - Verdict and outro beats rebuilt as new layouts because the stock ones left the frame mostly empty.
  - Notes cut to 12 words or fewer; labels that were truncated on screen were reworded.

## Status

- Waiting for the Professor's approval so we can move forward. Chaitanya and I sent the plan on 2026-12-08: run the pilot on the dev server with an extra EBS volume, test data and its own database, with monthly snapshots keeping 3 and a copy in a second region ([proposal](2026-12-08-pilot-proposal.md)).
- Costs are estimates from AWS list prices. The film was made on 2026-12-07, before the plan above; the plan replaces the film's daily, keep-7 snapshot schedule.
- Vertical (9:16) master passes GATE V frame QC but not GATE T's portrait type-size floor.

## Rebuild

Built with [brutalist.art](https://github.com/nikbearbrown/brutalist.art) (free path: Kokoro, Remotion).
Scene components come from `runtime/remotion/src/scenes/FellowKit.tsx` (not yet merged into the toolkit).
See [BUILD-PROMPT.md](BUILD-PROMPT.md). Renders are on Drive, not in this repository.
The rendered narration says my full name; per this repository's rule the beat sheets here use "Shubham L.".
