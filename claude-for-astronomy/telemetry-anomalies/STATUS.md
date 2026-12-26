# STATUS — Ep. 21, *telemetry-anomalies*

**DELIVERED.** Both masters built, verified by reading frames, and sitting in
the reel folder. Per house rule, **nothing is published.**

---

## Deliverables

| file | spec | size |
|---|---|---|
| `mp4/claude-for-astronomy_OmMali_11_12_2026.mp4` | **3840×2160**, 24 fps, 3330 frames, 138.75 s | 16.4 MB |
| `short/mp4/claude-for-astronomy_OmMali_11_12_2026.mp4` | **2160×3840**, 24 fps, 3330 frames, 138.75 s | 17.0 MB |

Runtime **2:18.8**, well under the 3:00 ceiling.

The date is the **Friday of the build week**: built Thursday 2026-12-10, so
the tag is `11_12_2026`.

The 9:16 is a real portrait build, not a crop: `scenes.py` restacks at
2160×3840 and the Remotion beats use their `*916` compositions.

> **Rebuilding:** `compile.py` now writes to `<toolkit>/renders/` and
> `--height` **defaults to 720**. Pass `--height 2160` (16:9) and
> `--height 3840` (9:16), then copy the dated files here. Run Python with
> `-X utf8` **and** `export PYTHONUTF8=1` — `-I` disables the latter and the
> cp1252 bugs come straight back.

---

## Pipeline

| stage | result |
|---|---|
| Topic | `ideas.md` Astronomy #21, "Spacecraft that diagnose themselves" |
| Facts | 11 claims traced in FACTCHECK; 12 corrections logged in SOURCES |
| Statistics | `assets/telemetry.py` — exact normal tail, closed-form false-alarm counts |
| Plates | 5 generated, **9 assertions** pass or nothing is written |
| GATE P | **signed** (Om Mali, 11/12/2026) |
| Audio | Kokoro `af_bella`, 14 beats, 138.55 s measured |
| Pacing | RT 1.550 / HOLD 0.106–0.747; **no `RT_PORTRAIT` needed** |
| GATE L | **clean** |
| GATE A | **10/10 clean** |
| GATE W | **10/10 clean** |
| GATE B | **20/20 clean**, `--curve-strict`, both aspects |
| GATE F | passes once `short/` carries the paperwork too |
| Remotion | 4 + 4 beats, props audited against all four zod schemas, 0 unknown |
| compile | **14/14 slots** both cuts, no slates |
| GATE V | **0 BLOCKER, 0 MAJOR — clean on both 4K masters** |
| GATE T | **NOT RUN — `scripts/type_check.py` is not in this tree** |
| Frames | read at native 4K in both aspects; **11 defects found and fixed** |
| **Spend** | **$0.00** |

---

## The episode

**Title:** *Ask It Five Times.* · **Ep. 21** · playlist *AI in Astronomy &
Space Science* · register Plain · audience STUDENTS.

A spacecraft watching itself is a good use of a model — and then the
arithmetic arrives. 2,500 housekeeping channels sampled every ten seconds is
**21.6 million readings a day**, which is 21.6 million chances to be wrong. A
three-sigma alarm fires **58,316 times a day on noise alone**: one useful
alarm in 58,317.

The instinct is to make the detector better. The fix is not a model at all.
Keep three sigma and require **five samples in a row** — the per-sample rate
enters as an *exponent*, so false alarms fall to **one every 884 years**. And
because a real drift keeps drifting, that rule is also **67 minutes faster**
than a six-sigma threshold while being **13,757× quieter**. Better on both
axes at once, from the same data and the same detector.

Then B09, computed by the same code rather than cited: on a fault that
arrives **all at once**, the winning rule is **10 seconds late**, and the
ordering reverses. Which rule is right depends on how fast that particular
failure destroys the hardware — and that number is not in the telemetry.

---

## Five honest notes

1. **The spacecraft is stipulated.** 2,500 channels at 0.1 Hz sits inside the
   real range but describes no specific mission. Every number scales linearly
   with it, and B05's on-screen citation says so.
2. **"One real fault a day" is generous to the detector.** Real faults are far
   rarer, which makes precision *worse*. The episode takes the number most
   favourable to the thing it is criticising, and it still loses.
3. **The independence assumption is disclosed with its direction.** `α^m`
   assumes consecutive residuals are independent; real telemetry is
   autocorrelated, so the true collapse is **smaller** than 13,757×.
4. **The 67 minutes is one realisation of one seeded channel.** What is robust
   is the *sign* — five-in-a-row fires when the drift reaches ~3σ, necessarily
   before it reaches 6σ. The minutes would move with the drift rate.
5. **The series voice was kept against current doctrine.** `ai-explainer`'s
   channels table now gives `claude-hai` the voice `am_onyx`; Eps. 06–20 used
   `af_bella`. Changing narrator mid-series is an editorial harm the doctrine
   change did not intend, so `af_bella` is kept and the deviation is logged in
   the beat sheet, `PEDAGOGY.md` and `SOURCES.md`. **Flagged to the user.**

---

## Not done, deliberately

- **Not published.** No publishing machinery was used; `renders/` holds the
  pipeline's own copies and the dated files here are the deliverables.
- **`ideas.md` not edited.** Eps. 16–20 are still marked `idea` there; this
  build did not touch the file, matching every prior episode.
- **No git operations in this repo.** Analysis and files only.
- **GATE T not run** — the checker is absent from the toolkit. Recorded, not
  reported as passed.
