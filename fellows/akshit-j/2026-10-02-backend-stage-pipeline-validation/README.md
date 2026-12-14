# Validating the Backend Stage Pipeline — Akshit

**Project:** MEDAS 2.0 (Medical Emergency Diagnostic Advising System) — `medas-aggregation-backend` · **Video type:** two-week progress update (Sep 19, 2026 - Oct 02, 2026)
**Skill:** ai-explainer · **Voice:** Kokoro `am_onyx` (AI narrator, chosen by Akshit) · **Duration:** 3:07 (14 beats) · **Aspect:** 16:9
**Destination:** `fellows/akshit-j/2026-10-02-backend-stage-pipeline-validation/`
**Hours:** [HOURS.md](HOURS.md) (45.0 hrs over two weeks)

## Engineering accomplishments

### Week of Sep 19 – Sep 25

#### 1. First real release on the backend stage pipeline
Shipped `stage-v1.0.0`, the first real release (not a test tag) through the `medas-aggregation-backend` stage pipeline. The run paused at the required-reviewer gate added the week before, then the setup job resolved `env=stage` and the deploy job ran against the protected `stage` Environment.

#### 2. Step-by-step validation instead of one pass or fail
Validated the run one step at a time using the run's own logs: authentication (Workload Identity token exchange and service account), build (stage settings and image tag), push (image in `medas-aggregation-stage`, scan results reviewed) and deploy (new Cloud Run revision serving traffic). A failure can now be pinned to a named step instead of a single red X.

#### 3. Backend readiness checks after deploy
Because earlier backend incidents were green deploys that crashed at startup, added checks beyond the deploy result: secrets mounted, stage database reachable, `/health` returning a JSON status and core endpoints responding, and the 5xx alert staying quiet.

### Week of Sep 26 – Oct 02

#### 4. Rollback proven on a real release
Ran `rollback.yaml` against `stage-v1.0.0` with `environment: stage`. It passed the same approval gate, confirmed the image exists in the registry and redeployed it without a rebuild; revision history, traffic and health were checked afterwards. Also tested the failure cases: a dev tag sent to stage and a never-built version both fail early with clear errors.

#### 5. End-to-end stage check and production planning
Confirmed the full stage stack works together (stage frontend → stage backend → stage database) with nothing touching dev. Wrote down the step-by-step release check so every later release is validated the same way, and planned the master (production) environment from the stage setup.

## Overall progress

Over these two weeks the backend stage pipeline went from test deploys only to validated end to end: a real release shipped through the approval gate, every step confirmed from the logs, the backend confirmed ready after deploy, and rollback proven on the same release, including its error cases. **Next (planned):** set up the master environment (project, registry, GitHub Environment and the same security controls), ship its first release, then move the live service onto the pipeline and retire the manual deploy.

## Human and AI work

**My decisions, implementation and verification:** I shipped and validated the stage release, ran and tested the rollback, checked the stage stack end to end and planned the master environment. I supplied the work reference, chose the title, the narrator voice and the Humanitarians AI outro, and reviewed the drafts and the rendered video.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet, narration, README and hours breakdown from my work reference and the backend workflow files, and drafted the fact-check, shot list and prompts.
- Kokoro TTS (`am_onyx`, local, free) generated all narration. The video says on screen and aloud that the voice is an AI narrator reading my script.
- brutalist.art (Remotion) rendered the visuals. No paid services were used.

**What remains open:**
- Master (production) is planned, not built.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `6a8380ae169cca81e0633664a65c958f5c12ab4b` (2026-09-20).
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 14 beats). No custom scene code and no screenshots; every beat is a registered Remotion scene.
- **Not in this repo:** the build paperwork (fact-check, shot list, prompts) is kept locally by Akshit and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/akshit-j/2026-10-02-backend-stage-pipeline-validation
python3 runtime/scripts/generate_audio_kokoro.py $REEL
python3 runtime/scripts/remotion_scenes.py $REEL
./art final $REEL --height 2160 --out <16x9-folder>
```

Rendered media (`mp3/`, `media/`, `clips/`, MP4s, QC frames) are produced locally and are not checked into this repo.

## Watch and review

| Version | Drive link | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| 16:9 | [Drive folder](https://drive.google.com/drive/folders/1f4BnJS243-Qq-q-pc-AKYWaQwnIP32hj) | 3840×2160 | 3:07 | `9ee0134dc54af617a18f701ed729d7985053b82f7dbfe575486ab8dc33960216` |

Drive filename: `BackendStagePipelineValidation_AkshitJ_16x9.mp4`

- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending
