# FACTCHECK: Compare at the Same Cost

Source of truth: rl-autoscaler @ aea2690 (aea2690ae66737c70a72b922e1cd909b2ecdd5d0, main, clean checkout, 2026-12-13,
"Score every agent version against HPA at the same cost, per app; remove unused code and data"). The earlier scoring
and its reported results are read from its parent c1b4565 (2026-12-06) with `git show`. `evidence/make_evidence.py`
asserts HEAD, the clean tree and the parent, imports `scripts/evaluate.py` (TARGETS, hpa_eval, change, point, iqm,
rule_late_at, load_runs), runs HPA at all 76 targets on the Huawei 2023 validation apps at boot delays 0, 3 and 6
minutes (228 runs, training days only), recomputes every number below, and stops on any difference from the values
the narration was written for. `evidence/evidence.json` keeps the SHA-256 of all 43 input files; keys below refer to
it. The repo's `git status` is empty before and after the run (asserted). Cross-check: an independent earlier
computation of the same chart (scratch `graphdata.json`) agrees within 0.07 servers or late-request points and
0.00005 score points (`crosscheck`). `pytest -q` at aea2690: 30 passed (`evidence/pytest_stdout.txt`). Validation
data only: no test set was opened or scored. Checked 2026-12-13.

| Claim (beat) | Verdict | Evidence key / derivation |
|---|---|---|
| Narration is an AI voice; the project is Laksh D.'s, built with help from Claude Code (B00) | ✓ | Kokoro af_bella; metadata.ai_disclosure |
| Composer results: baseline at 76 targets, 20% to 95%; scored app by app, median over apps; 15 runs, mean of the middle half (B00) | ✓ | `scripts/evaluate.py` TARGETS line, the per-app median docstring and `iqm` (asserted strings, `code_facts`) |
| Every autoscaler trades servers for late requests; more servers buy fewer late requests (B01, B02, B08) | ✓ on the example app | `example.tradeoff_monotone`: across all 76 targets on pri-100, every higher target runs fewer servers and leaves at least as many requests late (asserted) |
| An RL agent sets the target of the Kubernetes Horizontal Pod Autoscaler (HPA) each minute (B02) | ✓ | `src/rl_autoscaler/train.py` Headroom: "The Kubernetes rule (HPA) at the target utilization the agent picks each minute" |
| One Huawei Cloud 2023 validation app, pri-100; servers boot in 3 minutes (B02) | ✓ | `example.app`, `example.dataset` = huawei2023_private (validation app, from the data metadata); `example.boot` = 3 (`env.py`: boot_delay is minutes before a new server serves traffic) |
| HPA at 70%: 16.9 servers, 5.4% late; at 50%: 22.9 servers, 2.5% late (B02) | ✓ | `example.hpa_points` 0.7 = [16.877, 5.3871], 0.5 = [22.8732, 2.5158] |
| Servers on the x axis = average servers billed over a scored day (B02 to B05) | ✓ with note | cost per day is server-minutes per day (`env.py` server_cost per server-minute, booting servers billed too); / 1440 minutes = average servers. The axis says "servers running (average)"; booting servers are included in the count |
| 76 targets, 20% to 95%, draw HPA's curve (B02) | ✓ | `example.targets` = [76, 0.2, 0.95]; `example.curve` |
| Read HPA's late requests at the agent's own cost; score = difference in percent, below 0 beats HPA (B03) | ✓ | `evaluate.change`: 100 x (late / HPA's late at the same cost - 1), HPA's late read on the straight line between the two nearest targets (`rule_late_at`); `clearest.bracket_76` = [0.52, 0.53] |
| This agent: 2.41% late, HPA 2.75% at the same cost, score -12.3% (B03) | ✓ | `clearest.late` 2.4137, `clearest.hpa_late` 2.7536, `clearest.score` -12.3443 (asserted equal to the formula) |
| The clearest of 15 agents, trained with 5 late penalties and 3 seeds (B04) | ✓ | `example.agents` (penalties 0.01, 0.03, 0.1, 0.3, 1.0 x seeds 0, 1, 2 from results/ppo-rebuild-all); README "Plain PPO, all 15 runs (5 late penalties × 3 seeds)" (asserted) |
| On this app the scores range from -12.3% to +12.0%; 9 of 15 below 0 (B04) | ✓ | `clearest.score` -12.3443, `worst.score` +11.9679, `example.better` 9 |
| Previously the project ran HPA at 6 targets (40% to 90%), joined by straight lines (B05) | ✓ | c1b4565 `scripts/frontier.py` TARGETS and `rule_late_at`; c1b4565 `evaluate.py` imports them (asserted, `code_facts`) |
| The real curve bends below the lines, so HPA looked worse (B05) | ✓ | for every one of the 76 targets between 40% and 90%, the 6-target line reads at least the curve's late requests (asserted) |
| The same agent scored -14.7% on the lines, not -12.3%; readings 2.83% vs 2.75% (B05) | ✓ | `clearest.score_six` -14.7052, `clearest.hpa_late_six` 2.8298 (bracket 50% to 60%) |
| Adding all apps together lets the biggest decide: 3 of 8 apps carry 57.5% of the requests (B06) | ✓ | `scoring.requests` (identical for every policy; asserted): 19.64 + 18.92 + 18.90 = 57.5% |
| Fix: score each app alone, take the median (B06) | ✓ | `evaluate.py` docstring "median over apps gives one number per run, so a few large apps cannot decide it" (asserted) |
| Fifteen runs range from -9.7% to +4.4%; the mean of the middle half is -5.8% (9 of 15) (B06) | ✓ | `scoring.runs_boot3` (Huawei 2023 validation, boot delay 3 min): min -9.7355, max +4.4117, iqm -5.8042 = the saved main score, kept 9 (`iqm` drops 15 // 4 = 3 at each end) |
| Scored this way the agent has 2 to 9% fewer late requests than HPA on Huawei 2023, not the 10 to 13% reported previously (B07) | ✓ | `scoring.now` = [-8.6, -5.8, -1.9] (boot delays 0, 3, 6; the main score in results/evaluate-val-ppo-rebuild-all+ppo-rebuild-azure+ppo-rebuild-huawei.json); `scoring.before` = [-12.7, -12.4, -9.8] = the published README row "\| Huawei 2023 \| -12.7% \| -12.4% \| -9.8% \|" (asserted) and c1b4565 results/evaluate-val.json, recomputed exactly from the same HPA runs with the old scoring (`scoring.steps`) |
| Previously reported = 6 targets, apps added together, 9 runs; fairer = 76 targets, each app alone, 15 runs (B07 key) | ✓ | `scoring.steps`: pooled 6 targets 9 runs equals the c1b4565 numbers; per app 76 targets 15 runs equals the saved main score (both asserted) |
| Landscape only: the fairer score's 95% range is below 0 only at boot delay 0 min (B07) | ✓ | `scoring.now_ci95` = [-17.9, -0.9], [-17.0, +1.7], [-12.8, +4.5] (evaluate.py's 95% range over resampled runs); asserted in scenes.py |
| Recap card lines (B08) | ✓ | restate B01 to B06 |
| Your-turn prompt (B09) | ✓ general | a prompt, no claim |
| Recording more than one training run and reporting a robust aggregate such as the interquartile mean (B06) | ✓ general | Agarwal et al., NeurIPS 2021 (interquartile mean, interval estimates for few runs); Henderson et al., AAAI 2018 (method variance makes single results hard to interpret). See SOURCES.md |

Numbers spoken: "twelve point three", "twelve", "fourteen point seven", "nine point seven", "four point four", "two to
nine", "ten to thirteen", "three of eight", "over half", "fifteen", "five late penalties and three seeds", "six
targets", "seventy-six targets". Every one maps to a row above; the evidence script's EXPECTED table holds the
rounded values and the words (2 to 9, 10 to 13).
