# PROMPTS — hai-small-patch

Per-beat record; the cue-by-cue version is `SCRIPT.md`.

## B00

- **Shows:** Registered Composer question
- **9:16:** Short native portrait title; full title on outro

## B01

- **Shows:** Why full tuning costs memory; update all weights; gradients + optimizer state; large training footprint
- **Cues:** “Full fine-tuning” → update all weights; “Training also” → gradients + optimizer state; “extra records” → large training footprint
- **9:16:** Dedicated native layout; original drawings

## B02

- **Shows:** LoRA keeps W fixed; W stays frozen; A and B learn; base retained; patch changes
- **Cues:** “Freeze the original” → W stays frozen; “Train two” → A and B learn; “Only the patch” → base retained; patch changes
- **9:16:** Dedicated native layout; original drawings

## B03

- **Shows:** A narrow update channel; large W beside thin B and A; delta W = BA; narrow rank r
- **Cues:** “Picture a” → large W beside thin B and A; “Multiplying the strips” → delta W = BA; “narrow dimension” → narrow rank r
- **9:16:** Dedicated native layout; original drawings

## B04

- **Shows:** Add the two paths; h = Wx + BAx; frozen path + trainable path; sum the outputs
- **Cues:** “The input” → h = Wx + BAx; “frozen matrix” → frozen path + trainable path; “Add their outputs” → sum the outputs
- **9:16:** Dedicated native layout; original drawings

## B05

- **Shows:** Far fewer trainable weights; GPT-3 175B; rank-4 query/value updates; ≈10,000× fewer trainable parameters; NVIDIA Tesla V100; paper-specific result
- **Cues:** “For their” → GPT-3 175B; rank-4 query/value updates; “roughly ten thousand” → ≈10,000× fewer trainable parameters; “data-center experiment” → NVIDIA Tesla V100; paper-specific result
- **9:16:** Dedicated native layout; original drawings

## B06

- **Shows:** Less training memory; GPT-3 175B · Adam · V100; full tuning: 1.2 TB; LoRA: 350 GB; about 3× less; base weights remain in memory
- **Cues:** “In that setup” → GPT-3 175B · Adam · V100; “one point two” → full tuning: 1.2 TB; “three hundred fifty” → LoRA: 350 GB; about 3× less; “base model still” → base weights remain in memory
- **9:16:** Dedicated native layout; original drawings

## B07

- **Shows:** Compare quality on the tasks; GPT-3: WikiSQL queries; MNLI entailment; SAMSum summaries; comparable here; not a universal guarantee
- **Cues:** “Quality remained” → GPT-3: WikiSQL queries; “recognizing text” → MNLI entailment; SAMSum summaries; “not every possible” → comparable here; not a universal guarantee
- **9:16:** Dedicated native layout; original drawings

## B08

- **Shows:** Small ranks can be enough; rank r = 1; GPT-3 · WikiSQL + MultiNLI; rank depends on the task
- **Cues:** “Even rank one” → rank r = 1; “query-and-value experiments” → GPT-3 · WikiSQL + MultiNLI; “authors warn” → rank depends on the task
- **9:16:** Dedicated native layout; original drawings

## B09

- **Shows:** Merge before answering; compute the patch; merge into the base; no added inference latency when merged
- **Cues:** “Before serving” → compute the patch; “merge their update” → merge into the base; “usual computation” → no added inference latency when merged
- **9:16:** Dedicated native layout; original drawings

## B10

- **Shows:** A small patch, a large base; train the small update; the original model remains large; small patch ≠ small base
- **Cues:** “A small patch” → train the small update; “does not turn” → the original model remains large; “Keep the base” → small patch ≠ small base
- **9:16:** Dedicated native layout; original drawings

## B11

- **Shows:** The Small Patch. · @HumanitariansAI · Narration: AI voice (Kokoro am_onyx)
- **9:16:** title on two lines
