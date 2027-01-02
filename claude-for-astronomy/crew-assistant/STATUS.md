# STATUS — Ep. 24, *Bring It Aboard.*

**BUILT AND VERIFIED.** Nothing published.

| | |
|---|---|
| Reel | `crew-assistant` |
| Title | *Bring It Aboard.* |
| Series | Claude for Astronomy — **Ep. 24** (ideas.md Astronomy #24) |
| Channel | @HumanitariansAI · register Plain · audience Students |
| Runtime | **168.08 s — 2:48.1** (audio measured 167.86 s) |
| 16:9 | `mp4/claude-for-astronomy_OmMali_01_01_2027.mp4` — **3840×2160**, 24 fps |
| 9:16 | `short/mp4/claude-for-astronomy_OmMali_01_01_2027.mp4` — **2160×3840**, 24 fps |
| Beats | 14 / 14 filled, no slates, in both cuts |
| Voice | Kokoro `af_bella` (series continuity — deviation recorded); "CIMON" pronounced via lexicon |
| Cost | **$0.00** — Fellow Tier, everything local |

## Gates

GATE P signed · L clean · **A 10/10** · **W 10/10** · **B 20/20** strict, both
aspects · F passes in the reel root and in `short/` · **V 0 BLOCKER / 0 MAJOR
on both 4K masters** · Remotion props **0 unknown** · `check_crew.py`
**10/10 claims assert**.

**GATE T not run** — recorded in `CHECKS-REPORT.md`, not claimed as passed.

## The numbers, all computed here (`assets/crewq.py`)

Assumed: 20 questions a day, 9 in 10 of them lookups, 15 s per assistant
answer, 5 min for the ground to think. Round-trip light: **0.48 s** to the
station (via a relay in geostationary orbit), **2.56 s** to the Moon, **6.1 to
44.6 min** to Mars. At the station a brain on Earth costs **9 seconds a day**
over one aboard (14.7 vs 14.5 min). At Mars's farthest: ask the ground
**16.5 h**, brain on Earth **15.1 h**, brain aboard **1.7 h**. Of what is left,
the two judgment calls are **96%**; a 10× faster assistant saves **4 min**.
The floor is the share that is not lookups — **10%**. Across 100 assumption
sets a brain aboard always saves at least 59% at Mars and a brain on Earth at
most 24%.

## Open, and stated rather than hidden

- Remotion is at 4.0.535; 4.0.550 is current (REMOTION VERSION LAW). Upgrading
  the shared toolkit would oblige re-rendering every shipped reel — flagged.
- The `*916` compositions have no `calculateMetadata`, so portrait Remotion
  beats render at a fixed default length and are trimmed to the beat.
- No IBM, Airbus, DLR, NASA or Lockheed Martin logo exists in `icons/logos/`,
  so no beat refers to those companies visually (LOGO LAW respected by
  naming them only in narration and SOURCES.md).
