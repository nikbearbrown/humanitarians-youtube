# Zero-Shot, Few-Shot, Streaming — Beat Sheet

**Slug:** `claude-liam-zero-few-streaming-rl` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:42 (101.6s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 7.5s | ClaudeComposerAsk |  | Hello, this is Liam, in for Kriti, explaining zero-shot, few-shot, and streaming reinforcement learning. |
| B01 | overview (BLUF) | 0:08 | 6.7s | BrutalistHesitantWriter |  | They're three ways an agent adapts to something new, without full retraining. |
| B02 | body — three modes | 0:14 | 8.9s | UpdConceptGrid |  | Zero-shot uses no new examples. Few-shot uses a handful. Streaming learns continuously, step by step, from live data. |
| B03 | body — zero-shot | 0:23 | 11.4s | UpdFlow |  | Zero-shot RL handles a new task or goal immediately at test time, with no task-specific training or planning. The payoff: instant deployment on new objectives. |
| B04 | body — zero-shot priors | 0:35 | 9.9s | UpdChecklist |  | It works because of what was learned before: representations from reward-free pre-training, like successor features or forward-backward representations. |
| B05 | body — few-shot | 0:45 | 10.1s | UpdFlow |  | Few-shot RL adapts from a small number of demonstrations or interactions, combining pre-trained skills or meta-learned priors with a handful of samples. |
| B06 | body — few-shot bridge | 0:55 | 7.6s | UpdPhases |  | It bridges zero-shot and full retraining: more reliable on a specific task, while keeping data needs low. |
| B07 | body — streaming | 1:02 | 11.1s | UpdFlow |  | Streaming RL updates right after every step, as experience arrives. Each sample is used once, then discarded. No large replay buffer, no multi-batch updates. |
| B08 | body — streaming fit | 1:13 | 4.8s | UpdCompare |  | That suits changing environments, and low-memory hardware. |
| B09 | verdict | 1:18 | 7.5s | PiVerdict |  | In short: zero-shot needs no new data, few-shot needs a little, and streaming never stops learning. |
| B10 | your turn handoff | 1:26 | 11.2s | ClaudeComposerAsk |  | Your turn: 'My robot must handle new goals, sometimes with a few demonstrations, on low-memory hardware. Which fits: zero-shot, few-shot, or streaming RL, and why?' |
| B11 | outro | 1:37 | 4.7s | ClaudeTitleOutro |  | Zero-Shot, Few-Shot, Streaming. At Nik Bear Brown. |
