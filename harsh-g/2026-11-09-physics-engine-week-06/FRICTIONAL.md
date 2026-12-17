# Physics Engine — Week 06

## 2026-11-09 to 2026-11-15 — prompt experiments, symbolic scoring, status page and the parse cache
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure) · Meetings: Mon 9 Nov (attendance at Thu 12 Nov not recorded)

**What I worked on**
- Prompt experiments on the parser: ran `v2` twice on the 85-problem set and judged it against the control runs from week 05 (`v0`, `v0b`, and `named1`, the control that matches the merged code).
- Status page (a static site, a plan week 4 item) and a scheduled health-check workflow (PR #10).
- Ran symbolic batch 2 of the benchmark (250 problems): 1 answered, and none could be scored.
- Installed antlr4 and made the symbolic answer comparison work; measured that 650 of 667 symbolic answers parse.
- Held-out test (10 Nov) of the default prompt and of `v2` on 149 numeric problems that were not in the experiment set: both answered 0 of 149.
- Built an optional parse cache (off by default) so a repeated problem skips the model call, switched it on in staging only, and added its hit and miss counts to the status page. Nine offline checks cover it. The design note is in this folder.

**What I tried, and what I expected**
- Tried: variant `v2` (apply sign conventions), after `v1` in week 05. Expected (from my plan of action, a week 5 task finished in week 6): prompt improvements aimed at the top failure modes from the taxonomy.
- Tried: antlr4 and the symbolic comparison. Expected (from my plan of action, a week 5 task finished in week 6): the symbolic comparison path, untested since Phase 1, validated.
- Tried: symbolic batch 2. Expected (from my plan of action for week 6): the complete benchmark, numeric and symbolic, at stratified scale.
- Tried: two offline checks that decline when a stated number or a parsed quantity goes unused. I did not write down an expectation.
- Tried: the cache on staging. Expected (from my plan of action for week 6): a cache for repeated problems, hit and miss counts on the status page, and tests for the cache.

**Where it resisted, and what I did next**
- The same prompt and code gave different results on different runs (65 of 85 problems, 76%, had the same outcome in all three control runs; measured 3 to 4 Nov, see week 05), so I compared against several control runs.
- My first verdict on `v2` used controls that predated a merged change. Claude flagged this and I re-ran the comparison against the matching control.
- `v1` (run in week 05) fixed one of three target problems and added noise. `v2` gave three reliable new right answers and two reliable new wrong ones. A prompt rule alone is not safe.
- The offline checks would decline 5 of 7 wrong problems and no right ones, but both were designed after seeing the data, so that is not yet evidence. On the held-out problems the engine answered nothing with either prompt, so the checks could not be tested there. On the one wrong answer in the symbolic batch, the parsed-but-unused check flagged two quantities, as Claude had predicted before I ran it. One case does not make evidence.
- The LaTeX comparison passed 8 of 15 test pairs, then 12, then 14, then 16 of 16: pi was read as a letter, subscripts were named differently, text answers were read as letters, `g(m_2-m_1)` was read as a function call, and `I` became the imaginary unit. Claude's stand-in test had hidden two of these.
- My first patch to wire the cache into `server.py` put the new function in the middle of the old `_llm()`, because the copy of the file I had tested on was shorter than the one in my branch. All checks still passed, because none of them called that function with a key set. My own read of the diff caught it before anything was committed. I fixed the patch and added a check that fails when the wrapper is misplaced.
- On staging, three solves of one problem made one model call (2 hits, 1 miss, 0 errors). The counters go back to zero when staging redeploys, because the store is in memory.
- GitHub's schedule ran the health check only twice in 18 hours; it is a background check, not a guarantee.
- Copying the key from the editor kept pasting my own command (44 characters, not 53). I loaded it from the project settings instead, checking only length and the last four characters.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude wrote the experiment scripts, comparison tools, the status page, the matcher patches, the workflow, the cache module and the patch script. I ran each against real files and read every diff; several of Claude's predictions were wrong (a predicted 14 of 15 came out as 12).
- Claude recommended not running the two remaining symbolic batches (1 answered in 250 so far) and testing on held-out problems instead; I did not run them and went on to the held-out run.
- For the cache I asked whether Jash's review was compulsory since he was unavailable. Claude suggested building it off by default, testing on staging and holding the merge to `main` for a reviewer. I accepted that and left Redis out, because it needs a new service and dependency.

**What I understand now, and what I still don't**
- Understand: a result that looks good on the problems I tuned it on is not evidence. A held-out run is, but only if the engine answers some of those problems; here it answered none, so the test was inconclusive. A patch can also pass every test and still be wrong if no test runs the changed code, so reading the diff is part of the work.
- Still unsure: whether the offline checks work on new problems; whether the team will accept the cache; the server's global rate limit still counts a cached request.

**Evidence**
- https://github.com/jashshah127/humanitariansai/commit/bdf0254
- https://github.com/jashshah127/humanitariansai/commit/088868f (methodology)
- https://github.com/jashshah127/humanitariansai/commit/727788a
- https://github.com/jashshah127/humanitariansai/commit/f628ae9
- https://github.com/jashshah127/humanitariansai/commit/0eb583f
- https://github.com/jashshah127/humanitariansai/commit/3e646a6 (the cache)
- https://github.com/jashshah127/humanitariansai/commit/462c27a (cache counts on the status page)
- https://github.com/jashshah127/humanitariansai/pull/10 (health-check workflow)
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/prompt-methodology.md
- Status page: https://physics-engine-status.onrender.com/
- Cache design note, in this folder: `cache-design.md`
