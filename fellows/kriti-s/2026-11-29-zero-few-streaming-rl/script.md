# Zero-Shot, Few-Shot, Streaming — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello, this is Liam, in for Kriti, explaining zero-shot, few-shot, and streaming reinforcement learning.

### B01 · overview (BLUF)
> They're three ways an agent adapts to something new, without full retraining.

### B02 · body — three modes
> Zero-shot uses no new examples. Few-shot uses a handful. Streaming learns continuously, step by step, from live data.

### B03 · body — zero-shot
> Zero-shot RL handles a new task or goal immediately at test time, with no task-specific training or planning. The payoff: instant deployment on new objectives.

### B04 · body — zero-shot priors
> It works because of what was learned before: representations from reward-free pre-training, like successor features or forward-backward representations.

### B05 · body — few-shot
> Few-shot RL adapts from a small number of demonstrations or interactions, combining pre-trained skills or meta-learned priors with a handful of samples.

### B06 · body — few-shot bridge
> It bridges zero-shot and full retraining: more reliable on a specific task, while keeping data needs low.

### B07 · body — streaming
> Streaming RL updates right after every step, as experience arrives. Each sample is used once, then discarded. No large replay buffer, no multi-batch updates.

### B08 · body — streaming fit
> That suits changing environments, and low-memory hardware.

### B09 · verdict
> In short: zero-shot needs no new data, few-shot needs a little, and streaming never stops learning.

### B10 · your turn handoff
> Your turn: 'My robot must handle new goals, sometimes with a few demonstrations, on low-memory hardware. Which fits: zero-shot, few-shot, or streaming RL, and why?'

### B11 · outro
> Zero-Shot, Few-Shot, Streaming. At Nik Bear Brown.
