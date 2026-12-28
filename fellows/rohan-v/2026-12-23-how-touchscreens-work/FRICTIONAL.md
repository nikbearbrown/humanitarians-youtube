# FRICTIONAL — How Touchscreens Work

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it resisted, what was
done about it and what was learned, appended as the work goes and never rewritten. What an entry contains, and why:
<https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-23 — Solving the field, and a glove that beat a finger

> Written during the build (23 Dec), late, for the week of 14–18 Dec.

**Working on.** One of two STEM explainers for last week. I asked for options, picked this one and "How ZIP Files Work",
and asked for a check that neither had been done before.

**Tried, and expected.**
- No prediction was written down before the build.
- What was tried: a 3D solve of the electric field at one wire crossing, with a fingertip, gloves, a plastic pen and a
  conductive patch on the glass; then a 480-crossing screen with noise, 5,000 random touches and two fingers at once.

**Where it resisted, and what I did next.**
- The first run took four minutes and stopped on a spline error from repeated sample positions. The mesh is lighter now,
  the solves run in parallel and are cached, and a run takes about a minute. A tighter solver tolerance gave the same
  answer to about five digits.
- The conductive glove tip scored 109% of a bare finger. It comes from the flat 6 mm patch in the model, not from gloves
  being better, so the screen says "FULL" and the number is in FACTCHECK.
- The research pass found no source for 240 scans a second, and showed that water can push the signal either way. The
  film says "around a hundred" and only "dry the glass".
- Snapshot review found grey wires, faded grid edges, labels on top of objects, and phone labels at or past the edge.
  All were fixed before the renders.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude offered the topics, searched the repository for earlier videos, researched the sources, wrote the simulation,
  the narration and the docs, and built the scenes. I picked the topic and set the scope (two explainers, no progress
  video). Review of the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: a touchscreen reads a small dip in an electric field at each wire crossing, and a weighted average places the
  finger more finely than the wires are spaced; reading every crossing is what makes two fingers work.
- Still don't: how close this model is to a real phone's raw signal, and how a controller tells a wet screen from a
  finger.

Evidence: [`evidence/run.log`](./evidence/run.log), [MEASUREMENTS](./MEASUREMENTS.txt).
