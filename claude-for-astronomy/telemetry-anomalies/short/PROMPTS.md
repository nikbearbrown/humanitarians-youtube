# PROMPTS — Ep. 21, *telemetry-anomalies*

## The two ASK→RESULT pairs that ship

### B00 — the cold open

**Ask:** "A probe has 2,500 housekeeping channels sampled every ten seconds.
One of them is slowly failing. How do you catch it without waking the flight
team every thirty seconds?"

**Result lines:**
```
21.6 million readings a day. A 3-sigma alarm fires 58,316 times
Raise it to 6 sigma and you still get one every 23 days
Ask 3 sigma FIVE TIMES IN A ROW: one every 884 years
```

Each line is a claim the episode then shows being made: F1/F3, F5, F6.

### B02 — the overview, written and corrected

The hesitant writer types:

> A probe has thousands of sensors.
> To catch a failure early
> you need **a more sensitive alarm**.

and replaces the marked phrase with **an alarm that asks again**.

**The correction IS the reel's misconception**, per EXECUTIVE-SUMMARY LAW —
not a synonym swap. "More sensitive" is precisely the framing B05–B07
dismantle, and the whole phrase is the trigger so the corrected sentence
stands alone as the episode's claim.

### B12 — the handoff

**Prompt the viewer pastes:**
> "Here is my alerting rule and how often it runs. Work out how many times a
> day it fires on noise alone, and tell me how long I am allowed to wait
> before acting on one."

**Result lines:**
```
Expect a COUNT you have never computed, not a better model
The second answer is not in your data - go and ask the hardware
```

The two halves are deliberate: the first is arithmetic Claude can do, the
second is the thing B10 says no model can supply. The prompt teaches the
distinction by asking for both at once.

---

## Build sequence

1. **Read `ideas.md`, including the Notes.** Topic 21, fenced against
   Eps. 03, 06, 10, 14, 15 and 28.
2. **Write the statistics before the script** — `assets/telemetry.py`. The
   closed form first; the simulation only ever confirms it (C9).
3. **Ask the data what the episode is.** The planned claim "persistence is
   nearly free" was false against a 3σ single-sample baseline. The honest
   comparison — equal-or-better false-alarm rate — turned out stronger:
   quieter *and* faster. See `SOURCES.md` correction 3.
4. **Nine assertions before any plate is written.**
5. **Draw five plates, then LOOK at them.** Four were wrong in ways no gate
   can see: a coloured needle in a haystack the beat calls uniform, a curve
   off the bottom of its axis, a fault panel that opened after the fault,
   and a plate wasting its lower fifth.
6. **Write the beat sheet SHOW-first**, then narration as the voice reacting.
7. **GATE P.** Signed before any audio.

## Narration budget

```
416 words total
body beats B03-B10 : 24-33 words each
bookends            : exempt (the ask, the overview, the handoff, the verdict)
predicted           : 416 x 0.3779 = 157.2 s  (2:37)
worst observed model error across Ep. 06-20, +10.4% -> 174 s (2:54)
ceiling             : 180 s (3:00)
```

Measured MP3 durations replace this estimate entirely at the audio stage.

## What was never asked for

- No image generator, no stock footage, no lifted figure. Every plate is
  drawn by `gen_telemetry.py` from numbers this build computed.
- No paid API, no key, no credential. **$0.00.**
- No publication. The masters stay in this folder.
