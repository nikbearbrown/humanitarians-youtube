# PEDAGOGY — Ep. 24, *Bring It Aboard.*

Reel: `crew-assistant` · playlist **AI in Astronomy & Space Science** ·
channel **@HumanitariansAI** · register **Plain** · audience **STUDENTS**.

Source topic: `weekly_stem_videos/ideas.md`, Astronomy #24 — *AI crewmates in
orbit: voice assistants like CIMON on the ISS and Callisto on Artemis I, and
what an AI helper must do for astronauts far from Mission Control.*

---

## 1. What a viewer should be able to do afterwards

Not "know that astronauts have voice assistants". The skill is a habit of
sorting:

> **Split your questions into the ones with an answer on a page and the ones
> that need a judgment. Let the assistant take the first kind, and only where
> it can actually answer from where you are.**

The episode makes that sorting numerical. One line,
`W = n [ f t_a + (1 - f)(R + T) ]`, prices a crew's day of waiting three
ways — ask the ground, an assistant thinking on Earth, the same assistant
aboard — and the answer changes by a factor of nine between the last two at
Mars, while at the station it changes by nine seconds.

## 2. Where the spine question lands — when to use AI, and when not

- **Use it.** For lookups — a procedure step, a torque value, where a spare
  is stowed — an assistant turns a hundred minutes of waiting a day into
  fifteen at the station, and sixteen and a half hours into under two at
  Mars. That is the scaffold: it reaches what is already written down.
- **Mind where it runs.** An assistant whose thinking happens on the ground
  inherits the light delay on every lookup. Near Earth that is free; at Mars
  it saves almost nothing. The film's first real system did its thinking in
  Frankfurt, and the film says plainly that this was the right design for
  the station.
- **Do not lean on it.** B08 and B09: once the lookups are fast, 96% of the
  remaining wait is two judgment calls, and no speed-up of the assistant
  touches them. The only way to remove that floor is to let the assistant
  make the calls, which is the crutch. On the way to Mars the person who
  takes them is the crew.

For students specifically: this is the same split as homework help. Looking
up a formula, a definition, a step you forgot — fine, and fast. Deciding what
your answer means is the part the speed-up cannot reach, and should not.

## 3. Honesty checks I made myself

- **The assumptions are named as assumptions, on screen** (B05): 20 questions
  a day, 9 in 10 lookups, 15 s per answer, 5 minutes for the ground to turn a
  question round. None is a measured mission figure. `check_crew.py` C9
  sweeps them over 100 combinations: an assistant aboard saves at least 59%
  of the wait at Mars-farthest, one thinking on Earth at most 24%, and at the
  station the two never differ by more than nine seconds a day. The shape
  does not depend on my choices.
- **The station's light-time is a lower bound** (up to a relay in
  geostationary orbit and back down), and C10 shows that quadrupling it still
  leaves the Frankfurt choice costing under a minute a day.
- **The falsification ships twice.** B06 shows where the episode's own
  headline does NOT hold — near Earth, where the brain lives barely matters —
  and B09 shows the limit of the fix itself.
- **No system is graded.** The film does not claim how well CIMON or Callisto
  answered anything. It uses only what their builders published about where
  the processing happened, and cites it.

## 4. Fence against the rest of the playlist

Checked against the `ideas.md` Notes and all 23 built episodes. Ep. 06 used
the Mars light delay as the reason a rover must drive itself; this episode
uses the same physics only as an input, and is about a human crew asking
questions — no route planning, no target selection. Ep. 21 watched telemetry
for faults; nothing here is telemetry. No number or source is shared with an
earlier episode.

## 5. Voice

Kokoro `af_bella`, as Eps. 06–23 were, against the channels table's current
`am_onyx`. A deliberate, recorded deviation for series continuity. CIMON is
pronounced like the name Simon, fixed with a pronunciation entry rather than
a respelling.

## 6. Cost

Fellow Tier throughout — Kokoro, Manim, Remotion, all local. **$0.00.**
Nothing published.

---

**VERDICT: PASS.** Clear to generate audio and build.

**Om Mali**
01 / 01 / 2027
