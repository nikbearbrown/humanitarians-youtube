# PEDAGOGY — Ep. 22, *Fly Higher.*

Reel: `meteorite-drones` · playlist **AI in Astronomy & Space Science** ·
channel **@HumanitariansAI** · register **Plain** · audience **STUDENTS**.

Source topic: `weekly_stem_videos/ideas.md`, Astronomy #22 — *Finding
meteorites with drones.*

---

## 1. What a viewer should be able to do afterwards

Not "know that drones find meteorites". The skill is a conversion:

> **Read a model's capability as a number of metres, and read those metres as
> hours of searching.**

A student who has watched this should be able to take any detector they use —
an image classifier, a microscope count, a sensor threshold — and ask *what
physical quantity does getting better at this actually buy me?* In this case
the chain is explicit and arithmetic:

```
smallest reliable target (px)  →  maximum altitude (m)
maximum altitude (m)           →  ground per hour (km²/h)
ground per hour                →  does the search fit the weather window?
```

Every link is a line of code in `assets/search.py`, and the film shows the
code's answer rather than quoting a result.

## 2. Where the spine question lands — when to use AI, and when not

The channel's standing question is *crutch or scaffold*. This episode gives
the sharpest version of it I have been able to build so far, because here the
boundary is a physical one rather than an ethical one:

- **Use it.** 74,216 frames is 82 hours of looking. No one is going to do
  that inside a 15-hour weather window, and a model that shortlists 74 rocks
  turns an impossible task into a walk. This is scaffold: the model does the
  part a person cannot, and hands back something a person *can* check.
- **Do not lean on it.** The model's shortlist is 74 candidates for one
  stone. It has not found the meteorite; it has told you where to walk. And
  nothing in the model knows how fast the weather is closing, or how fast the
  airframe can fly. B10 and the verdict card both say this plainly: *the
  model sets how high you can fly; the sky sets how high you should.*

That distinction is the episode. It is also why the falsification beat (B09)
is not an apology — the student needs to see a payoff curve flatten, and see
why, before they will believe that "improve the model" is sometimes the wrong
next move.

## 3. Honesty checks I made myself

- **The headline is falsifiable and the falsification ships.** The h² scaling
  stops at 27.4 m, where the aircraft's own speed limit takes over. That is
  not editorial modesty — it comes out of `min()` in `search.py`, and B09
  shows the second improvement buying half what the first one did.
- **The numbers are computed, not cited.** Ten claims are asserted in
  `assets/gen_search.py`; if any fails, no plate is written. Nothing on
  screen is a figure I remembered from a paper.
- **The exact 4× and 2× are an artifact of where I put the grades, not a
  theorem.** The cap happens to land on the 8-pixel altitude for this camera
  and this shutter. I say "four times" and "twice" because that is what this
  configuration gives; `FACTCHECK.md` F6 records that a different exposure
  moves the kink.
- **The worked example is a constructed one.** It is a realistic commodity
  drone and a realistic strewn field, not a particular recovery. The film
  never claims to describe a specific find, and `SOURCES.md` says so.
- **The plate that could have cheated does not.** `gsd.png` carries no
  terracotta at all. Its claim is that the 4-pixel panel is unrecognisable;
  marking it would have handed the viewer exactly the discrimination the beat
  says the camera destroyed.

## 4. Fence against the rest of the playlist

Checked against the `ideas.md` Notes and against all 21 built episodes:
this one is a **ground search after the fall is over**. It does not detect or
track the body in flight (Ep. 08), does not reconstruct a cleaner image from
a noisy one (Ep. 09), does not plan an observing schedule (Ep. 17), does not
count surface features to date terrain (Ep. 18), and does not set a decision
rule on a repeating stream of readings (Ep. 21). No number, plate or source
is shared with any earlier episode.

## 5. Voice

Narrated with Kokoro `af_bella`, as Eps. 06–21 were. The toolkit's channels
table now assigns `claude-hai` the voice `am_onyx`; I am knowingly keeping
the series voice rather than changing narrator mid-playlist. If the playlist
is ever rebuilt, it should move to `am_onyx` as a whole, not from one episode
onward. Recorded here, in `beat_sheet.json` and in `SOURCES.md`.

## 6. Cost

Fellow Tier throughout. Kokoro, Manim and Remotion, all local. **$0.00.**
Nothing published.

---

**VERDICT: PASS.** Clear to generate audio and build.

**Om Mali**
18 / 12 / 2026
