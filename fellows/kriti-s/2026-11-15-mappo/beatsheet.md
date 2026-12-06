# MAPPO, Explained — Beat Sheet

**Slug:** `claude-liam-mappo` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 2:01 (121.3s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 10.0s | ClaudeComposerAsk |  | Hello, this is Liam, in for Kriti, explaining MAPPO, from the paper The Surprising Effectiveness of PPO in Cooperative, Multi-Agent Games. |
| B01 | overview (BLUF) | 0:10 | 9.0s | BrutalistHesitantWriter |  | The paper's surprise: plain PPO, with a few careful choices, works remarkably well for cooperative teams. |
| B02 | body — CTDE | 0:19 | 12.7s | UpdFlow |  | MAPPO uses centralized training with decentralized execution. Each agent acts on its own local observation, while a centralized critic sees global information, but only during training. |
| B03 | body — shared params, IPPO | 0:32 | 10.1s | UpdCompare |  | Agents that are alike share one policy network and one critic. Swap the centralized critic for a local one, and you get IPPO, which was surprisingly strong too. |
| B04 | body — 1 value normalization | 0:42 | 10.7s | UpdFlow |  | The paper names key implementation factors. One: normalize the value targets with running statistics, PopArt-style. It consistently helped, and rarely hurt. |
| B05 | body — 2 critic input | 0:52 | 11.8s | UpdCompare |  | Two: give the critic an agent-specific global state: the global state, plus that agent's own features. Concatenating every agent's observation is too high-dimensional, and works worse. |
| B06 | body — 3 data reuse | 1:04 | 12.6s | UpdChecklist |  | Three: limit data reuse. Few epochs, about fifteen on easy tasks and five to ten on hard ones, and few minibatches, often just one. Other agents keep changing, so old data goes stale fast. |
| B07 | body — 4 PPO clip | 1:17 | 7.8s | UpdScorecard |  | Four: keep the PPO clip at point two or below, so updates stay conservative while every agent changes at once. |
| B08 | body — death masking | 1:25 | 11.8s | UpdFlow |  | The paper also covers death masking: when an agent drops out mid-episode, the critic gets zeros plus that agent's ID. It matters in StarCraft, but not where agents never leave. |
| B09 | verdict | 1:36 | 10.2s | PiVerdict |  | MAPPO, in short: a centralized critic, a shared policy, and four careful choices, led by value normalization and limited data reuse. |
| B10 | your turn handoff | 1:47 | 10.8s | ClaudeComposerAsk |  | Your turn: 'I'm training MAPPO on a cooperative task. Here are my epochs, minibatches, clip, and critic inputs. Check them against the MAPPO paper's recommendations.' |
| B11 | outro | 1:57 | 4.0s | ClaudeTitleOutro |  | MAPPO, Explained. At Nik Bear Brown. |
