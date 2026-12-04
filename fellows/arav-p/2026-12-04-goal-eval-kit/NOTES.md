# week04 – text-only controller vs goal kit (top-left quadrant)

## Goal
(1) Build eval_kit_goal/ (12x12 cm static box, 4 quadrants, success = flat, at rest, in TOP-LEFT quadrant). (2) Run the unchanged independent2 controller ('put the cube in the box.', no quadrant knowledge) on seeds 100-149.

## What I did
- Copied eval_kit -> eval_kit_goal; changed only: box geometry in scene.xml (inner 12x12, 1.5 cm walls, same z extents, static), success()/in-bounds in evaluate.py, new label 'Wrong quadrant' (between 'Landed outside box' and 'Perched or tilted'; requires flat + at rest). Physics constants, seed sampler, failure priority unchanged. eval_kit/ untouched.
- test_quadrants.py: cube dropped at +-3 cm in each quadrant plus one outside, over 50 seeds (50 box poses/yaws): 50/50 labels correct (test_quadrants.log). A first version of the test caught a bug (success() still used the old 6 cm bounds); fixed before freeze.
- FROZEN.md has sha256 of each file and the run line.
- week04/text_only.py is a byte-identical copy of the controller (cmp checked). run_text_only.py puts eval_kit_goal on sys.path. The signature matches (evaluate_controller(controller_fn)); no mismatch. evaluate_controller hardcodes range(50) (seeds 0-49), so the runner overrides `range` inside the evaluate module only to give 100-149; no kit file edited. It also wraps the controller to record the exact final box-frame cube pose, read-only, after the controller finishes.

## What I found
- **Success 11/50.** Failure totals: Wrong quadrant 39; every other label 0.
- **Cubes inside the box regardless of quadrant: 50/50** (all flat, z~0.028, at rest, no wall hits, no missed grasps).
- Per quadrant (box frame, exact): (+x,+y)=TL: 11, (+x,-y): 11, (-x,+y): 14, (-x,-y): 14.
- All cubes land at the box centre: max radial distance 3.2 mm, median 0.44 mm. Median distance to the nearest quadrant boundary is 0.10 mm. The quadrant is therefore decided by mm-scale noise at the centre point. 11/50 (22%) is consistent with chance (25%), so this is not a placement-skill signal.
- I ran it twice (second time with the pose recorder); both gave 11/50 with the same totals.

