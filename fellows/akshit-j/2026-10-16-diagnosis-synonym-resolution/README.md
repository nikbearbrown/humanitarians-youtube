# Diagnosis Synonym Resolution in MEDAS Aggregation — Akshit

**Project:** MEDAS 2.0 (Medical Emergency Diagnostic Advising System) — Aggregation System · **Video type:** two-week progress update (Oct 03, 2026 - Oct 16, 2026)
**Skill:** ai-explainer · **Voice:** Kokoro `am_onyx` (AI narrator, chosen by Akshit) · **Duration:** 3:48 (15 beats) · **Aspect:** 16:9
**Destination:** `fellows/akshit-j/2026-10-16-diagnosis-synonym-resolution/`
**Hours:** [HOURS.md](HOURS.md) (45.0 hrs over two weeks)

## Engineering accomplishments

### Week of Oct 03 – Oct 09

#### 1. Diagnosis synonym resolution for correct aggregation
MEDAS combines diagnosis probabilities from several AI engines, but engines often return the same ICD-11 diagnosis under different names, which split their agreement across separate entries. Implemented synonym management so equivalent diagnoses map to one standard name before probabilities are combined.

#### 2. Three-step resolution in `validate_with_audit`
Each engine diagnosis is resolved in order: (1) match against the standard name for its ICD-11 code, (2) match against synonyms already reviewed and `cleared` in the Audit System, (3) otherwise register the name as `new` for human review and show it as-is. Known names merge into the standard name; unknown names are flagged, never merged on a guess. The resolved names drive both the unified diagnosis list and each engine's normalized probability vector.

#### 3. Audit System integration and edge cases
Backed steps 2 and 3 with the Audit System lookup API: `get_lookup_by_icd` reads a code's standard names and synonyms (cached per code), and `add_synonym` records new names with a status and timestamp. Handled bracketed text, case and whitespace normalization, missing ICD codes and an unavailable Audit System (falls back to the original name instead of failing the case), with live lookups behind a configuration flag.

### Week of Oct 10 – Oct 16

#### 4. Offline experiments on LLM-based synonym resolution and judgment
Ran two offline experiments in `deployment/experiments`: `synonym_experiment` (resolve an engine's name to the standard name for its code) and `synonym_judgment` (decide whether two names refer to the same condition), comparing several models. Llama and GPT performed best.

#### 5. Findings kept out of production
Reviewed failure cases and documented why the LLM approach is **not integrated into production**: a wrong merge would change which diagnoses clinicians see, so the live service keeps the three-step resolution with human review. A possible later path is model-suggested matches confirmed by a person.

## Overall progress

These two weeks moved from infrastructure to the aggregation logic: equivalent diagnoses from different engines are now counted together, unknown names go to human review instead of being guessed, and the Audit System integration fails safe. The offline experiments give evidence that Llama and GPT could help speed up synonym review, but that remains an experiment, not a production feature.

## Human and AI work

**My decisions, implementation and verification:** I implemented and tested the synonym resolution and Audit System integration, and ran and analyzed the offline experiments. I supplied the work reference, chose the title, the narrator voice and the Humanitarians AI outro, and reviewed the drafts and the rendered video.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet, narration, README and hours breakdown from my work reference and the aggregation code, and drafted the fact-check, shot list and prompts.
- Kokoro TTS (`am_onyx`, local, free) generated all narration. The video says on screen and aloud that the voice is an AI narrator reading my script.
- brutalist.art (Remotion) rendered the visuals. No paid services were used.

**What remains open:**
- LLM-based synonym resolution is offline only and not integrated into production.
- The diagnosis names in the video's problem example are illustrative.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `6a8380ae169cca81e0633664a65c958f5c12ab4b` (2026-09-20).
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 15 beats). No custom scene code and no screenshots; every beat is a registered Remotion scene.
- **Not in this repo:** the build paperwork (fact-check, shot list, prompts) is kept locally by Akshit and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/akshit-j/2026-10-16-diagnosis-synonym-resolution
python3 runtime/scripts/generate_audio_kokoro.py $REEL
python3 runtime/scripts/remotion_scenes.py $REEL
./art final $REEL --height 2160 --out <16x9-folder>
```

Rendered media (`mp3/`, `media/`, `clips/`, MP4s, QC frames) are produced locally and are not checked into this repo.

## Watch and review

| Version | Drive link | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| 16:9 | [Drive folder](https://drive.google.com/drive/folders/1ZR2mNjC3N0LFgHm8wkUQ36Ungb3NfECp) | 3840×2160 | 3:48 | `f790aa07a183afb04c4f48e46d6f4daa1f55986cd8beb82742462bd5665e608e` |

Drive filename: `DiagnosisSynonymResolution_AkshitJ_16x9.mp4`

- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending
