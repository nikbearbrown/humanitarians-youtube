# Frictional Log

## 2026-11-15 — Week 8 Entry

**Record provenance:** Reflecting on Improving and Optimizing Training 

- **Work and expectation:** Understand the Milestone 2 code, then fix the failed first MAPPO run. I expected the fixes to the reward and exploration to get the policy pushing the couch on L1 within a few runs.
- **What I tried:**
  - Walked through the Milestone 2 code line by line and documented the observation, masking and sorting.
  - Approved the first-run fixes: gated contact bonus, 20 kg couch, noise floor, fewer evaluations, parallel seeds, and L1 + L2 with 2 agents.
  - Ran twelve versions (v1–v12), then compared every method on the same 900 test episodes and tested v12 with 3–12 agents.
- **Where it resisted, and what I did next:**
  - *Reward weights traded one failure for another:* v1 pushed without rotating, and v2 (rotation weight 8, wall penalty 0.6) rotated in place without moving. v3, with rotation weight 4, was the first to move and turn.
  - *Pushes cancelled out:* in v5's stalled episodes agents pushed from the side or the goal side. A positioning reward, a spawn-behind curriculum and shape-aware spawning followed.
  - *Forgetting L1 during L2:* v4 lost L1 while training L2. A warm start from v10 with 50% L1 practice (v12) kept both.
  - *The wall penalty froze the policy:* with a penalty of 0.6, v11 learned not to move the couch, so it was stopped and v12 went back to 0.05.
  - *Runtime:* a run was cut from 54 to 21 minutes with larger batches and the same data, short of the 15 minutes I asked for. v5 stretched to 9.4 hours when the Mac slept.
- **AI and other contributions:** Claude Code wrote the Milestone 2 code reference, implemented the first-run fixes and the v1–v12 changes, diagnosed the stalled episodes, built the same-test comparison, figures and team-size test, answered my questions, and wrote the results report for the team lead. Human fellow asked for the code walkthrough and its documentation, approved the changes, asked for shorter runs, skipped the v1–v9 progression figure, chose L1 + L2 for the team-size test, and edited the results report.
- **What I understand now:** most of the gain came from training longer (v10), not from reward changes; v1–v9 mostly moved one failure into another. A penalty that is too large teaches the policy to do nothing. And success at 20 kg is not yet evidence of teamwork, because one agent can move the couch alone.
- **Evidence:** [beat_sheet.json](beat_sheet.json) 