| Seed | Result | Label | local x,y (mm, exact) | quadrant |
|---|---|---|---|---|
| 100 | Pass | - | 0.27, 0.60 | TL (+x,+y) |
| 101 | Fail | Wrong quadrant | 0.07, -0.00 | (+x,-y) |
| 102 | Pass | - | 0.05, 0.41 | TL (+x,+y) |
| 103 | Fail | Wrong quadrant | -0.07, 0.43 | (-x,+y) |
| 104 | Fail | Wrong quadrant | -0.23, -1.65 | (-x,-y) |
| 105 | Fail | Wrong quadrant | -0.27, -1.44 | (-x,-y) |
| 106 | Pass | - | 3.12, 0.53 | TL (+x,+y) |
| 107 | Fail | Wrong quadrant | 0.21, -2.43 | (+x,-y) |
| 108 | Pass | - | 0.30, 0.42 | TL (+x,+y) |
| 109 | Pass | - | 0.14, 0.34 | TL (+x,+y) |
| 110 | Pass | - | 2.36, 0.35 | TL (+x,+y) |
| 111 | Fail | Wrong quadrant | -0.28, 0.01 | (-x,+y) |
| 112 | Fail | Wrong quadrant | -0.26, 1.41 | (-x,+y) |
| 113 | Fail | Wrong quadrant | -0.27, 0.07 | (-x,+y) |
| 114 | Fail | Wrong quadrant | -0.59, -0.25 | (-x,-y) |
| 115 | Pass | - | 1.86, 0.26 | TL (+x,+y) |
| 116 | Fail | Wrong quadrant | 1.53, -0.07 | (+x,-y) |
| 117 | Pass | - | 0.03, 0.49 | TL (+x,+y) |
| 118 | Fail | Wrong quadrant | -0.18, 0.08 | (-x,+y) |
| 119 | Fail | Wrong quadrant | -0.05, -1.13 | (-x,-y) |
| 120 | Fail | Wrong quadrant | -0.83, -0.18 | (-x,-y) |
| 121 | Fail | Wrong quadrant | -0.04, -0.87 | (-x,-y) |
| 122 | Fail | Wrong quadrant | -0.05, 0.63 | (-x,+y) |
| 123 | Fail | Wrong quadrant | -0.01, 0.23 | (-x,+y) |
| 124 | Fail | Wrong quadrant | 0.72, -0.01 | (+x,-y) |
| 125 | Fail | Wrong quadrant | -0.82, -0.32 | (-x,-y) |
| 126 | Fail | Wrong quadrant | -0.33, -0.04 | (-x,-y) |
| 127 | Fail | Wrong quadrant | -0.10, 0.28 | (-x,+y) |
| 128 | Fail | Wrong quadrant | -0.15, -0.99 | (-x,-y) |
| 129 | Fail | Wrong quadrant | -1.75, -0.22 | (-x,-y) |
| 130 | Fail | Wrong quadrant | 0.21, -0.05 | (+x,-y) |
| 131 | Fail | Wrong quadrant | -1.79, 0.29 | (-x,+y) |
| 132 | Fail | Wrong quadrant | -0.14, -0.28 | (-x,-y) |
| 133 | Fail | Wrong quadrant | -0.21, 0.30 | (-x,+y) |
| 134 | Fail | Wrong quadrant | 0.19, -0.22 | (+x,-y) |
| 135 | Fail | Wrong quadrant | -0.07, 0.36 | (-x,+y) |
| 136 | Pass | - | 0.04, 0.45 | TL (+x,+y) |
| 137 | Fail | Wrong quadrant | 0.03, -0.27 | (+x,-y) |
| 138 | Fail | Wrong quadrant | 0.08, -0.01 | (+x,-y) |
| 139 | Fail | Wrong quadrant | 0.11, -0.15 | (+x,-y) |
| 140 | Fail | Wrong quadrant | -0.16, 0.07 | (-x,+y) |
| 141 | Fail | Wrong quadrant | -0.29, -0.26 | (-x,-y) |
| 142 | Fail | Wrong quadrant | 0.17, -0.26 | (+x,-y) |
| 143 | Pass | - | 0.25, 0.03 | TL (+x,+y) |
| 144 | Pass | - | 1.48, 0.27 | TL (+x,+y) |
| 145 | Fail | Wrong quadrant | -0.57, -0.18 | (-x,-y) |
| 146 | Fail | Wrong quadrant | -0.02, 0.29 | (-x,+y) |
| 147 | Fail | Wrong quadrant | -0.49, -0.04 | (-x,-y) |
| 148 | Fail | Wrong quadrant | -0.15, 0.27 | (-x,+y) |
| 149 | Fail | Wrong quadrant | 0.03, -0.28 | (+x,-y) |

## What's unclear
- **Top-left mapping is an assumption, not derived.** eval_kit has no camera or image axes (grep checked). week01 only gives the image-space offset (-96,-97 px), not how image axes map to box x/y. I assumed image up=+x and image left=+y, so TL=(+x,+y) (TOP_LEFT_SIGNS in evaluate.py). If that is wrong, the pass count would be 11 to 14 of 50 depending on the true sign pair, still chance-level.
- Box yaw is random per seed, so 'top-left' is defined in the box frame. Whether the video's box orientation matches the box frame at yaw 0 is unverified.
- The quadrant split uses strict > 0, so a cube exactly on a boundary counts as wrong quadrant. The smallest |coordinate| observed was 0.004 mm, so near-ties do occur.

## Files
eval_kit_goal/{evaluate.py, scene.xml, test_quadrants.py, FROZEN.md}; week04/{text_only.py, run_text_only.py, run_text_only.log, local_pos_exact.json, test_quadrants.log, NOTES.md}.

## Suggestion for next week
Confirm the camera->box axis mapping (one frame of the real setup with a marked box corner) and fix TOP_LEFT_SIGNS. Then build a goal-conditioned controller that offsets the drop point by about (+-3 cm, +-3 cm) in the box frame toward the target quadrant centre. The text-only controller already places to within mm of the centre, and grasp and lift were perfect here, so the task is purely goal placement.
