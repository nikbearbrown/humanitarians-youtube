# STATUS — Ep. 19, *galactic-archaeology*

**DELIVERED.** Both masters built, verified by reading frames, and sitting in
the reel folder. Per house rule, **nothing is published.**

---

## Deliverables

| file | spec | size |
|---|---|---|
| `mp4/claude-for-astronomy_OmMali_27_11_2026.mp4` | **3840×2160**, 24 fps, 3562 frames, 148.42 s | 17.9 MB |
| `short/mp4/claude-for-astronomy_OmMali_27_11_2026.mp4` | **2160×3840**, 24 fps, 3562 frames, 148.42 s | 19.9 MB |

Runtime **2:28.4**, well under the 3:00 ceiling. The master duration equals
the summed narration exactly — the audio is the master clock.

The date is the **Friday of the build week**: built Saturday 2026-11-28, so
the tag is `27_11_2026`. Both cuts carry the same filename; the 9:16 lives in
`short/`.

The 9:16 is a real portrait build, not a crop: `scenes.py` restacks at
2160×3840 and the Remotion beats use their `*916` compositions.

`mp4/galactic-archaeology.mp4` and `short/mp4/galactic-archaeology-9x16.mp4` are the
pipeline's own outputs and will be overwritten by any recompile. The dated
files are copies and are the deliverables.

---

## Pipeline

| stage | result |
|---|---|
| Topic | `ideas.md` Astronomy #19, "Galactic archaeology with Gaia" |
| Facts | 9 claims traced in FACTCHECK; 7 corrections logged in SOURCES |
| Plates | 5 generated, **9 assertions** pass or nothing is written |
| GATE P | **signed** (Om Mali, 11/27/2026, on the human's written instruction) |
| Audio | Kokoro `af_bella`, 14 beats, 148.42 s measured |
| Pacing | RT 1.550 / HOLD 0.125–0.653; **no `RT_PORTRAIT` needed** |
| GATE A | **10/10 clean** |
| GATE W | **10/10 clean** |
| GATE B | **20/20 clean**, `--curve-strict`, both aspects |
| Remotion | 4 + 4 beats, props audited against all three zod schemas, 0 unknown |
| compile | **14/14 slots** both cuts, no slates |
| GATE V | **0 BLOCKER, 0 MAJOR — clean on both cuts** |
| Frames | read at native 4K in both aspects; **6 defects found and fixed** |
| **Spend** | **$0.00** |

---

## The episode

**Title:** *Change What You Plot.* · **Ep. 19** · playlist *AI in Astronomy &
Space Science* · register Pragmatist · audience STUDENTS.

The spine is *when to use AI and when not to*. Ep. 18 answered "automate the
measurement, not the calibration". This one answers a different question:
**the algorithm finds groups in whatever space you hand it, and choosing the
space is the work.**

Stars from a galaxy the Milky Way swallowed are scattered across the whole
sky — 86% of sky cells in the toy, and the real debris "covers nearly the
entire sky". In position they are indistinguishable from the smooth halo. But
in a spherically symmetric potential, energy and angular momentum are
*exactly* conserved: the orbit forgets where the star is and remembers what it
arrived on. Replot those and the galaxy is one tight knot.

The load-bearing beat is B07: **one clustering algorithm, one distance cut,
the same stars, two coordinate spaces.** Integrals of motion recover 99% of
the satellite at 90% purity. Position recovers 33% at 28%.

And the falsification ships as B09: a significant clump is not a history. The
Hercules stream is a real, significant clump in velocity space whose leading
explanations are all resonances with our own Galactic bar — no swallowed
galaxy anywhere in them, and the origin still contested.

---

## Four honest notes

1. **The satellite and halo are synthetic.** They exist so "you cannot tell
   them apart" and "now you can" are *visible*. The only quantitative claims
   are the clustering scores (C4–C6) and the sky coverage (C3).
2. **Conservation here is exact by construction**, not demonstrated by
   integration — the stars are built from their (E, L). The rosette in
   `orbit.png` is integrated only to draw it. The real Milky Way is not
   spherical, so these quantities are only approximately conserved there, and
   B09 is about one consequence of that.
3. **The toy was rebuilt once for physics reasons.** A shared-plane stream
   covered 29% of the sky and would have made B04 teach the opposite of
   itself. Rebuilt as a radial merger after the "Gaia Sausage" result.
4. **Nothing here touches chemistry.** `ideas.md` fences Ep. 19 off from
   Ep. 14's spectra and composition. Real cluster confirmation leans heavily
   on metallicities; this episode does not go there, and its falsification
   beat was chosen to be purely dynamical for that reason.

---

## Not done, deliberately

- **Not published.** No publishing machinery exists here and none was sought.
- **`ideas.md` not edited.** Eps. 16–18 are still marked `idea` in that
  backlog; this build did not touch the file, matching prior episodes.
- **The collection README not regenerated.** It is a generated inventory and
  is already stale for Eps. 03–18.
