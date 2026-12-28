# Controller Evaluation (Seeds 100-149)

All tests were run against the strictly unmodified evaluation kit (`eval_kit/`), which features a target box with a tight 6x6 cm inner area and 3 cm high walls. Physics parameters were frozen identically across all evaluations (Timestep: 0.002, Friction: `[2.0, 0.05, 0.0001]`, Solimp: `[0.95, 0.99, 0.001, 0.5, 2]`, Solref: `[0.01, 1.0]`).

## Success Rates & Failure Modes

| Controller | Success Rate | Failure Profile |
|------------|--------------|-----------------|
| Text-Only Scripted | 50/50 | None |
| Warped Replay | 17/50 | 21 Hit wall, 6 Dropped in transport, 3 Missed grasp, 3 Landed outside box |
| Clean-Motion Planner | 38/50 | 8 Landed outside box, 3 Hit wall, 1 Missed grasp |

## Analysis

The results demonstrate that while the raw open-loop warped replay of a human demonstration is effective for unconstrained pick-and-place tasks, it lacks the precision and robustness required for tight-tolerance insertions. The clean-motion planner significantly outperformed warped replay (38/50 vs 17/50) by abstracting the goal from the video and synthetically generating a high-clearance vertical drop. The warped trajectory's dominant failure mode—clipping the 3 cm high walls on entry—was almost entirely eliminated by the clean-motion planner, which correctly lifted the cube to a safe height (`Z=0.06`) before moving horizontally. The remaining failures for the clean-motion planner predominantly stem from the open-loop nature of the grasp combined with randomized initial cube positions, occasionally resulting in off-center grasps that shift the cube's relative placement out of bounds.
