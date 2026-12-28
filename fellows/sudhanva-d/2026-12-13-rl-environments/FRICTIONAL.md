# Frictional Log: Week 8 (Dec 7 – Dec 13, 2026)

Process log for this week's work. The week's report is [README.md](README.md).

## 2026-12-13: RL Environments, week 8

- **What I tried and expected:** Train grid PPO to 3M steps for an equal-budget comparison, find
  where value-based holders pull the wrong way, and test whether a lower discount (γ = 0.95), where
  a wasted step costs a bigger share of the value still to come, changes what VDN and QMIX learn.
- **What happened:** PPO still leads on the grid at equal steps. Value-based holders err more often
  close to the nest, which last week's action-gap reading doesn't predict. With γ = 0.95, QMIX rose by
  3.3 on the grid and 5.2 in the free world, and holders pulled home on 88–100% of steps, but PPO
  lost 0.6–0.8 in the free world.
- **What I did next:** Kept γ = 0.99 as the default and listed more seeds, a second value
  (γ = 0.97) and longer runs as the next steps.
- **Who contributed what:** Everything was done solely by me with assistance from Claude Opus 5.5
- **What I understand now:** A lower discount helps the value-based learners a lot in this task
  and hurts PPO in the free world. Why the errors are more frequent near the nest is still open.
- **Evidence:** [`6584894`](https://github.com/Nenyax-AI/team-work/commit/65848940dc746641808face5f05a312cb0ce4f8a)
  (mirror [`5390149`](https://github.com/sdevanathan96/ant-head-rl-research/commit/5390149)),
  RESULTS.md §6.4, §8.5 and §8.6.

## 2026-12-13: Videos, slides and report

- **What I tried and expected:** Make the week's two videos, slides and report from the committed
  results, with every number read from the evaluation and probe files.
- **What happened:** The checks found places where RESULTS.md overstates. "Most wrong pulls have
  30 or more steps to spare" holds for VDN (61–63%) but not QMIX (48–49%), and QMIX's late steps are
  0.41 per episode, not "at most 0.4".
- **What I did next:** Left the 30-steps claim out of the slides and videos, wrote "under half a
  step" for the late steps, and recorded the checks in [VERIFICATION.md](VERIFICATION.md).
- **Who contributed what:** I chose the action-gap topic and both titles, and approved both
  scripts. Claude Code (Claude Opus 5.5) drafted the scripts, slides and report, built the scenes
  in brutalist.art and ran the fact checks and render gates.
- **What I understand now:** A greedy policy's choice is only as stable as the gap between its best
  and second-best action values.
- **Evidence:** beat sheets in [ant-head-rl-research/](ant-head-rl-research/) and
  [action-gap/](action-gap/); [slides.html](slides.html); [VERIFICATION.md](VERIFICATION.md).
