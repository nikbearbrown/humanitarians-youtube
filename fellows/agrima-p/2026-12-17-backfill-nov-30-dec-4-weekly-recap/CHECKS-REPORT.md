# CHECKS-REPORT — weekly-recap-made-with-ai

_Backfill for the week of 30 Nov – 4 Dec 2026, made on 16–17 Dec 2026._

## Chassis

User asked for a "CLI Explainer" weekly recap, "Weekly Work Recap" (about 3 minutes, no longer, 16:9, with a
9:16 version). Built on the same spine as the earlier recaps: B00 cold open with the intro ("Hi, I'm
Agrima") → ASK → CODE (`weekly_recap_v1.py`) → OUTPUT (x4 parts) → CHANGE → CODE (`weekly_recap_v2.py`) →
OUTPUT → closing → HANDOFF → OUTRO. The PROBLEM beat of the earlier recaps is dropped. Total 143.7 s (2:23.7);
the 9:16 is 148.2 s with a 4.5 s silent end card and keeps every beat.

## Disclosed deviations

1. **Voice/branding** — af_bella (Kokoro), speed 0.9, and the @HumanitariansAI handle, as requested.
2. **Length** — the brief's six sections add up to 3:00 on paper, but the content the user listed is short
   and the brief says to add nothing. The recap runs 2:23.7 (under the limit) rather than padding with
   unlisted details. Measured part lengths: intro 9.3 s, article 19.1 s, videos 18.2 s, team meeting
   7.1 s, support work 9.6 s, close 13.2 s (plus the code beats, the ask and the handoff).
3. **Left general** — the three optional bracketed lines were left general, as the brief allows: the
   meeting topic, the support-work details, and the next step ("I will continue this work"). The attached
   Madison social-strategy PDF was read for context only; nothing from it is in the video.
4. **Chassis wording** — the brief's section order is kept (intro, article, videos, meeting, support,
   close). The code/ask/change/handoff beats come from the CLI Explainer chassis and are added around the
   user's sections; the user's own sentences are unchanged.
5. **Statuses** — v2's statuses (published, made, attended, supported) are descriptive labels chosen to
   match the listed items; no new claim is made.
6. **Logos** — none. Substack and GitHub appear as plain text. Nina and Yatra appear only as names.
7. **The GitHub claim** — "Links to all work are in my weekly report on GitHub" is the user's statement. The
   toolkit has not pushed this week's files, and no link is shown on screen.

## Gates

- **Remotion (composer, code and outro beats)** — rendered in both orientations.
- **Gate F** — FACTCHECK.md, SHOTLIST.md and PROMPTS.md present in the reel and in `short/` before the render.
- **Gate B (pixel layout audit)** — passed in both formats. The first 16:9 run flagged the part-three
  progress dot (a number label under a line); the old progress line is now faded out when the new one
  appears, and the scenes were re-rendered.
- **Gate V (frame QC)** — 16:9: BLOCKER 0, MAJOR 4. 9:16: BLOCKER 0, MAJOR 6. All MAJORs are
  "underfill" notes (sparse frames: the cold open and the end card, and light scenes). The tool prints
  "FAILED" for these; accepted because there are no blocking defects.
