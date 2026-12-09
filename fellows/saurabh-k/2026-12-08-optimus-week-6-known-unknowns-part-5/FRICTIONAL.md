# Frictional log — Optimus week 6

## 2026-12-09

**What I tried and expected.** To put a second model on last week's tasks and be done in an
afternoon. The tasks were built from repositories pinned by commit in Part 3, so regenerating them
should have been mechanical.

**Where it resisted.** They did not come back. I had published every model response last week but
not the task files, and the rebuild gave me a different benchmark. I only noticed because a
response line happens to record the size of the context it was given, and two different draws from
the same closure almost never produce the same byte count. 3 of 65 matched on the hard condition.
On the control condition, which makes no random draw at all, 31 of 45 matched. That split told me
it was the sampling and not the closures.

**What I did next.** Found it in my own code. One random generator, created once, passed through
the repositories in the order they appeared on the command line. So every repository's sample
depended on which ones came before it and how many draws they had taken. The flag is called
`--rand` and it reads as though it pins the task set. It pins it only for a fixed argument order,
and I never recorded the order I used. Fixed by seeding each repository from its own name, and
checked by building flask alone, first of three and last of three and confirming all three are
identical.

**What I got wrong.** Not committing the task files in the first place. I was careful to publish
every response because that felt like the evidence, and the responses are useless on their own —
they are answers to questions nobody can reconstruct. Gzipped, the task files are 580 KB. There was
never a reason not to.

**The thing I nearly reported as a finding.** The second model named a hidden definition once,
which would have broken the zero. I pulled the task before writing it up. The function I asked
about was `jinja2.nodes.Node.find` and the hidden definition was `jinja2.nodes.Node`, the class that
owns it — so the answer was inside the question. My own task record already had a flag saying the
name was present in context; I had not been reading it. One task in 144 has that shape and it
produced every apparent hit across both models. Had I not checked, I would have published "one
model recovers the target 1.8% of the time" and it would have been an artifact.

**Where I wasted money.** I started the second arm on the paid CLI without checking whether the
same work could run on an account I already pay a flat rate for. Half of it could. I stopped the
paid run partway, which is why two of my arms are short and marked indicative. The figures that
matter were on the free side anyway, but I should have ordered it the other way round.

**A bug caught by a count, for the fourth time.** My scorer treated a failed API call as an answer
that named nothing, which is indistinguishable from a model that stayed silent. A provider cut me
off mid-run, 31 calls failed, and the score fell without any answer changing. Related: my runner
treated a failed call as work completed, so resuming would have skipped every failure and produced
a short arm with no sign of it. Neither raised an error. Both showed up as a number that did not
match the number of calls I had made. "Does n match what I expect" is now the first thing I check
on any run, before I look at a single score.
