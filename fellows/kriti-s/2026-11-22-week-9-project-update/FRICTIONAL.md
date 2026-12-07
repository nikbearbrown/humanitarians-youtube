# Frictional Log

## 2026-11-22 — Week 9 Entry (written 2026-11-23, after the week)

**Record provenance:**  Frozen-Weights Baseline Matrix and Lidar

- **Work and expectation:** Raise L1 to 90–95% on every seed, then measure how the policy holds up across layouts and team sizes, and start on the rest of the ladder. I expected lidar and mixed-layout training to extend v13 to the other layouts.
- **What I tried:**
  - Broke down v12's failures, then designed and trained v13 from scratch with a tolerance curriculum, precision reward, goal hold and value-target normalisation.
  - Checked v13 for leakage and tested it on hidden seeds.
  - Fixed spawning and two bugs, calibrated the couch mass, and ran a frozen-weights baseline over L1–L5 × N = 1–12.
  - Added lidar and trained v15 from scratch on all five layouts.
- **Where it resisted, and what I did next:**
  - *Test seeds reused for design:* the leakage check found test seeds 777–779 had shaped design decisions. I now report v13's hidden-seed score (98.1% / 93.6%) as the headline.
  - *The couch mass:* from 80 kg one agent can no longer move the couch, but at 100 kg even 2–4 scripted agents barely succeed. I kept 20 kg for now.
  - *A baseline ran without my go-ahead:* the 100 kg baseline started before the mass was decided, and only its L5 part ran because of a quoting mistake. I stopped it and set the rule that nothing runs in the background without my permission.
  - *L3 was a layout bug:* the couch started partly outside the arena, so no agent could get behind it. `corridor_inset` fixed it.
  - *v15 lost L1:* lidar and mixed layouts solved L3 (89%) but L1 fell to 11%, because the layout mix pays more for pushing fast with a swing than for steering. The next version (v16) will start from v13 and add layouts in stages.
  - *Runtime and power:* the v15 estimate was cut from 9–11 h to about 4.5 h; a false alarm about missing episodes cost a restart
- **AI and other contributions:** Claude Code did the failure breakdown, implemented v13, ran the leakage check and hidden-seed test, implemented the step 0 fixes and couch calibration, diagnosed the L3 bug and the v15 L1 failure, implemented lidar and v15, researched couch sizes and ways to combine policies. Human fellow proposed the plan to raise L1, asked for the leakage check, decided to keep 20 kg, stopped the 100 kg baseline and set the background-run rule, chose lidar, training from scratch and the layout mix for v15.
- **What I understand now:** most of v12's failures were in the last few centimetres and degrees, so a precision reward and a hold mattered more than more pushing. A score on seeds that shaped the design is not a clean test. A layout can fail for reasons that have nothing to do with the policy. And training on every layout at once can make the policy worse at the easy one if the mix rewards the wrong habit.
- **Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md §4.3](README.md#43-v13-results-same-900-episode-test-as-v12) · [README.md §4.7](README.md#47-v15-lidar-and-mixed-layout-training)
