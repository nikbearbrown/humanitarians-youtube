# Securing the Backend Stage Environment — Akshit

**Project:** MEDAS 2.0 (Medical Emergency Diagnostic Advising System) — `medas-aggregation-backend` · **Video type:** weekly progress update (week of 2026-09-18)
**Skill:** ai-explainer · **Voice:** Kokoro `am_onyx` (AI narrator, chosen by Akshit) · **Duration:** 3:38 (15 beats) · **Aspect:** 16:9
**Destination:** `fellows/akshit-j/2026-09-18-backend-stage-security/`
**Hours:** [HOURS.md](HOURS.md) (22.5 hrs)

## Weekly engineering accomplishments

### 1. Deploy gate on the backend's stage Environment
After last week's provisioning, stage inherited dev's openness: any branch could deploy to it. Added protection rules to the `medas-aggregation-backend` `stage` GitHub Environment (a required reviewer and a stage-only deployment branch), so every stage deploy now pauses for approval and feature branches can no longer reach stage. Dev keeps its fast, ungated flow.

### 2. Least-privilege access to the stage service
Removed the public `allUsers` invoker binding from the `medas-aggregation-stage` Cloud Run service and granted `roles/run.invoker` only to the stage tester group. The backend reads the JWT secret and the database connection string, so knowing the stage URL is no longer enough to reach it.

### 3. Supply-chain scanning for the backend image
Enabled container scanning for the project and reviewed vulnerability occurrences on the latest stage image. The backend image carries a Python runtime plus Flask, Gunicorn and PyMongo, so known issues in dependencies now surface in the registry before a tester runs the image.

### 4. Network ingress restricted to internal
Set the stage service's ingress to internal, so it accepts traffic only through the project's own network and not straight from the internet. This sits alongside the invoker restriction: IAM decides who may call the service, ingress decides which network path exists.

### 5. Error-rate alerting that catches crash loops
Created a Cloud Monitoring 5xx error-rate alert on the stage service. Both earlier backend incidents were crash loops returning `Service Unavailable` that were found by hand. On stage, a crash loop now trips an alert within minutes.

## Overall progress

The backend's stage environment went from functional to production-like: it still deploys and rolls back the same way (re-validated through the protected Environment), but now with layered controls covering who deploys, who calls, what ships, which path reaches it and who is notified. Named trade-offs: approval adds a wait to every stage deploy, internal ingress needs an inside path for testers and the stage frontend, and the tester group needs an owner to keep it current. **Next (planned):** carry the same layers to master (production), prove deploy and rollback there, then move the live service onto the pipeline.

## Human and AI work

**My decisions, implementation and verification:** I applied and verified the five security controls on the backend's stage environment in GCP and GitHub. This was configuration work, so there is no code commit for this week. I supplied the work reference, chose the title, the narrator voice and the Humanitarians AI outro, and reviewed the drafts and the rendered review cut.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet, narration, README and hours breakdown from my work reference and earlier MEDAS records, and drafted the fact-check, shot list and prompts.
- Kokoro TTS (`am_onyx`, local, free) generated all narration. The video says on screen and aloud that the voice is an AI narrator reading my script.
- brutalist.art (Remotion) rendered the visuals. No paid services were used.

**What remains unverified or failed:**
- The tester group and the alert's notification channel are shown as placeholders on screen.
- Master (prod) does not have these controls yet.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `6a8380ae169cca81e0633664a65c958f5c12ab4b` (2026-09-20).
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 15 beats). No custom scene code and no screenshots; every beat is a registered Remotion scene.
- **Not in this repo:** the build paperwork (fact-check, shot list, prompts) is kept locally by Akshit and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/akshit-j/2026-09-18-backend-stage-security
python3 runtime/scripts/generate_audio_kokoro.py $REEL
python3 runtime/scripts/remotion_scenes.py $REEL
./art run   $REEL
./art final $REEL --height 2160 --out <16x9-folder>
```

Rendered media (`mp3/`, `media/`, `clips/`, MP4s, QC frames) are produced locally and are not checked into this repo.

## Watch and review

| Version | Drive link | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| 16:9 | [Drive folder](https://drive.google.com/drive/folders/11c__MjBMBeLSUYjv9HDhv3SIlMQrMx7h) | 3840×2160 | 3:38 | `ace8a463a2d78aea4309e6ef118949c356eacf154f8ebe74b76350584b5c1869` |

Drive filename: `BackendStageSecurity_AkshitJ_16x9.mp4`

- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending
