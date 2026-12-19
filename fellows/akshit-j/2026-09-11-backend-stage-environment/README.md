# Staging Ground: Bringing the Backend to Stage — Akshit

**Project:** MEDAS 2.0 (Medical Emergency Diagnostic Advising System) — `medas-aggregation-backend` · **Video type:** weekly progress update (week of 2026-09-11)
**Skill:** ai-explainer · **Voice:** Kokoro `am_onyx` (AI narrator, chosen by Akshit) · **Duration:** 3:55 (15 beats) · **Aspect:** 16:9
**Destination:** `fellows/akshit-j/2026-09-11-backend-stage-environment/`
**Hours:** [HOURS.md](HOURS.md) (23.0 hrs)

## Weekly engineering accomplishments

### 1. Backend stage environment provisioned on the existing tag-driven pipeline
Brought `medas-aggregation-backend` from dev-only to a working stage environment without adding a new pipeline. The existing `deploy.yaml` already routes by tag prefix (`dev-v*` → dev, `stage-v*` → stage, `v*` → master), so the work was provisioning what the `stage` tag resolves to: a dedicated `medas-aggregation-stage` Artifact Registry repository in `medas-499121` (us-east1), keeping stage images separate from dev's, and a `stage` Cloud Run service.

### 2. Identity reviewed: no new Workload Identity pool needed
Confirmed that the backend's Workload Identity provider and IAM binding are scoped to the backend repository, so stage deploys from the same repository could already authenticate to GCP keylessly. Recorded the trade-off: dev and stage share that repository-level trust, so environment-level scoping is a later hardening item.

### 3. Stage GitHub Environment and data isolation
Created the `stage` GitHub Environment with the same two secrets as dev (`WIF_PROVIDER`, `WIF_SERVICE_ACCOUNT`) and the same variable shape, changing only `REPOSITORY`, `SERVICE` (`medas-aggregation-stage`) and `LOG_LEVEL` (`info`). Because dev and stage share one GCP project and the deploy names its secrets directly, gave stage its own database secret pointing at the stage MongoDB Atlas cluster, so a stage deploy cannot silently read dev's data.

### 4. Deploy and rollback validated on stage
Pushed `stage-v0.1.0`: the setup job resolved `env=stage`, the image was built and pushed to the stage registry, and Cloud Run deployed the stage service. After the invoker binding for public access, `/health` returned a JSON status. Then ran `rollback.yaml` against the same tag with `environment: stage`; it validated the tag prefix, confirmed the image exists and redeployed without rebuilding, proving the recovery path for stage.

### 5. MEDAS-docs: infrastructure reference set
Created MEDAS-docs so the setup no longer lives in people's heads and chats: architecture and repo landscape, step-by-step GCP and MongoDB Atlas environment guides (including verification and troubleshooting), a safe `mongodump`/`mongorestore` seeding how-to, incident reports 01 and 02, and a living roadmap.

## Overall progress

The backend now deploys to stage the same way it deploys to dev, and can be rolled back there, with stage reading its own data. The process is documented well enough to repeat for master. **Next (planned, from the roadmap):** port the `safe_create_index` fix into `medas-aggregation-backend`, reconcile the remaining drift with the version running live, and stand up master. Once dev, stage and master are proven, the live service can move onto this pipeline and the manual deploy can be retired.

## Human and AI work

**My decisions, implementation and verification:** I provisioned and validated the backend stage environment and wrote MEDAS-docs. I supplied the work reference for this week, chose the title, the narrator voice and the Humanitarians AI outro, reviewed the drafts and the rendered review cut.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet, narration, README and hours breakdown from my work reference, MEDAS-docs and the backend workflow files, and drafted the fact-check, shot list and prompts.
- Kokoro TTS (`am_onyx`, local, free) generated all narration. The video says on screen and aloud that the voice is an AI narrator reading my script.
- brutalist.art (Remotion) rendered the visuals. No paid services were used.

**What remains unverified or failed:**
- The WIF provider's project number is shown as a placeholder on screen.
- Environment-level identity scoping for the backend is not done yet; dev and stage share repository-level trust.
- Master (prod) is not started.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `6a8380ae169cca81e0633664a65c958f5c12ab4b` (2026-09-20).
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 15 beats). No custom scene code and no screenshots; every beat is a registered Remotion scene.
- **Not in this repo:** the build paperwork (fact-check, shot list, prompts) is kept locally by Akshit and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/akshit-j/2026-09-11-backend-stage-environment
python3 runtime/scripts/generate_audio_kokoro.py $REEL
python3 runtime/scripts/remotion_scenes.py $REEL
./art run   $REEL
./art final $REEL --height 2160 --out <16x9-folder>
```

Rendered media (`mp3/`, `media/`, `clips/`, MP4s, QC frames) are produced locally and are not checked into this repo.

## Watch and review

| Version | Drive link | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| 16:9 | [Drive folder](https://drive.google.com/drive/folders/164udD-sTxa44alZoQzyrI6-QFspElPXU) | 3840×2160 | 3:55 | `9d9fa4e6f180de4bacafbeb0395145c03a666dcd6979034e305194f1bd2891c3` |

Drive filename: `StagingGroundBackendStage_AkshitJ_16x9.mp4`

- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending
