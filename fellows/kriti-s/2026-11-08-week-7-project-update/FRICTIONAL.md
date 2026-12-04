# Frictional Log

## 2026-11-08 — Week 7 Entry 

**Record provenance:**  Reflecting on the initial environment of Milestone 2

- **Work and expectation:** Start Milestone 2 of Carry the Couch: build the layout ladder and baselines, then the shared-policy MAPPO pipeline, and run the full curriculum. I expected the policy to learn to push the couch on level 1 and make at least some progress up the ladder.
- **What I tried:**
  - Built layouts L1–L5 with solid walls, a heuristic baseline and a privileged scripted controller.
  - Reviewed the Milestone 2 plan against the project plan and chose MAPPO with an IPPO comparison.
  - Built the MAPPO stack (shared Deep Sets actor, team critic, buffer, collector, evaluator, curriculum) and ran `mappo_ladder_s0`.
- **Where it resisted, and what I did next:**
  - *Reward hacking:* the first run learned to hug the couch for the contact bonus without moving it. The run configuration cut the contact bonus from 0.05 to 0.005 and raised the progress and alignment weights, and training restarted.
  - *Every curriculum phase missed its threshold:* final success was 0–4% on L1 and 0% on L2–L5. The policy touched the couch 91% of the time but pushed nearly perpendicular to the goal (cosine 0.05), and exploration noise collapsed from 0.6 to 0.18.
  - *Runtime:* the run took 8.7 hours, mostly simulation in small batches plus evaluation, with no early stop after L1 failed. I decided to let it keep running rather than stop and simplify L1.
- **AI and other contributions:** Claude Code wrote the implementation (layout ladder, baselines, MAPPO stack), recommended MAPPO with an IPPO comparison, diagnosed the failed run and the runtime, compiled the 12-beat sheet, and executed the review cut build. Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow reviewed the Milestone 2 plan against the project plan and chose MAPPO with an IPPO comparison, questioned epochs, value normalization, evaluation inputs and death masking, decided to keep `mappo_ladder_s0` running after L1 failed, revised beats B01 and B09, requested the concepts-studied beat, and chose to leave the baseline caveat out of the narration.
- **What I understand now:** a dense contact bonus gives agents a cheap way to collect reward without doing the task, and the policy finds it; what the policy learns shows what the reward actually pays for. A curriculum that advances on a missed threshold hides failure unless the miss is recorded.
- **Evidence:** [beat_sheet.json](beat_sheet.json)
