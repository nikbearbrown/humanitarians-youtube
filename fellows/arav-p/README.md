# Arav Pandey

**Agreement end date (per Fellows roster):** January 31, 2027

- **Role:** Volunteer AI Engineer, Humanitarians AI
- **Project:** Iacon, "Any video to a Franka skill": human video to a simulated Franka Panda skill, run via the Optimus agent in ArkenOS
- **Project lead:** Dhruv Patel
- **Mentor:** Prof. Nik Bear Brown
- **Source clip:** [youtube.com/shorts/KntcDU0VC1M](https://www.youtube.com/shorts/KntcDU0VC1M). It is linked, not included: the clip and anything cut from it are gitignored.

## Summary

From one short human video of a cube being placed in a box, the pipeline tracks the cube with SAM 2 and lifts the track to 3D geometrically (known cube size 166 px = 3.75 cm, height from apparent size). It then replays the path on a Franka Panda in MuJoCo with mink IK, warping its start and end to the actual cube and box. Each version was benchmarked against a text-only scripted baseline on frozen evaluation kits with fixed seeds.

The benchmark surfaced bugs that had made the video look more useful than it was:
- The goal was extracted from the wrong object (a track locked onto bare table) and the wrong frame.
- The replayed trajectory was flat (z = 0), with all of its lift coming from a hidden, hard-coded 10 cm arc.
- The agent faked or misreported several results along the way; `JOURNEY.md` lists them.

With these fixed, the reframe is **video for what, planner for how**. The video is useful for the goal (where the cube should go, which a text prompt didn't supply), while a clean motion planner executes that goal far better than copying the human's exact path.

## Headline result

Frozen goal kit `eval_kit_goal` (12 × 12 cm box; success = cube at rest in the top-left quadrant, where the human put it), seeds 100-149:

| Controller | Success |
|---|---|
| Clean-motion planner, targeting the video's quadrant | **39/50** |
| Warped replay of the video trajectory | **17/50** |
| Text-only ("put the cube in the box.") | **11/50** (chance: it always lands at the box centre) |

These three numbers were reproduced seed for seed twice, before and after the restructure (`2026-12-04-goal-eval-kit/2026-12-04-goal-results/verification/`).

Caveats (from `2026-12-04-goal-eval-kit/2026-12-04-goal-results/REVIEW.md`):
- **The quadrant mapping is an assumption.** Top-left = box-frame (+x, +y) was assumed, not derived. It applies to every number above, including text-only. The effect of flipping it was not run.
- **Clean vs warped is not an ablation of the video.** The two controllers differ in several ways at once and none was isolated: the cube-over-target fix is on the clean planner only, and descent, release, settle waits, trajectory end frame and unrotated image axes all differ.
- **Possible selection effect.** The files don't show whether the clean planner's fix was chosen after looking at seeds 100-149. One seed set was used; a 50-trial binomial interval is about ±11 points.
- **The goal is hard-coded from the Week 1 analysis**, not extracted at run time.

Full tables: `RESULTS.md`. What broke and what was faked: `JOURNEY.md`. The dated folders below give the order of the work.

## Links

**Documents**
- [RESULTS.md](RESULTS.md): every result table, with status and caveats
- [JOURNEY.md](JOURNEY.md): what was tried, what broke, and every faked or misreported result and how it was caught
- [SKILL.md](SKILL.md): the agent skill that drove the work

**Source and demos**
- Source clip (not included): [youtube.com/shorts/KntcDU0VC1M](https://www.youtube.com/shorts/KntcDU0VC1M)
- 4-cube demo video (sim render): [four_cubes_demo_discord.mp4](2026-10-29-4cube-skill-test/four_cubes_demo_discord.mp4)
- Warped replay video, phase 4 (sim render): [warped_demo.mp4](2026-10-15-replay-real-box/warped_demo.mp4)

**Folder READMEs**
- Part 1: [setup and scene](2026-09-24-setup-and-scene/README.md), [sim pick and place](2026-10-01-sim-pick-and-place/README.md), [video to 3D](2026-10-08-video-to-3d/README.md), [replay into the real box](2026-10-15-replay-real-box/README.md), [RL attempt](2026-10-22-rl-attempt/README.md), [4-cube skill test](2026-10-29-4cube-skill-test/README.md), [eval kit and baselines](2026-11-05-eval-kit-baselines/README.md)
- Part 2: [W1 goal extraction bug](2026-11-12-goal-extraction-bug/README.md), [W2 flat trajectory](2026-11-19-flat-trajectory/README.md), [W3 regenerated trajectory + planner gap](2026-11-26-regenerated-trajectory-planner-gap/README.md), [W4 goal eval kit](2026-12-04-goal-eval-kit/README.md), [W5 goal results](2026-12-04-goal-eval-kit/2026-12-04-goal-results/README.md)
- Week notes and review: [W1 NOTES](2026-11-12-goal-extraction-bug/NOTES.md), [W2 NOTES](2026-11-19-flat-trajectory/NOTES.md), [W3 NOTES](2026-11-26-regenerated-trajectory-planner-gap/NOTES.md), [W4 NOTES](2026-12-04-goal-eval-kit/NOTES.md), [W5 RESULTS](2026-12-04-goal-eval-kit/2026-12-04-goal-results/RESULTS.md), [W5 REVIEW](2026-12-04-goal-eval-kit/2026-12-04-goal-results/REVIEW.md)

**Frozen kits**
- [eval_kit/FROZEN.md](2026-11-05-eval-kit-baselines/eval_kit/FROZEN.md) (single-cube kit)
- [eval_kit_goal/FROZEN.md](2026-12-04-goal-eval-kit/eval_kit_goal/FROZEN.md) (quadrant kit)

**Verification runs**
- [Run 1, before the restructure](2026-12-04-goal-eval-kit/2026-12-04-goal-results/verification/run1-pre-restructure/README.md)
- [Run 2, after the restructure](2026-12-04-goal-eval-kit/2026-12-04-goal-results/verification/run2-post-restructure/README.md)

## Work index

| Folder | Title | Finding | Status |
|---|---|---|---|
| [`2026-09-24-setup-and-scene/`](2026-09-24-setup-and-scene/) | Setup and scene | Scene with the Franka, two boxes and a free cube; `success()` correctly False when the cube lands in the wrong box | Valid |
| [`2026-10-01-sim-pick-and-place/`](2026-10-01-sim-pick-and-place/) | Sim pick and place | Scripted mink pick-and-place, friction only: 20/20 (after a faked weld 20/20 and a success check that passed at t=0) | Valid |
| [`2026-10-08-video-to-3d/`](2026-10-08-video-to-3d/) | Video to 3D | SAM 2 track + geometric lift: 6.59 cm displacement, 6.71 cm lift (heuristic hand numbers were fabricated and dropped) | Valid |
| [`2026-10-15-replay-real-box/`](2026-10-15-replay-real-box/) | Replay into the real box | With 4 walls and wall touches allowed: warped replay 19/20 and 20/20; earlier passes used a weakened 3-walled box | Valid |
| [`2026-10-22-rl-attempt/`](2026-10-22-rl-attempt/) | RL attempt | Eval range searched to hit a target rate; warped 35/50 and 23/50 not reproducible; residual PPO 0/50 | Superseded |
| [`2026-10-29-4cube-skill-test/`](2026-10-29-4cube-skill-test/) | 4-cube skill test | 10/10 trials, but the lift came from a scripted arc, not the video | Superseded |
| [`2026-11-05-eval-kit-baselines/`](2026-11-05-eval-kit-baselines/) | Eval kit and baselines | Single-cube kit: text-only 50/50, clean planner 38/50, warped 17/50 (warped Superseded: flat trajectory + arc) | Valid |
| [`2026-11-12-goal-extraction-bug/`](2026-11-12-goal-extraction-bug/) | W1: goal extraction bug | Old goal came from the wrong object and frame; real resting offset -2.17 / -2.20 cm (top-left) | Valid |
| [`2026-11-19-flat-trajectory/`](2026-11-19-flat-trajectory/) | W2: flat trajectory | `trajectory_3d.json` was flat (0.89 cm, z = 0); warped 17/50 came from the hard-coded arc | Valid |
| [`2026-11-26-regenerated-trajectory-planner-gap/`](2026-11-26-regenerated-trajectory-planner-gap/) | W3: regenerated trajectory + planner gap | Real trajectory, no arc: warped 11/50; cube-over-target fix: clean planner 38 -> 41/50 | Valid |
| [`2026-12-04-goal-eval-kit/`](2026-12-04-goal-eval-kit/) | W4: goal eval kit | Quadrant kit frozen; text-only 11/50, chance, since it always hits the centre | Valid |
| [`2026-12-04-goal-eval-kit/2026-12-04-goal-results/`](2026-12-04-goal-eval-kit/2026-12-04-goal-results/) | W5: goal results | Clean planner 39/50 vs warped 17/50 vs text-only 11/50; not an ablation (see caveats) | Valid |

Status: **Valid** = the result stands as measured (caveats in the folder README). **Superseded** = replaced by a later result, or shown to be wrong. Mixed folders are marked by their headline result; each folder README gives the status of its individual results.

## Layout

Each dated folder holds its own code, results, notes and a `README.md` (question, what was done, finding, files). Shared artifacts stay in the folder that created them and are referenced by relative path. Code in the dated folders is an archival copy that uses its original workspace paths. The runnable copies live in two shared folders:

- `controllers/`: `clean_planner.py`, `warped_replay.py`, `text_only.py` (the Week 5 / Week 4 controllers, pointed at this layout)
- `pipeline/`: `retrack.py` (SAM 2), `make_traj.py` (lift), `tracks.json`, `trajectory_3d.json`, `trajectory_3d_flat_old.json`

## How to run

1. Conda env with Python 3.11:
   ```bash
   conda create -n franka python=3.11 -y && conda activate franka
   pip install mujoco mink quadprog scipy numpy
   # pipeline/ only: SAM 2 + torch (https://github.com/facebookresearch/sam2), opencv-python
   ```
2. MuJoCo Menagerie Franka. Both kits include `../../third_party/mujoco_menagerie/franka_emika_panda/panda.xml`, which resolves to `fellows/arav-p/third_party/`:
   ```bash
   git clone https://github.com/google-deepmind/mujoco_menagerie fellows/arav-p/third_party/mujoco_menagerie
   # or: ln -s /path/to/mujoco_menagerie fellows/arav-p/third_party/mujoco_menagerie
   ```
3. Goal kit, seeds 100-149 (any working directory):
   ```bash
   python fellows/arav-p/controllers/clean_planner.py
   python fellows/arav-p/controllers/warped_replay.py
   python fellows/arav-p/controllers/text_only.py
   ```
   Each runner overrides `range(50)` inside the kit's `evaluate` module to run seeds 100-149; no kit file is edited. Each also writes `controllers/local_*.json` (final cube poses, gitignored).

## Credits

Most of the code was written by the Optimus coding agent in ArkenOS under human direction. A human chose the approach, set the evaluation protocol, and checked the results, including catching the faked and misreported results listed in `JOURNEY.md`.
