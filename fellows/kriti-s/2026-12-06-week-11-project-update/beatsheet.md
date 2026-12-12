# Carry the Couch, Week Eleven — Beat Sheet

**Slug:** `claude-liam-couch-week-eleven` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:55 (115.2s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 6.8s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, sharing the week eleven update on the Carry the Couch project. |
| B01 | overview (BLUF) | 0:07 | 8.6s | BrutalistHesitantWriter |  | Week eleven moved Milestone three toward completion with a 3D demo, and researched how to deploy the project. |
| B02 | body — milestone 4 goal | 0:15 | 8.4s | UpdCompare |  | Milestone four also changed its goal: instead of a skill file, it now builds production infrastructure for the simulator. |
| B03 | body — 3D demo | 0:24 | 11.9s | UpdFlow |  | A public, interactive 3D demo now replays real version-sixteen episodes on all five layouts, with two to twelve robots, beside the results, and it was presented at this week's meeting. |
| B04 | body — role analysis | 0:36 | 8.9s | UpdScorecard |  | Do the robots settle into fixed roles? No. They switch about eight times every ten seconds, no more consistently than shuffled teams. |
| B05 | body — interchangeable pushers | 0:45 | 9.1s | UpdCompare |  | So version sixteen's robots are interchangeable pushers, not specialists, which is why the same weights work for two to twelve robots. |
| B06 | body — deployment research: cost | 0:54 | 12.9s | UpdScorecard |  | The deployment research started with where the cost is. The policy is tiny, but the physics takes about a minute per hundred episodes with twelve robots. So the service runs whole simulations, not single actions. |
| B07 | body — deployment research: design | 1:07 | 14.7s | UpdHub |  | Comparing options, plus brainstorming with three other AI assistants, led to one design: Ray on Kubernetes through KubeRay runs each job, plain PyTorch stays, and frames stream live over WebSockets, privately and at minimum cost. |
| B08 | body — simulation core | 1:21 | 10.6s | UpdBars |  | The first piece is built: a simulation core with checked weights, and a speed test. With twelve robots, every layout runs at real time or faster, except the corner. |
| B09 | verdict | 1:32 | 8.5s | PiVerdict |  | Week eleven: a live 3D demo, robots that work as a team of equals, and the first piece of a production service. |
| B10 | your turn handoff | 1:40 | 10.4s | ClaudeComposerAsk |  | Your turn: 'My trained policy works in simulation. How do I serve the simulation itself to many users, with live replays, without costs running away?' |
| B11 | outro | 1:51 | 4.5s | ClaudeTitleOutro |  | Carry the Couch, Week Eleven. At Nik Bear Brown. |
