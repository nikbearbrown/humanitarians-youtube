# PROMPTS — hai-memory-traffic

Per-beat record; the cue-by-cue version is `SCRIPT.md`.

## B00

- **Shows:** Registered Composer question
- **9:16:** Dedicated native portrait composition

## B01

- **Shows:** Attention connects positions; compare positions; scores become weights; combine the values
- **Cues:** “Attention compares” → compare positions; “turns their scores” → scores become weights; “mixes information” → combine the values
- **9:16:** Original native layout; illustrative drawings

## B02

- **Shows:** The grid grows quickly; a sequence of positions; compare across the sequence; longer sequence: larger grid
- **Cues:** “A longer” → a sequence of positions; “Each position” → compare across the sequence; “grows quadratically” → longer sequence: larger grid
- **9:16:** Original native layout; illustrative drawings

## B03

- **Shows:** Two levels of memory; HBM: large memory; SRAM: small, fast workspace; work must fit on chip
- **Cues:** “Large memory” → HBM: large memory; “Small memory” → SRAM: small, fast workspace; “fitting useful work” → work must fit on chip
- **9:16:** Original native layout; illustrative drawings

## B04

- **Shows:** The expensive round trips; write score grid to HBM; read and write intermediates; repeated memory traffic
- **Cues:** “Standard implementations” → write score grid to HBM; “Later operations” → read and write intermediates; “Those round trips” → repeated memory traffic
- **9:16:** Original native layout; illustrative drawings

## B05

- **Shows:** Work in tiles; split inputs into tiles; compute in fast SRAM; no full grid stored in HBM
- **Cues:** “Now divide” → split inputs into tiles; “Load a tile” → compute in fast SRAM; “Avoid storing” → no full grid stored in HBM
- **9:16:** Original native layout; illustrative drawings

## B06

- **Shows:** Keep the normalization; running normalization statistics; combine tile contributions; dense relationships retained
- **Cues:** “Keep running” → running normalization statistics; “partial results” → combine tile contributions; “exact mathematical attention” → dense relationships retained
- **9:16:** Original native layout; illustrative drawings

## B07

- **Shows:** Recompute instead of storing; recompute during backward pass; extra arithmetic; fewer transfers; less saved intermediate data
- **Cues:** “During training” → recompute during backward pass; “adds arithmetic” → extra arithmetic; fewer transfers; “less waiting” → less saved intermediate data
- **9:16:** Original native layout; illustrative drawings

## B08

- **Shows:** One reported training test; BERT-large · Wikipedia · 8 A100 GPUs; NVIDIA MLPerf 1.1: 20.0 min; FlashAttention: 17.4 min; 512 tokens · 10-run means · target 72.0%
- **Cues:** “One training test” → BERT-large · Wikipedia · 8 A100 GPUs; “twenty minutes” → NVIDIA MLPerf 1.1: 20.0 min; “seventeen point four” → FlashAttention: 17.4 min; “Both runs” → 512 tokens · 10-run means · target 72.0%
- **9:16:** Original native layout; illustrative drawings

## B09

- **Shows:** The limits still matter; dense arithmetic still quadratic; hardware and kernels matter; no universal speed promise
- **Cues:** “The limit” → dense arithmetic still quadratic; “quadratic arithmetic” → hardware and kernels matter; “not a universal” → no universal speed promise
- **9:16:** Original native layout; illustrative drawings

## B10

- **Shows:** Count the trips; count memory traffic; reorganize the calculation; fewer trips through memory
- **Cues:** “The lesson” → count memory traffic; “better schedule” → reorganize the calculation; “the journey” → fewer trips through memory
- **9:16:** Original native layout; illustrative drawings

## B11

- **Shows:** The Memory Traffic Jam. · @HumanitariansAI · Narration: AI voice (Kokoro am_onyx)
- **9:16:** title on two lines
