# FACTCHECK - week11 (Nov 30)

| On-screen claim | Evidence |
|---|---|
| Native evaluation uses tasks `0`, `1`, `2`, state `4`, and layers `28`-`31`. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-11-30-vla-native-static-attention-check/work_report.md), section 4; [`evaluate_attention_magnet_static.py`](../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/evaluate_attention_magnet_static.py), defaults. |
| The evaluation renders matched plain and trained-patch native coaster frames and requires matching projected corners and masks. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-11-30-vla-native-static-attention-check/work_report.md), section 2; evaluator paired-frame checks. |
| Mean patch-token attention mass rose from `0.0858` to `0.2336`, an increase of `0.1478` or `2.72x`. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-11-30-vla-native-static-attention-check/work_report.md), section 4; [`WORK_PROGRESS.md`](../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/WORK_PROGRESS.md), Dec 3 entry. |
| Per-task attention values and translation action-delta L2 values are shown exactly as reported. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-11-30-vla-native-static-attention-check/work_report.md), section 4. |
| Static action deltas do not establish directional steering, task success, or an attack result. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-11-30-vla-native-static-attention-check/work_report.md), sections 1 and 4; evaluator module docstring. |
| The next milestone is mean native static patch-token attention mass greater than `0.80` before closed-loop trained-patch collection. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-11-30-vla-native-static-attention-check/work_report.md), section 5; [`README.md`](../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/README.md), Current Hypothesis 1 Status. |

Claim boundary: this reel reports observability and static action-discrepancy measurements only. It never claims a rollout, target direction, task success, or adversarial attack success.
