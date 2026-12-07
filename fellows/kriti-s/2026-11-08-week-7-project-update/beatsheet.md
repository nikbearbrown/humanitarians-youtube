# Carry the Couch, Week Seven — Beat Sheet

**Slug:** `claude-liam-couch-week-seven` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 2:06 (126.1s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 6.8s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, sharing the week seven update on the Carry the Couch project. |
| B01 | overview (BLUF) | 0:07 | 5.2s | BrutalistHesitantWriter |  | Week seven started MAPPO training. |
| B02 | body — concepts studied | 0:12 | 20.1s | UpdConceptGrid |  | Alongside the build, Kriti studied the theory: reinforcement learning foundations like returns, value functions, and Bellman equations; how a neural network becomes a Gaussian policy; policy gradients with baselines and advantages; and MAPPO, from centralized training with decentralized execution to PPO clipping and non-stationarity. |
| B03 | body — layout ladder | 0:32 | 11.0s | UpdPhases |  | First, a layout ladder of five levels: an open floor, a dividing wall, a narrow corridor, a gate narrower than the couch, so it has to rotate to fit, and an L-shaped turn. |
| B04 | body — walls and baselines | 0:43 | 11.8s | UpdChecklist |  | Walls became solid obstacles, with a collision penalty. A heuristic baseline pushes from behind the couch, and a scripted controller reaches eighty-eight to ninety-eight percent on level one. |
| B05 | body — MAPPO | 0:55 | 10.8s | UpdFlow |  | The learner is MAPPO. Every agent shares one Deep Sets policy that acts on its own local view, while a team critic sees the global state, but only during training. |
| B06 | body — training code | 1:06 | 8.8s | UpdConceptGrid |  | The training code is new: a rollout buffer, a collector, an evaluator, and a curriculum across the levels. Forty-six tests pass. |
| B07 | body — reward hacking | 1:14 | 9.5s | UpdFlow |  | The first run found a loophole: hug the couch to collect the contact bonus, without moving it. Reward overrides closed it, and training restarted. |
| B08 | body — training run and result | 1:24 | 15.6s | UpdCompare |  | The full run took eight point seven hours: seventy million agent steps, over nineteen hundred iterations. Every curriculum phase missed its target: zero to four percent success on level one, and zero beyond it. The policy held the couch, but pushed sideways. |
| B09 | verdict | 1:40 | 8.7s | PiVerdict |  | Week seven: the training pipeline runs end to end, but the policy doesn't push yet. Next: make fixes, and faster runs. |
| B10 | your turn handoff | 1:48 | 13.4s | ClaudeComposerAsk |  | Your turn: 'My RL agents found a way to collect reward without doing the task. How do I find the loophole, and redesign the reward without opening a new one?' Reward hacking tells you what you actually rewarded. |
| B11 | outro | 2:02 | 4.4s | ClaudeTitleOutro |  | Carry the Couch, Week Seven. At Nik Bear Brown. |
