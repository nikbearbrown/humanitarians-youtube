# Frictional log — Optimus week 5

## 2026-12-04

**What I tried and expected.** To get model numbers at last. After three parts of building tools I
expected the model to do reasonably on the easy condition and badly on the hard one, and to spend
the week arguing about the middle.

**Where it resisted.** There is no middle. On the hard condition the model named the missing
definition zero times in fifty-eight tasks. Not rarely. Never, in every repository. A zero is hard
to write up honestly, because it reads either as a broken task or as a cheap headline. I had to
build the comparison arm before the number meant anything.

**What I did next.** Ran the same model, same prompt, same repositories on the condition where the
call site survives. F1 0.552 and it spots the gap 93.9% of the time. That is what turns the zero
into a finding instead of a bug report. The task is readable, the model engages with it, and the
ability disappears exactly when the call site does.

**What I got wrong about my own setup.** I recorded the CLI scaffolding at 0 tokens and nearly
shipped that. It was a warm cache. Two probes that busted the cache both came back with 16,069
tokens of system prompt sitting in front of every task. I fixed the docstring before the run rather
than after, and the number is now checkable from the usage block on any response line. Same mistake
as Part 1's overstated coverage: a clean-looking number because I had not tried hard enough to
break it.

**A bug caught by a count again.** The verifier indexed responses by repository and seed, but the
same seed appears in more than one condition, so one response was scored against two tasks. Nothing
errored and no score looked wrong. I noticed because the reported sample size did not match the
number of API calls I had paid for. Third time in this project a bug has shown up as a count rather
than a failure. I am starting to treat "does n match what I expect" as a standing check.

**What Claude contributed and what I accepted or rejected.** It wrote the runner, ran the three
arms and did the scoring. I set the budget cap and chose to skip oversized contexts rather than cut
them down, because cutting creates gaps my ground truth does not know about. I rejected an early
framing that compared the model's F1 against the confidence score's AUC as if they were on the same
scale. They are not. Both are at the floor, and that is all I can say.

**What I understand now, and what is still open.** Understood: the gap I built this project on is
real, so the premise survives its first test. Open: whether this holds for any model other than the
one I ran. That is next, and it decides whether any of this generalises.
