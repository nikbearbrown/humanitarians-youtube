# Frictional Log: the-day-moves-the-line (Week 36 work video, long and Short)

**Record provenance:** drafted 2026-12-24 with Claude from this folder's own records (`ANGLE.md`, `FACTCHECK.md`, `PEDAGOGY.md`, `PROOF-REVIEW.md`) and the session's measurements, after the work was done rather than while it happened. **Reviewed by Tanmay.** Every entry points at the record it comes from.

## 2026-12-24: the recipe's own gate tests could not fail
- **Where it resisted:** the recipe's six gate tests exit 0 when broken (gates 1 to 5) and the sixth never passes; the first version of my own demonstration of this mis-tested gate 3 (a missing directory made it fail for the wrong reason).
- **What was done:** I wrote a gate check that evaluates each gate as a condition that can fail, fixed the demonstration (both directories present, one deliberately emptied), and recorded what each gate test does on a broken scratch tree (`logs/n8n-risk-management-agent/gate-test-demonstration-2026-12-24.md`, pull request 123).

## 2026-12-24: my first read of the finding said "a worse day"
- **Where it resisted:** the first scripts called a bigger move "a worse day". A rise of the same size is not worse for the position; the code reads only the size of the move.
- **What was done:** reworded to "a bigger day" in four places before the sign (`PEDAGOGY.md`, script-stage review).

## 2026-12-24: two phrases already belonged to earlier films
- The uniqueness lint found "a Python copy of the" and "I want to be careful" in earlier films' narration; both were reworded (`PROOF-REVIEW.md`).

## 2026-12-24: the first final review scored the long film 9 of 12
- **Where it resisted:** the three-step check appeared only at the end; the check had no way to read its result; the film tested the rule only on its mirror side. Falsifiability was scored 1 of 2.
- **What was done:** the test is on screen from W03; W10 says how to read the result; the rule's predicted flip was tested at two other prices with the Python version (108: 1.70 predicted, 1.71 measured; 96: 9.07, 9.08), which added two sentences to W08. Tanmay read and approved them (`PEDAGOGY.md`).

## 2026-12-24: the first 4K master stood still and ended in silence
- **Where it resisted:** a strict freeze test found stretches of 2.6 to 13.5 s where the picture barely changed, and the Short ended with 0.93 s of silence. The faint scanning bands that had passed the earlier motion check were not enough.
- **What was done:** a light band now sweeps the content area every 2.5 s, and the Short's tail was cut to 0.28 s; the masters were rebuilt and every gate re-run (`PROOF-REVIEW.md`, final stage).

## 2026-12-24: the synthetic voice touched full scale once
- 17 samples (0.7 ms) in the first word of one beat were at the model's own full scale; inaudible, cannot be raised, noted in the audio check. The narration is mastered with one static gain (no loudnorm), which keeps the gain from moving inside a beat (`PROOF-REVIEW.md`, audio stage).
