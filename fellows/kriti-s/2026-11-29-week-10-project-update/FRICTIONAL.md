# Frictional Log

## 2026-11-29 — Week 10 Entry (written 2026-12-02, after the week)

**Record provenance:** Reflecting on v16 Warm Start from v13 with Zero-Weight Lidar Inputs, L2 Failure Diagnosis, Zero-Shot Team-Size Sweeps (N = 2–12)

- **Work and expectation:** Get the obstacle layouts (L2 wall, L4 gate, L5 corner) working while keeping L1 and L3, then test whether the 2-agent policy transfers to larger teams without retraining.
- **What I tried:**
  - Checked that each obstacle layout is solvable, and broke down v13 and v15 failures by milestone.
  - Added solid walls, longer time limits on L2 and L5, and a route-based progress reward.
  - Trained v16 from v13 with zero-weight lidar inputs and a staged layout curriculum, then diagnosed L2.
  - Ran v16 zero-shot on teams of 2–12 with a fixed 20 kg couch and with 10 kg per agent, and ran baselines on the same grid.
- **Where it resisted, and what I did next:**
  - *The walls were passable:* VMAS's soft contacts let the couch go straight through the L2 divider and pass the L4 gate turned 80° across, so the week 9 obstacle results were invalid. Solid walls fixed it, and v13 and v15 then scored 0–6% on L2, L4 and L5.
  - *The reward pointed through the wall:* straight-line progress paid for pressing the couch onto the L2 divider. The route-based reward now pays more for reaching the divider's end.
  - *L2 still lags (27%):* most failures stay against the divider, and some snag because the tilted couch needs more clearance than the route corners allow. v17 fixes are proposed, not built.
  - *A sweep setting was wrong:* the first L3 sweep batch had the corridor inset off and scored 0%, so it was rerun with the setting v16 trains with.
  - *Fixed couch mass makes larger teams easier:* with a 20 kg couch, v16 gets better as the team grows
- **AI and other contributions:** Claude Code ran the solvability check and failure breakdown, implemented solid walls, per-layout step limits, the route-based reward and the v16 configuration, diagnosed L2. Human fellow asked about time limits, route lengths and couch size, approved the v16 training launch, and owns the decision on whether the couch scales with team size.
- **What I understand now:** a result is only as good as the simulation's physics; a wall the couch can pass through makes every obstacle score meaningless. A reward measured in a straight line teaches the wrong path when the straight line goes through a wall. And zero-shot transfer to bigger teams with a fixed load partly measures extra force, not only coordination, which is why the baselines improve with team size too.
- **Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md §4.5](README.md#45-v16-training-and-results) · [README.md §4.8](README.md#48-baselines-across-team-sizes-27-nov)
