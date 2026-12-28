# Carry the Couch, Week Twelve — Beat Sheet

**Slug:** `claude-liam-couch-week-twelve` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:40 (100.2s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 6.7s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, sharing the week twelve update on the Carry the Couch project. |
| B01 | overview (BLUF) | 0:07 | 8.0s | BrutalistHesitantWriter |  | Week twelve completed Phase one of the production service: the whole system now starts with one command. |
| B02 | body — job path | 0:15 | 10.6s | UpdPhases |  | Here is the path of one job. The API accepts it, PostgreSQL queues it, a dispatcher hands it to a Ray actor, and live frames stream back through Valkey. |
| B03 | body — job states | 0:25 | 9.7s | UpdFlow |  | A job counts as running only when the simulation confirms it has started. If that signal is lost, the job is marked failed, not succeeded. |
| B04 | body — failure recovery | 0:35 | 8.1s | UpdChecklist |  | Then we broke it on purpose. With the dispatcher killed, and then a Ray actor killed, the job was picked up again as attempt two. |
| B05 | body — queue bugs | 0:43 | 9.7s | UpdFlow |  | Testing also exposed two queue bugs, both now fixed: retried jobs could expire too early, and running jobs could still show an old error. |
| B06 | body — web page | 0:53 | 9.1s | UpdFlow |  | A new web page lets you pick the layout, team size and episodes, watch the robots live in 3D, and see the success rate at the end. |
| B07 | body — containers, final check | 1:02 | 8.9s | UpdHub |  | Six containers run it all. In the final check, one run played live in the browser while five more were submitted, and all six succeeded. |
| B08 | body — results | 1:11 | 9.5s | UpdBars |  | Across thirty-four saved runs, the robots reached the goal in three hundred eighty-three of three hundred ninety-three episodes: ninety-seven percent. |
| B09 | verdict | 1:20 | 7.9s | PiVerdict |  | Week twelve: one command starts the service, interrupted jobs recover, and you can watch the robots live. |
| B10 | your turn handoff | 1:28 | 7.6s | ClaudeComposerAsk |  | Your turn: 'My job queue works on my laptop. What should I break on purpose before I move it to Kubernetes?' |
| B11 | outro | 1:36 | 4.4s | ClaudeTitleOutro |  | Carry the Couch, Week Twelve. At Nik Bear Brown. |
