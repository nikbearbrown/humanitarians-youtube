# FACTCHECK — How AI Agents Are Scored

Status: checked claim by claim by Claude, 2026-12-23, against the run and the sources; Rohan V.'s review pending.

Every spoken or on-screen claim, with where it comes from. Two kinds of source:

- **MEASURED**: `evals.py` → `evidence/run.log`, `evidence/measurements.json`, `evidence/runs.jsonl`. A small open model
  (Qwen2.5-1.5B-Instruct, 4-bit) worked as a booking agent on this computer: ten jobs, forty tries each. Its raw answers are in
  `evidence/answers.jsonl`; running `python evals.py` recomputes every number from them without the model.
- **SOURCED**: Anthropic's guide "Demystifying evals for AI agents" and the τ-bench paper, listed in [SOURCES.md](./SOURCES.md).

The three scores: **by its steps** = exactly the steps written down beforehand; **by its word** = it ended the job and reported it
as done; **by the result** = the final bookings are exactly the ones wanted.

| Beat | Claim (as narrated / shown) | Value | Source | Verdict |
|---|---|---|---|---|
| B00 | I ran a small one four hundred times | 10 jobs × 40 tries | MEASURED | PASS |
| B01 | It can move a lesson, cancel one or book a new one | the agent's actions (it can also look at the table) | MEASURED (`SYS` in `evals.py`) | PASS |
| B01 | How many it got right depends on how you score it | 85 by steps, 289 by its word, 206 by result, of 400 | MEASURED | PASS |
| B02 | One way is to write down the right steps and check them | practice | SOURCED: Anthropic: "a common instinct to check that agents followed very specific steps"; found "too rigid" | PASS |
| B02 | For this job, eighteen different routes worked | 18 distinct action sequences among 26 right runs | MEASURED (job 10, the guitar teacher) | PASS (several include refused or repeated actions) |
| B02 | Matching exact steps failed 121 runs that got it right | 121 of 206 | MEASURED | PASS (ignoring look-ups and refused actions it is still 30) |
| B03 | It told me it was done in 289 runs | 289 of 400 | MEASURED: ended the job, and the message doesn't admit a problem | PASS |
| B03 | In 99 of those, about one in three, the bookings were wrong | 99 of 289, 34% (95% interval 29 to 40%) | MEASURED | PASS |
| B04 | Asked to cancel the choir, it said the bookings were updated, and the choir is still there | job 2, try 7: cancelled, booked again, "Bookings updated successfully." | MEASURED (`runs.jsonl`) | PASS |
| B04 | Compare what it left with what you wanted | method | SOURCED: τ-bench "compares the database state at the end of a conversation with the annotated goal state"; Anthropic: the outcome is "the final state in the environment" | PASS |
| B04 | 206 runs right, about half | 206 of 400, 51.5% (interval 47 to 56%) | MEASURED | PASS |
| B05 | One try, on average: 52% | 51.5% | MEASURED | PASS (rounded) |
| B05 | At least one of ten works: 78% | 78.4%, averaged over the ten jobs | MEASURED | PASS |
| B05 | All ten work: 18% | 18.4%, averaged over the ten jobs | MEASURED; the two measures are called pass@k and pass^k in both sources | PASS |
| B06 | With ten runs it could score 30 to 70 percent | 95% of 20,000 redrawn tests, one try at each job | MEASURED (redrawn from the measured rates) | PASS |
| B06 | With four hundred it stays between 48 and 55 | same, forty tries at each job | MEASURED (redrawn from the measured rates) | PASS (95 in 100, shown on screen) |
| B07 | Check the result, accept any safe route, run it many times | advice | SOURCED: Anthropic: "grade what the agent produced, not the path it took"; "we run multiple trials" | PASS |

## Honest limits (said or shown where they matter)

- **One small model, ten made-up jobs.** 51.5% says nothing about larger agents. Two of the ten jobs (the swap, and moving
  everything on Tuesday) were never done right.
- **Claude wrote the jobs, the wanted results and the steps** the runs are scored against.
- **Exact-step matching is the strict version.** Ignoring look-ups and refused actions, 176 of 400 pass and 30 right runs still
  fail. The film uses the strict one because that is what "matching exact steps" means.
- **"Said it was done" was corrected during the build.** The first count was every run that ended the job (311). Reading all 311
  closing messages showed 22 that admit a problem ("Unable to book choir…"). They don't count as saying it was done, so 311 and
  115 became 289 and 99.
- **Some closing messages are vague or honest about the wrong thing** ("Moved choir to Tuesday 12:00", not what was asked). They
  count as reported done.
- **Checking only the result can miss harm on the way**, such as deleting something and putting it back. That's why the advice
  says any *safe* route.
- **The ranges in B06 assume** the model keeps the success rates measured here, and the same ten jobs.
