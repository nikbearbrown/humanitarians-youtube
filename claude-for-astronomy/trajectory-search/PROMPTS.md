# PROMPTS — Ep. 20, *trajectory-search*

What was asked for, in what order, and what came back. The ASK→RESULT pairs
the reel ships (B00, B12) are the public face of this; the rest is the
build's own record.

---

## The two ASK→RESULT pairs that ship

### B00 — the cold open

**Ask:** "Getting to Mercury directly costs more fuel than a chemical rocket
can carry. One swing past Venus fixes that. How do you find which swing, out
of trillions of possible routes?"

**Result lines:**
```
Direct: 18.60 km/s. One Venus flyby: 13.66 km/s
But 92% of the flyby routes DO NOT EXIST
And the cheapest one skims Venus at 463 km
```

Each line is a claim the episode then shows being made: F4/F5, F6, F9. The
third is the hook for B09 and lands on the beat's last phrase.

### B12 — the handoff

**Prompt the viewer pastes:**
> "Here is what I am optimising. List every quantity the optimiser is
> allowed to spend to improve my score, and mark the ones I never wrote a
> limit for."

**Result lines:**
```
Expect a LIMIT you forgot, not a better algorithm
Then ask which one it would spend first, and why
```

HANDOFF LAW requires the prompt be read aloud and discussed, and that it be
*interesting* — this one applies the episode's finding to the viewer's own
work rather than inviting them to read more about trajectories. It is the
generalisation of B09: an optimiser spends whatever you left unfenced, and
the useful exercise is finding out what that is before it does.

---

## Build sequence — what was actually asked of the machinery

1. **Read `ideas.md`, including the Notes.** Topic 20. Fenced against
   Eps. 06, 08, 11, 15 and especially Ep. 17 (the other optimisation
   episode). Recorded in `beat_sheet.json: metadata.boundary`.

2. **Build the physics before the script.** `assets/traj.py`: Standish
   ephemeris, vectorised universal-variable Lambert, the shared-periapsis
   flyby solve, the rocket equation. Checked against Kepler's equation
   before anything else ran.

3. **Ask the data what the episode is.** The first thesis — "the optimum is
   a knife edge, prefer a robust one" — was tested on an Earth–Mars porkchop
   and **failed**: that landscape is a broad bowl, and the most slip-tolerant
   alternative saved 25 m/s. The episode was rebuilt around Mercury and
   around what the computation did show. See `SOURCES.md` corrections 1–3.

4. **Nine assertions before any plate is written.** `gen_traj.py` asserts
   C1–C9 and writes nothing if one fails.

5. **Draw five plates, then LOOK at them.** Three were wrong in ways no gate
   can see and every number on them was correct:
   - `fuel.png` on a log axis drew an exponential as a straight line;
   - `land.png`'s ramp made cheap routes and impossible ones the same colour;
   - `assist.png` never visibly closed its own vector construction.
   Plus a sixth: the assisted optimum sat in the last departure column of
   the grid — a boundary reported as a minimum.

6. **Make the picture and the number share an arena.** `descent.png` draws
   a 2-D surface; the headline statistic was 3-D. A drawn walk that happened
   to reach the projected optimum would have contradicted the sentence
   underneath it. Both now come from the same projected surface, and the 3-D
   figure is quoted separately as the stronger result.

7. **Write the beat sheet SHOW-first**, then the narration as the voice
   reacting to it.

8. **GATE P.** Signed before any audio.

---

## Narration budget

```
409 words total
body beats B03-B10 : 29-36 words each
bookends            : exempt (the ask, the read-aloud handoff, the verdict)
predicted           : 409 x 0.3831 = 156.7 s  (2:37)
worst observed model error across Ep. 06-19, +10.4% -> 173 s (2:53)
ceiling             : 180 s (3:00)
```

Measured MP3 durations replace this estimate entirely at the audio stage.
The estimate is a planning tool and never the clock.

---

## What was never asked for

- No image generator, no stock footage, no lifted figure. REBUILD LAW: every
  plate is drawn by `gen_traj.py` from numbers this build computed.
- No paid API, no key, no credential. Fellow Tier: **$0.00**.
- No publication. The masters stay in this folder.
