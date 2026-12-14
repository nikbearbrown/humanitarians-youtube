# MAPPO, Explained — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello, this is Liam, in for Kriti, explaining MAPPO, from the paper The Surprising Effectiveness of PPO in Cooperative, Multi-Agent Games.

### B01 · overview (BLUF)
> The paper's surprise: plain PPO, with a few careful choices, works remarkably well for cooperative teams.

### B02 · body — CTDE
> MAPPO uses centralized training with decentralized execution. Each agent acts on its own local observation, while a centralized critic sees global information, but only during training.

### B03 · body — shared params, IPPO
> Agents that are alike share one policy network and one critic. Swap the centralized critic for a local one, and you get IPPO, which was surprisingly strong too.

### B04 · body — 1 value normalization
> The paper names key implementation factors. One: normalize the value targets with running statistics, PopArt-style. It consistently helped, and rarely hurt.

### B05 · body — 2 critic input
> Two: give the critic an agent-specific global state: the global state, plus that agent's own features. Concatenating every agent's observation is too high-dimensional, and works worse.

### B06 · body — 3 data reuse
> Three: limit data reuse. Few epochs, about fifteen on easy tasks and five to ten on hard ones, and few minibatches, often just one. Other agents keep changing, so old data goes stale fast.

### B07 · body — 4 PPO clip
> Four: keep the PPO clip at point two or below, so updates stay conservative while every agent changes at once.

### B08 · body — death masking
> The paper also covers death masking: when an agent drops out mid-episode, the critic gets zeros plus that agent's ID. It matters in StarCraft, but not where agents never leave.

### B09 · verdict
> MAPPO, in short: a centralized critic, a shared policy, and four careful choices, led by value normalization and limited data reuse.

### B10 · your turn handoff
> Your turn: 'I'm training MAPPO on a cooperative task. Here are my epochs, minibatches, clip, and critic inputs. Check them against the MAPPO paper's recommendations.'

### B11 · outro
> MAPPO, Explained. At Nik Bear Brown.
