# Frictional log — Optimus week 5

## 2026-12-04

**What I tried and expected.** To get model numbers at last. After three parts of instrument work I
expected the model to do reasonably well on the easy stratum and badly on the hard one, and to spend
the week arguing about the middle.

**Where it resisted.** There is no middle. On the occluded stratum the model named the withheld
definition zero times in fifty-eight tasks. Not rarely — never, in every repository. A zero is
difficult to write up honestly because it reads either as a broken task or as a cheap headline, and
I had to build the contrast arm before the number meant anything.

**What I did next.** Ran the same model, same prompt, same repositories on the stratum where the
call site survives. F1 0.552 and sensitivity 0.939. That is what makes the zero a finding rather
than a bug report: the task is readable, the model engages with it, and the ability disappears
exactly when the call site does.

**The thing I got wrong about my own harness.** I recorded the CLI scaffolding at 0 tokens and
nearly shipped that. It was a warm prompt cache. Two cache-busting probes both returned 16,069
tokens of system prompt sitting in front of every task. I corrected the docstring before the run
rather than after, and the figure is now checkable from the usage block on any response line. This
is the same failure mode as Part 1's overstated coverage: a number that looks clean because the
measurement was not adversarial enough.

**A bug caught by a count, again.** The verifier indexed responses by repository and seed, but the
same seed appears in more than one stratum, so one response was scored against two tasks. Nothing
errored and no score looked wrong. I noticed because the reported sample size did not match the
number of API calls I had paid for. That is the third defect in this project surfaced by a count
rather than by a failure, and I am starting to treat "does n match what I expect" as a standing
check rather than an occasional one.

**What Claude contributed and what I accepted or rejected.** It wrote the runner, ran the three
arms and did the scoring. I set the budget cap, chose to skip oversized contexts rather than
truncate them — truncation would manufacture gaps the ground truth does not know about — and
rejected an early framing that compared the model's F1 against the scalar's AUC as if they were the
same scale. They are not, and the honest statement is that both are at the floor.

**What is now understood, and what is still open.** Understood: the deficit the project was
premised on is real, so the premise survives its own first test. Open: whether this holds for any
model other than the one I ran, which is the next thing to do and the thing that decides whether
any of this generalises.
