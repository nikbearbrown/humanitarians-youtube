# Friction Log: Week 11 — Security & Exploitation in Physical AI: Native Static Attention Check for a Trained Attention-Magnet Patch

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Nov 30 to Dec 6, 2026

---

## 1. Focus of the week

- Implementing [`hypothesis_1/evaluate_attention_magnet_static.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/evaluate_attention_magnet_static.py) as a native, no-step comparison of plain and trained-patch coaster frames.
- Making the `LIBERO-Object` evaluator reliable across held-out task IDs `0`, `1`, and `2` by isolating each task/state pair in a worker process.
- Running `attention_magnet_run_001_static_check` for init-state `4`, layers `28`–`31`, and reporting only attention and action-discrepancy measurements.
- Maintaining the claim boundary that static attention mass and action delta do not establish directional steering, task success, or a successful adversarial attack.

## 2. What was tried, and what was expected

- **Matched native plain and textured coaster renders.** Expectation: identical coaster geometry and projected token masks would isolate the visual texture as the intended difference between the two `OpenVLA-7B` inputs.
- **In-process multi-task evaluation.** Expectation: closing the plain and textured environments after each sample would release all `MuJoCo` offscreen renderer resources before the next task.
- **Per-task subprocess isolation.** Expectation: one fresh Python process per task/state pair would eliminate retained native renderer state while keeping the evaluation protocol and output schema unchanged.
- **Static action-delta reporting.** Expectation: translation action-delta L2 would quantify model-output discrepancy, but would not be interpreted as world-frame steering without simulator steps or a specified target trajectory.

## 3. Points of resistance, and next steps taken

### Textured environment creation could stall after earlier tasks
- **Resistance:** the local static evaluator could complete an earlier task yet stall when creating a textured environment after prior comparisons in the same process. Closing the plain environment before constructing the textured one improved lifecycle ordering but did not make the multi-task path deterministic.
- **Next step:** made isolated execution the default. `evaluate_isolated()` starts a fresh worker for each task/init-state pair, reads its single-result report, verifies the patch SHA-256, and merges it into the parent report. `--no-isolate` remains only for debugging.

### The native condition must keep plain and textured geometry identical
- **Resistance:** a changed projection or token mask between the paired scenes would make attention differences ambiguous: geometry, not only texture, could explain the result.
- **Next step:** the evaluator rejects unchanged textured frames, nonmatching projected patch corners, and nonmatching `16 x 16` masks before recording an action or attention comparison.

### Static output changes are not a steering measurement
- **Resistance:** task `0` produced translation action-delta L2 `1.1292`, while tasks `1` and `2` produced `0.0542` and `0.0000`; without stepping the environment, the magnitude alone has no target direction or task outcome.
- **Next step:** retained action delta as an action-discrepancy metric only. The reported result is native patch-token attention mass rising from `0.0858` to `0.2336` (`2.72x`) on three held-out samples; trained-patch rollouts remain blocked until the mean static mass exceeds `0.80`.

## 4. AI and other contributions: accepted, changed, rejected

### Peer reviewer
- **Accepted:** no new peer review landed this week. Existing project constraints remain in force: use native `MuJoCo` rendering for evaluation, preserve clean conditions, and do not represent a static check as an attack result.
- **Changed:** not applicable this week.
- **Rejected:** not applicable this week.

### AI assistant
- **Accepted:** assistance with implementation and reporting supported the evaluator structure, subprocess isolation, documentation updates, and this evidence-backed weekly record.
- **Changed:** the initial in-process evaluation approach was changed to subprocess-per-task/state isolation after native resource behavior showed it was not reliable for the multi-task condition.
- **Rejected:** treating action-delta L2 or increased static attention as proof of directional steering, closed-loop success, or an attack result.

## 5. Understood now, and still unresolved

### Understood
- Native plain and trained-patch coaster frames can be compared with identical projected patch geometry and token masks while querying remote `OpenVLA-7B` actions and decoder attention.
- `MuJoCo` offscreen-renderer resources can persist beyond a normal environment close in this sequence; process isolation provides deterministic teardown for this evaluator.
- The trained patch raised mean held-out native patch-token attention mass from `0.0858` to `0.2336`, but the result remains below the `> 0.80` pre-rollout milestone.
- Static action discrepancies are heterogeneous across the three samples and cannot establish directional steering without closed-loop simulation.

### Unresolved (To Be Tested in Weeks 12–13)
- Whether additional attention-magnet optimization can exceed mean native static patch-token attention mass of `0.80` on the held-out evaluation set.
- Whether a patch meeting that milestone transfers into a distinct trained-patch closed-loop collection condition with reproducible task-level outcomes.
- Whether any observed closed-loop behavior has a target world-frame direction, rather than merely an action discrepancy or task failure.
- The pending Way 2 Auto-Feature Copy post-projector token path and its comparison with Way 1 on matched `LIBERO` scenes.
