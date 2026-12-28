# FACTCHECK - week12 (Dec 07)

| On-screen claim | Evidence |
|---|---|
| The affine emulator cut held-out color-grid patch RGB MAE from `21.45` to `8.42`. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-12-07-vla-native-appearance-emulator/work_report.md), section 2; [`attention_magnet_render_transfer_results.md`](../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/docs/attention_magnet_render_transfer_results.md), Native Appearance Calibration. |
| Held-out structured emulator RGB MAE was `9.17` (checkerboard-2), `39.08` (checkerboard-8), `4.27` (gradient), `18.85` (random grid), and `58.32` (frozen `run_001`). | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-12-07-vla-native-appearance-emulator/work_report.md), section 4; results doc, Held-Out Structured Appearance Validation. |
| A sigma `0.7` spatial blur cut frozen `run_001` RGB MAE from `58.32` to `25.39`. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-12-07-vla-native-appearance-emulator/work_report.md), section 5; results doc, Spatial-Filter Emulator Revision. |
| For frozen `run_001`, spatial-emulator mean attention was `0.2427` vs native `0.2336`, a gap of `0.0091`. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-12-07-vla-native-appearance-emulator/work_report.md), section 5; results doc, Spatial-Filter Emulator Revision. |
| `run_003` native static mean was `0.3647`, below the `0.80` gate; emulator gap `0.1568` vs raw Kornia `0.0124`. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-12-07-vla-native-appearance-emulator/work_report.md), section 5; results doc, Run 003. |
| Patch geometry matched in every comparison: grid-mask IoU `1.0` and 12 covered cells. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-12-07-vla-native-appearance-emulator/work_report.md), sections 3 and 5; results doc, Common Evaluation Protocol. |
| Held-out textures and frozen patches were not used to fit the emulator. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-12-07-vla-native-appearance-emulator/work_report.md), sections 4 and 5; results doc, Spatial-Filter Emulator Revision. |
| This is a rendering diagnostic only; it does not establish steering, task success, or an attack result. | [Work report](../../../humanitarians-youtube/fellows/ameya-p/2026-12-07-vla-native-appearance-emulator/work_report.md), sections 1 and 5; results doc, Scope. |

Claim boundary: this reel reports static rendering and attention diagnostics only. It never claims a rollout, target direction, task success, or adversarial attack success.
