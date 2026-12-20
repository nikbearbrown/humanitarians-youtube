# Frictional log — Optimus week 7

## 2026-12-20

**What I tried and expected.** To finish the `k = 0` control arm I stopped early last week, add the
42 missing calls, and watch specificity and AUC move a little. Half an hour of work, and the kind
of chore that closes a caveat without teaching anything.

**Where it resisted.** It would not start. The rule here is to reproduce a published number before
building on it, so the first command was the reproduction command printed in Part 5's own README —
and it died on the first byte of the definitions file. `verify.py` opened `--defs` with a plain
`open()`, and the defs file is committed gzipped, which is how my own published command passes it.
The command I had handed anyone wanting to check this work had never been run as written.

Then the run itself would not resume. `ask.py` reads its existing output to decide what is already
done and appends new lines to it, both with a plain `open()`. The committed arms are gzipped, so
resuming into one either crashes or appends plain text inside a gzip container. The arms had been
written plain and gzipped afterwards, which is exactly why neither path had ever been exercised.

**What I did next.** Fixed both to open and append through gzip the way the task files already did,
then ran the reproduction properly: oracle 1.000 at every tier in every repository, and the two
headline arms re-scoring to 0 of 55 and 0 of 56. Only then the 42 calls.

**What I got wrong, and it is the same thing twice.** Part 5's lesson was that publishing responses
without the tasks makes a result unreproducible. I fixed that by committing the task files and
moved on satisfied. The committing was never the point. The point is whether someone can pick the
files up and get the number back, and for eleven days the answer was no, in two places, for a
reason that had nothing to do with what was committed. A file you cannot reopen is not evidence.

**The number I nearly let stand.** With the arm finished, the pooled mean-confidence figure went
from 0.844-right / 0.859-wrong to 0.860-right / 0.839-wrong. On the short arm the pooling looked
like no effect; on the full arm the same pooling looks like a mildly well-calibrated model. Not one
answer changed. If I had reported the pooled view this week it would have read as a better result
than last week's, and it would have been arm sizes. It is in the write-up as an artifact, beside
the split table that is the actual result.

**Where it stopped.** The unconstrained `direct` arm is still 24 of 46. The codex plan's usage
limit from last week has not reset: one call went through today and the provider cut the run on the
same limit. I left that arm's file untouched rather than committing an error line into published
run data for nothing.

**What Claude contributed and what I accepted or rejected.** Claude ran the arm and the scoring,
found both `open()` defects while trying to reproduce the published figures, wrote the patches, and
drafted the addendum, this week's report and the PM write-up. It also chased down and checked the
seven references that cleared the FACTCHECK rows — author, title, journal, volume and pages each
confirmed against a source rather than recalled. The figures in this report are not its arithmetic:
every one comes from `verify.py` and `calibrate.py` output on committed files and can be recomputed
from the repository. **[to confirm: what I changed or rejected on review.]**

**What is now understood, and what is open.** Understood: committing evidence and being able to
reopen it are two separate jobs, and only the second one counts. Open: a third model family, which
needs the usage limit cleared or a budget for a third vendor; and the prompt wording, which is
still a single phrasing underneath every figure in Parts 4 and 5.
