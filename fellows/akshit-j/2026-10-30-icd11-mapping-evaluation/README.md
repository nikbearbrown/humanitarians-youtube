# Evaluating ICD-11 Mapping in the Diagnostic Lookup Table — Akshit

**Project:** MEDAS 2.0 (Medical Emergency Diagnostic Advising System) — Diagnostic Lookup Table (DLUT) · **Video type:** two-week progress update (Oct 17, 2026 - Oct 30, 2026)
**Skill:** ai-explainer · **Voice:** Kokoro `am_onyx` (AI narrator, chosen by Akshit) · **Duration:** 3:42 (15 beats) · **Aspect:** 16:9
**Destination:** `fellows/akshit-j/2026-10-30-icd11-mapping-evaluation/`
**Hours:** [HOURS.md](HOURS.md) (45.0 hrs over two weeks)

## Background: the Diagnostic Lookup Table

The DLUT framework uses ICD-11 as its reference ontology: (1) **standardization** maps AI-generated diagnosis terms to ICD-11 codes and canonical names; (2) **synonym resolution** matches non-standard terms against existing lookup entries; (3) **human-in-the-loop validation** labels each candidate mapping *Same* (semantically equivalent) or *Different* (distinct condition or incorrect mapping); (4) **continuous expansion** adds new terms as *pending* and validates them iteratively. These two weeks focused on evaluating that workflow.

## Engineering accomplishments

### Week of Oct 17 – Oct 23

#### 1. Evaluation design: two kinds of correctness
Designed an evaluation that scores every diagnosis twice: **case-level** correctness (is the diagnosis text clinically correct?) and **ontology-level** correctness (does the ICD-11 code point to that same condition?). These are normally conflated into one score; separating them makes the gap between them measurable.

#### 2. Evaluation data at scale
Ran the DLUT workflow on **420 clinical test cases** and used **over 2,700 reviewed diagnosis-term mappings** labeled Same/Different, with consistency checks on labels, duplicates and codes before scoring.

### Week of Oct 24 – Oct 30

#### 3. Key finding: a systematic gap between text and code
Roughly **30–45% of clinically correct diagnoses become incorrect after ICD-11 grounding**. A substantial subset of cases has clinically correct diagnosis text but incorrect ICD grounding, revealing a systematic discrepancy between semantic accuracy and ontology-level accuracy.

#### 4. Error patterns are non-random
Classified the text-correct, code-incorrect cases. The errors cluster into three patterns:
- **Semantic collapse:** multiple distinct conditions mapped to one code.
- **Cross-system mapping errors:** a correct diagnosis coded under a different body system.
- **Loss of diagnostic granularity:** a specific diagnosis mapped to a broader code.

#### 5. Recommendation: terminology validation as an independent layer
Because the gap is systematic, terminology validation must be treated as an **independent layer**, measured and reported separately rather than conflated with case-level diagnostic accuracy. Otherwise a system can appear accurate while producing wrong codes.

## Overall progress

These two weeks were analysis and evaluation work. The evaluation showed that diagnosis-text accuracy and ICD-11 code accuracy are different measures, quantified the gap between them (about 30–45% of clinically correct diagnoses), identified three non-random error patterns that explain it, and produced a clear recommendation: validate terminology as its own layer.

## Human and AI work

**My decisions, implementation and verification:** I designed and ran the evaluation, analyzed the results and the error patterns, and wrote the findings. I supplied the work reference and findings, chose the title, the narrator voice and the Humanitarians AI outro, and reviewed the drafts and the rendered video.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet, narration, README and hours breakdown from my findings and DLUT description, and drafted the fact-check, shot list and prompts.
- Kokoro TTS (`am_onyx`, local, free) generated all narration. The video says on screen and aloud that the voice is an AI narrator reading my script.
- brutalist.art (Remotion) rendered the visuals. No paid services were used.

**What remains open:**
- The video describes the error patterns without specific ICD-11 code examples.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `6a8380ae169cca81e0633664a65c958f5c12ab4b` (2026-09-20).
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 15 beats). No custom scene code and no screenshots; every beat is a registered Remotion scene.
- **Not in this repo:** the build paperwork (fact-check, shot list, prompts) is kept locally by Akshit and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/akshit-j/2026-10-30-icd11-mapping-evaluation
python3 runtime/scripts/generate_audio_kokoro.py $REEL
python3 runtime/scripts/remotion_scenes.py $REEL
./art final $REEL --height 2160 --out <16x9-folder>
```

Rendered media (`mp3/`, `media/`, `clips/`, MP4s, QC frames) are produced locally and are not checked into this repo.

## Watch and review

| Version | Drive link | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| 16:9 | [Drive folder](https://drive.google.com/drive/folders/14WcwUVDj-VHh-RzR_wYm2LWApdaiml5r) | 3840×2160 | 3:42 | `51c0227701e31d916c4f8bc391f90051f764798bb56dec942627e15c75a0ac27` |

Drive filename: `ICD11MappingEvaluation_AkshitJ_16x9.mp4`

- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending
