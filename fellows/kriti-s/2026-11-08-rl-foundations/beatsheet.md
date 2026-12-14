# RL Foundations, Explained — Beat Sheet

**Slug:** `claude-liam-rl-foundations` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:59 (118.6s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 6.6s | ClaudeComposerAsk |  | Hello, this is Liam, in for Kriti, explaining the foundations of reinforcement learning. |
| B01 | overview (BLUF) | 0:07 | 6.2s | BrutalistHesitantWriter |  | Reinforcement learning is learning from rewards, by trial and error. |
| B02 | body — the loop | 0:13 | 9.7s | UpdFlow |  | An agent sees the state of its environment, takes an action, and gets back a reward and a new state. Its rule for choosing actions is the policy. |
| B03 | body — return and discount | 0:23 | 9.7s | UpdScorecard |  | One run of states and actions is a trajectory. Its rewards add up to the return, and a discount factor, gamma, makes later rewards count for less. |
| B04 | body — three definitions | 0:32 | 13.0s | UpdChecklist |  | Three definitions to remember. A trajectory is what happened during the agent's run. The expected return is how much reward it expects on average. And the optimal policy is the strategy that maximizes it. |
| B05 | body — horizons | 0:45 | 11.1s | UpdCompare |  | With an infinite horizon, rewards are discounted forever. With a finite horizon, a state's value also depends on the time left, because when time's up, rewards stop. |
| B06 | body — value functions | 0:56 | 9.7s | UpdConceptGrid |  | Value functions say what's ahead. V of s: the expected return from a state. Q of s, a: the expected return after first taking action a. |
| B07 | body — Bellman | 1:06 | 14.2s | TypesetMath |  | The Bellman equation says a state's value depends on two things: the reward you get now, and how valuable the next state is. A robot moves from A to B, earns five; B is worth twenty; gamma is point nine. So A is worth twenty-three. |
| B08 | body — Gaussian policy | 1:20 | 12.8s | UpdFlow |  | For continuous actions, an MLP maps the state to a mean and a standard deviation. That Gaussian is the policy: actions are sampled from it, and the log-likelihood says how probable each action was. |
| B09 | verdict | 1:33 | 9.9s | PiVerdict |  | The foundations: maximize discounted return, use value functions and Bellman to judge states, and let a Gaussian policy pick actions. |
| B10 | your turn handoff | 1:43 | 10.8s | ClaudeComposerAsk |  | Your turn: 'Give me a tiny grid world and walk me through the Bellman equation by hand, then quiz me on V and Q.' One worked example teaches more than ten definitions. |
| B11 | outro | 1:54 | 4.8s | ClaudeTitleOutro |  | RL Foundations, Explained. At Nik Bear Brown. |
