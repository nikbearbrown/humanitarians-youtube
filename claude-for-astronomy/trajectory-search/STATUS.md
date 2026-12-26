# STATUS — Ep. 20, *trajectory-search*

**DELIVERED.** Both masters built, verified by reading frames, and sitting in
the reel folder. Per house rule, **nothing is published.**

---

## Deliverables

| file | spec | size |
|---|---|---|
| `mp4/claude-for-astronomy_OmMali_04_12_2026.mp4` | **3840×2160**, 24 fps, 3709 frames, 154.58 s | 17.0 MB |
| `short/mp4/claude-for-astronomy_OmMali_04_12_2026.mp4` | **2160×3840**, 24 fps, 3709 frames, 154.58 s | 18.6 MB |

Runtime **2:34.6**, well under the 3:00 ceiling. The master duration equals
the summed narration exactly — the audio is the master clock.

The date is the **Friday of the build week**: built Friday 2026-12-04, which
is itself that week's Friday. Both cuts carry the same filename; the 9:16
lives in `short/`.

The 9:16 is a real portrait build, not a crop: `scenes.py` restacks at
2160×3840 and the Remotion beats use their `*916` compositions.

`mp4/trajectory-search.mp4` and `short/mp4/trajectory-search-9x16.mp4` are the
pipeline's own outputs and will be overwritten by any recompile. The dated
files are copies and are the deliverables.

> **If you recompile, pass `--height 2160` (16:9) and `--height 3840`
> (9:16).** `compile.py` defaults to 720 and says nothing about it.

---

## Pipeline

| stage | result |
|---|---|
| Topic | `ideas.md` Astronomy #20, "Plotting the route to other planets" |
| Facts | 14 claims traced in FACTCHECK; 12 corrections logged in SOURCES |
| Physics | `assets/traj.py` — Standish ephemeris, vectorised Lambert, shared-periapsis flyby solve |
| Plates | 5 generated, **9 assertions** pass or nothing is written |
| GATE P | **signed** (Om Mali, 04/12/2026) |
| Audio | Kokoro `af_bella`, 14 beats, 154.58 s measured |
| Pacing | RT 1.550 / HOLD 0.128–0.970; **no `RT_PORTRAIT` needed** |
| GATE L | **clean** |
| GATE A | **10/10 clean** |
| GATE W | **10/10 clean** |
| GATE B | **20/20 clean**, `--curve-strict`, both aspects |
| Remotion | 4 + 4 beats, props audited against all three zod schemas, 0 unknown |
| compile | **14/14 slots** both cuts, no slates |
| GATE V | **0 BLOCKER, 0 MAJOR — clean on both 4K masters** |
| Frames | read at native 4K in both aspects; **8 defects found and fixed** |
| **Spend** | **$0.00** |

---

## The episode

**Title:** *The Search Spends Your Margin.* · **Ep. 20** · playlist *AI in
Astronomy & Space Science* · register Pragmatist · audience STUDENTS.

The spine is *when to use AI and when not to*. Ep. 18 answered "automate the
measurement, not the calibration". Ep. 19 answered "the algorithm is fine,
the axes are the question". This one is unusual for the series in that its
answer to "should you use the automated method here?" is an emphatic
**yes** — and the lesson is in what that still does not buy you.

Getting to Mercury directly costs **18.60 km/s** of characteristic Δv — a
wet/dry mass ratio of 376, which is to say not a chemical mission at all.
One swing past Venus brings it to **13.66 km/s**, a ratio of 78. That part
is physics, and it is free.

What it costs is that the route becomes a *sequence*, and the landscape of
sequences is not a bowl. **92.3% of the 1,162,800 assisted itineraries do
not exist** — the flyby cannot bend far enough even skimming Venus — so the
map is holes, not hills. Steepest descent from 600 random starts found the
best route **0 times**, and its median answer, **32.0 km/s**, is worse than
ignoring Venus and flying direct. Here, global search is not an optimisation
nicety; it is the difference between an answer and a wrong answer.

And then B09, the falsification, computed by the same machinery rather than
cited: the winning route **skims Venus at 463 km**, because the model's
floor was 300 km and nobody argued with it. Ask for 1000 km of clearance and
the best available route costs **15.17 km/s — 1,507 m/s more**. The search
did not cheat. It spent exactly the margin left unwritten.

---

## Five honest notes

1. **These are patched-conic characteristic costs**, not a mission budget.
   Each leg is pure two-body Sun gravity and a flyby is a point event. That
   is what a porkchop *is* — the standard preliminary tool — and B06's
   citation names the grid and the counts on screen.
2. **"Total Δv" means v∞ at departure plus v∞ at arrival.** Not a launch
   vehicle's C3 budget, not an orbit-insertion budget. The episode never
   calls it either.
3. **The flyby Δv is charged at periapsis, not at infinity.** The simpler
   at-infinity form would have made every assisted route look costlier —
   i.e. would have biased the comparison *toward* this episode's own
   conclusion. The Oberth-correct form is used.
4. **One number is deliberately not spoken.** The *direct* landscape's
   descent success rate moved 28/600 → 1/600 → 12/600 as the grid step
   changed. It is a property of the sampling as much as of the surface, so
   only the two grid-stable figures (0/600 assisted, 17/600 on the
   flattened view) appear.
5. **The episode's original thesis was wrong and was discarded.** It was
   going to be "the optimum is a knife edge, prefer a robust one", built on
   an Earth–Mars porkchop. That landscape is a broad bowl and there was no
   knife edge to find. See `VISUAL-QC.md` §4.

---

## Not done, deliberately

- **Not published.** No publishing machinery exists here and none was sought.
- **`ideas.md` not edited.** Eps. 16–19 are still marked `idea` in that
  backlog; this build did not touch the file, matching prior episodes.
- **The collection README not regenerated.** It is a generated inventory and
  is already stale for Eps. 03–19.
- **Cassini and Voyager are not on screen.** Both were researched and both
  shaped the script; neither has a number crisp enough across sources to
  show (FACTCHECK F12, F13).
