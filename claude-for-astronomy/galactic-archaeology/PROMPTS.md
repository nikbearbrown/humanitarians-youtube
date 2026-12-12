# PROMPTS — Ep. 19, *galactic-archaeology*

Beat-prefixed prompts for every slot. This reel has **no open slots**: every
beat is generated deterministically by this repo. The prompts below are the
*generation* prompts — what each asset was asked to be — kept so the reel can
be rebuilt from scratch. No paid API anywhere. Spend: **$0.00**.

---

## B00 — cold open, `ClaudeComposerAsk`

> Composer on the cream stage. Greeting `Ola, HAI`. Type the ask about which
> stars came from which swallowed galaxy. Running text
> `re-plotting the same stars in another space...`. Three output lines, the
> third carrying the episode: *"Plot those instead: the swallowed galaxy is
> one clump."* Footer chip `@HumanitariansAI` — **set explicitly; the schema
> default is `@NikBearBrown`.**

## B01 — `B01_Presenter`

> Name card. OM MALI writes in with a terracotta hairline; role line beneath.
> **Reveal the series line and corner bug early**, not last, so the lower band
> is never empty mid-beat. Then a card splits down a centre rule: left ink,
> *THE ALGORITHM / was the easy part*; right terracotta, *THE AXES / were the
> problem*.

## B02 — `B02_OneBreath`

> The BLUF card, three lines typing on: *THE STARS SCATTER* (sub: position
> forgets where they came from) · *THE ORBITS DO NOT* (sub: energy and angular
> momentum are conserved) · *SO CHANGE THE AXES*, accented and underlined.
> Closer: *same stars, same instant, nothing added*.

## B03 — `B03_TheData` + `funnel.png`

> Three counts as bars on a **log** axis. Land the *x10 per rail* note first —
> without it the bars read linear and a factor of 53 looks like "a bit
> smaller". Rows: *1.8 billion — sources in DR3*; *585 million — five-parameter
> astrometry*; *33.8 million — with a radial velocity*, accented. Closer:
> *the sixth number is the scarce one*.

## B04 — `B04_WhereTheyAre` + `sky.png`

> The whole sky, both populations at once, fading up together so neither is
> introduced as "the answer". Then the legend that makes the beat work:
> ink = *the smooth halo*, terracotta = *one swallowed galaxy*. A note:
> *86% of sky cells — not a patch, a shell*. Closer, accented:
> *position tells you nothing*.

## B05 — `B05_WhatOrbitsRemember` + `orbit.png`

> Rosette left, empty box right. Label the left *ONE STAR, ten billion years
> of positions*; the right *the SAME star's energy and angular momentum*, then
> add its second line — *one point, and it never moves*. Closer: *forgets
> where, remembers what*.

## B06 — `B06_TheClump` + `iom.png`

> The payoff. Same stars, replotted. Axis labels **outside** the plate:
> *angular momentum, Lz* and *orbital energy*. Draw a terracotta ring around
> the knot. A note: *the SAME stars as the last beat* — because the viewer
> must not suspect a different sample.

## B07 — `B07_TwoSpaces` + `recover.png`

> The load-bearing beat. Four bar tracks, filled in two labelled pairs:
> *ENERGY + ANGULAR MOMENTUM* → **99%** completeness, **90%** purity; then
> *POSITION* → **33%**, **28%**. Land the note beneath both: *same algorithm,
> same cut, same stars*.

## B08 — `B08_TheRealHalo` + `linkage.png`

> A dendrogram with a dashed cut. Label the cut *keep only groups above
> 3 sigma*. Then **67** large in the accent with *significant groups*; a
> smaller *~12% of the halo sample*; then the name, *Gaia-Enceladus, about 10
> billion years ago*.

## B09 — `B09_TheCatch` (card, no plate)

> The attack on the episode's own claim. A card headed *A SIGNIFICANT CLUMP*,
> then two rows: *a galaxy we swallowed* and, beneath it, *or a resonance with
> our own bar*. Name the *Hercules stream* under the second, accented. Closer:
> *the clump is real. the history is not proven.*

## B10 — `B10_TheTell` (type only)

> One line types: *IT FINDS GROUPS IN WHATEVER SPACE YOU GIVE IT*. Beneath it,
> two struck-through lines: *and tells you the space was right* / *and tells
> you the group is a history*. Then, accented: *both of those are yours*.
> Closer: *choose the axes. then try to break them.*

## B11 — verdict, `ClaudeVerdictArtifact`

> Heading *When the algorithm is the easy part*, five lines. **Props are
> `artifactTitle` / `artifactHeading` / `artifactLines`** — this component has
> no `title`, no `rows` and no `folderLabel`; an unknown key is dropped by zod
> and the component renders its own demo card instead.

## B12 — handoff, `ClaudeComposerAsk`

> Greeting fixed to `Your turn.` The prompt types itself while the narration
> reads it aloud and discusses it: *"Name three quantities my data conserves,
> or nearly conserves, over time. Tell me which of them I have never plotted
> against the others."* Two output lines say what to look for. Footer chip
> `@HumanitariansAI`, set explicitly.

## B13 — outro, `ClaudeTitleOutro`

> Poster restate: **Change What You Plot.** with the terracotta period,
> `handle: @HumanitariansAI`, `subline: Claude for Astronomy - Ep. 19`.
> **Props are `title` / `handle` / `subline`** — not `subtitle`, not
> `folderLabel`.

---

## Plate generation

> `python -I assets/gen_gaia.py`
>
> Build a toy halo and one accreted satellite from their integrals of motion;
> run ONE clustering algorithm at ONE threshold in two coordinate spaces;
> assert nine claims; write six plates carrying imagery only. Seeded
> 1901/1902. Fail loudly and write nothing if any assertion breaks.
