# Frictional log: progress week 4 (2026-11-20 to 2026-11-26)

Entries are appended, never rewritten. This week is a backfill. Each entry was written on 2026-12-07 from the project work log, not at the time.

## 2026-11-21, W design and the S pilot (backfill entry, written 2026-12-07)

**What I tried and expected.** I expected to continue from the Part 2 null with a design that could measure soundness. I planned W (weak versus strong test suites on public results) and S (does the structure of a checker's errors matter, at a matched error rate), and expected the pilot to give a learned-judge ladder with real quality spread.

**Where it resisted and what I did next.**

- The first W test was biased. A blind audit on synthetic data showed the primary correlation went negative with no real relation, because one variable is a term of the other. The design was revised (v0.2) and the bias went away. Power was then too low to expect a "Supported" outcome. A v0.3 audit would have taken about 3 hours more, and the log records W as parked.
- The judge gate failed. With about 4,200 training examples the learned judges sat at chance and memorized. With ten times the data they got to about 0.07 to 0.18 error rates, still not under 5 percent. The gate was not tuned to pass. The fallback is a partial-checker ladder.
- SUBSET never reached usable accuracy (3 to 11 percent over 18 budget cells) and was dropped. NIM stayed dropped.
- A CSV helper wrote wider rows under an old header and corrupted a results file. A locked writer that unions columns replaced it, and the six malformed rows were removed and regenerated.
- One report sentence about the B3 interaction was backwards. It was checked against the analysis table and corrected, with a dated correction in the report.

**What AI tools or other people contributed.** AI coding assistants wrote the pilot code, the audit simulations and the drafts of the plan and the pre-registrations. Independent review agents produced the five research reviews behind the Part 3 plan. The plan and code were accepted after the smoke tests passed. The work log says where I applied defaults because no decision had been given (partial-checker tolerance, a learning-rate decay for the new judges, the reading of "SAT k of m clauses"). They are declared in the log as defaults, not as agreed decisions.

**What is understood and what is open.** Understood: a test whose outcome variable contains its predictor is biased, and an audit on synthetic data finds that before real data is touched. Open: whether any learned judge can reach 5 percent; whether W can ever be powered with 35 to 55 model families.

## 2026-11-21, S matching defect (backfill entry, written 2026-12-07)

**What I tried and expected.** The S pre-registration was drafted, expecting an audit to pass it with minor edits.

**Where it resisted and what I did next.** The independent audit returned "pass with fixes" with three blocking findings. One was a real flaw. The two structured arms were fitted to a 0.20 false-accept rate over all 8 samples per problem, but training stops at the first accepted sample, so the learner saw 0.05 to 0.10. I checked this on the real learners and it held. The fit was changed to the rate the learner sees in round 1, per domain and seed, using only the shared warm-start learner (no training and no contrast). After the fix, all nine calibration cells landed at 0.198 to 0.201. The primary contrast was also changed, because the plan's contrast confounded error structure with the false-accept rate.

**What AI tools or other people contributed.** An audit agent found the flaw. An AI coding assistant implemented the fix. The effect was checked on the real calibration learners before it was accepted. The contrast change is flagged in the log as a decision for me to confirm. I confirmed it on 2026-11-30 (see week 5).

**What is understood and what is open.** Understood: matching on what the learner actually sees can differ a lot from matching on all samples. Open: whether a small residual in the buffer content (a smaller wrong-answer share for the correlated arm) shows up as a learning effect. That is the question S answers once it is frozen.

## 2026-11-22, S runner and pre-freeze audit (backfill entry, written 2026-12-07)

**What I tried and expected.** The runner, the analysis and a synthetic-data audit were built, with the expectation that the audit would pass so the method could be frozen.

**Where it resisted and what I did next.** The audit work found three bugs, all fixed before any real run: resume used the wrong random stream, a zero exact-arm mean could give a falsely small p-value, and the fits could land beside a better cutoff. The audit's matching check M1 failed as written (98.7 percent against 99.5). Every miss was the 40 percent arm, whose stopped rate moves in steps up to 0.004. The audit was not patched to pass. The log records that the criterion needed a written loosening, with a reason, and a new run. That happened in week 5.

**What AI tools or other people contributed.** AI coding assistants wrote the runner, analysis and audit scripts. The M1 failure was recorded as a failure.

**What is understood and what is open.** Understood: the analysis size and coverage are right on the minimum grid of 129 cells only. Open: the freeze and the signed hash, which needed my confirmation of the listed decisions.

## How I used AI in this week

I used AI coding assistants and independent review agents to draft and check code and analysis. I made the design decisions, including which experiments to plan and park, and I confirmed the matching fix and the change of primary contrast. I signed no hash this week, because nothing was frozen.
