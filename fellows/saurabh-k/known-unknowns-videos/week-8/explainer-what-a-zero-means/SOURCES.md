# SOURCES — hai-what-a-zero-means

**1. The two task conditions, shown in B05**
Built by `task.py`. The `direct` condition withholds a definition and leaves the references
to it in place. The `occluded` condition withholds the definition together with every
definition in the closure that refers to it, so nothing in the evidence points at the
absence. Same seeds, same rendering, one thing changed.

**2. The two sets of results, shown in B06**
`verify.py` at the `qualified` tier, reported as a mean of repository means rather than
pooled, which is the rule Part 2 established. The stopping figures come from the same
responses scored against the `k = 0` control set.

**3. The internal control, shown in B07**
The occluded responses split into the target and its referrers. The referrers retain call
sites elsewhere in the evidence; the target does not. Recovery of 13.1% and 0.0%
respectively.

**4. The run record and the confound, B08**
`results/run.meta.json`: `claude-sonnet-5`, Claude Code CLI 2.1.316, `--restricted
--max-turns 1`, tools off, one call per task. 131 answered, 19 skipped for context size,
0 errors. The 16,069-token figure comes from two cache-busting probes and is checkable from
the `tokens` block on any committed response.

## Where this sits in the project

Part 4 of Known Unknowns, with the full limits in `PART_4_RESULTS.md`. Every model response
is committed under `results/`, so each figure in this reel can be recomputed rather than
taken on trust. The repository is private to the Nenyax organisation, which is why the
figures are repeated on screen.
