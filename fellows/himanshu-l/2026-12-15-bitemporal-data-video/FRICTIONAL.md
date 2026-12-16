# Frictional log: Two Clocks: Bitemporal Data, Explained.

## 15 Dec 2026

**Tried and expected.** Make the Week 3 STEM video with the Brutalist toolkit, the same way as
Weeks 1 and 2: script from the week's real data, Kokoro audio (Bella), Remotion scenes, 4K.

**Where it resisted.**
- Docker Desktop hung on start (its VM never answered) and needed a WSL restart before any of
  the week's queries could run.
- A preview frame showed the verdict card dropping "127." from "127.4 M versions": the card reads a
  leading number with a dot as a list marker. The line was reworded before the final render.
- The same two toolkit checks as Weeks 1-2 were handled the same way, **under my decision of
  9 Dec 2026**: the final-frame underfill check runs in lenient mode, and the text-size check
  (GATE T) still fails on labels of about 34 px against a floor of about 42 px.

**What Claude contributed.** Claude (Claude Code) wrote the script and scenes, queried the silver
table for every number, generated the audio, rendered the video and checked preview frames.
I chose the weekly routine and the voice. **I have not yet watched the full render end to end**;
that review is mine to do before the video is shared.

**Now understood.** A table with one date per number silently overwrites the history a backtest
needs; the second clock (when a version was known) is what makes "as of" queries possible.

**Still open.** My full watch-through and any corrections from it.
