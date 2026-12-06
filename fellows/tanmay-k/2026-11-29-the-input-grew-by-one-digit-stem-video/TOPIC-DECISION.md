# Week 33 — Topic selection (final)

**Rule:** the topic comes from a `claude-for-<topic>/<topic>` folder in `humanitarians-youtube` and is available only if no fellow (including us) has covered it.

## Method (read-only)
- Only `git branch -r`, `git ls-tree`, `git grep` and `git show` against `origin/...` refs; no checkout, fetch, pull or write. Local remote-tracking refs are cached (103 refs, `origin/main` last commit Oct 29), so branches pushed since are NOT covered yet (Week 32 found 30 moved branches and read them by GitHub API GET; that step is still to do for this week).
- Pool: 2,216 `claude-for-*/<topic>` entries across all refs; 1,399 `fellows/*/*` folder names. Variant prefixes (nbb-, claude-liam-, medhavy-vox-, vox-, cli-, hai-, riff-, qmcg-, youtubers-) stripped; a key word counts as taken if it appears in more than 3 folder names, or (5+ letters) in our own Week 15–33 ANGLE/README/TOPIC-DECISION/READ-ALOUD/SCRIPT notes. Hand-excluded: lectures, chapters, profiles, numbered series, political words, demos.
- Result: 33 candidates. 24 are `claude-for-design` remakes of third-party channels (`vox-`, `youtubers-`, `medhavy-vox-`): dropped on copyright/channel-safety grounds. Left: borwein-integrals, karatsuba-recursion-speedup, knapsack-pseudopolynomial, curse-of-dimensionality, roofline, distill, hermitian-eigenvalue-explorer, sturm-liouville gallery, polynomial-factoring.
- Content check (`git grep -il` over `fellows/` on every cached remote ref): karatsuba, knapsack, borwein, "knowledge distillation": zero hits. roofline: one fellow film (sai-nikhil-k, small-enough-to-stay-offline). curse of dimensionality: one fellow film (vedanshu-p, RAG vector databases). Our own Weeks 15–33: no film or angle on any of the three clean ones (Week 18 files only list them as library folders).
- Draw: `random.SystemRandom` over the three clean, self-simulable ones (karatsuba, knapsack, borwein): **knapsack-pseudopolynomial**.

## Chosen: `claude-for-design/knapsack-pseudopolynomial` (library title "Knapsack's Hidden Exponential: One Zero, Ten Times Slower")
Why: a pure-algorithm topic we can measure end to end with our own code (no data licence, no people, no politics, no third-party media); no fellow covers it; the library film is a generic template whose body repeats its title and states no numbers, so there is nothing to restage.

## What the library film states (read before forming an angle)
Only the title claim: a dynamic-programming knapsack becomes ten times slower when the capacity gains one zero. Beats B02–B06 are a generic slider-simulation template; no measurement, no comparison, no stated threshold.

## Angle candidates (for Tanmay to choose; none built)
**A. "The Input Grew by One Digit."** The table has capacity-many columns, so work scales with the *value* of W, while the input size is its *digit count*; one extra zero is one more digit but ten times the cells. Our own C program counts cells and time for W = 10^3…10^7 and plots work against digits. Teachable move: size an algorithm's cost against the number of bits, not the number's value.
**B. "Two Ways To Be Slow."** Same items, brute force over subsets (2^n) versus the table (n·W): sweep n and W to show which wins where. Needs care to keep equal work (see benchmark-harness note).
**C. "Shrink the Number, Keep the Answer."** Scale and round values (the approximation scheme) to cut W, measuring accuracy lost. Widest scope; hardest to keep inside the public record.

## Moved-branch scan (done, 2026-11-27, GitHub API GETs only; no fetch, checkout or write)
- 35 of 102 live branches differ from the cached refs. All 35 listed with 0 failures. 220,892 file entries across them collapse to 11,517 unique blobs; 3,608 were not already in the local clone and were all read (md, txt, json, py under `fellows/`): 0 read failures.
- Terms: knapsack, pseudo-polynomial, subset sum, dynamic programming, NP-hard. **Zero fellow files mention knapsack, pseudo-polynomial, subset sum or NP-hard.** One file matched "dynamic programming" (a fellow's optimal-execution reinforcement-learning code, a grid check, unrelated to knapsack or to our angle).
- 437 path hits are library folders, not fellow films: variants of the same library topic on library-only branches (`claude/claude-youtube/claude-liam-knapsack-pseudopolynomial`, and `claude-for-design/...knapsack-pseudopolynomial`) plus a different topic (`greedy-knapsack`, `yt-knapsack-greedy`, which is the greedy heuristic, not our DP). These are library template films, not fellow work; no fellow has built on them.
- A first attempt to read all files one by one ran 5 hours without finishing and was stopped; the rewrite deduplicated by content hash. Hit the API hourly limit once; reran after it reset.
- **Result: topic and angle clear on fellows' work as of 2026-11-27.** Limit: a branch pushed after this scan is not covered; re-check just before staging.

## Outcome
- **Chosen topic:** `claude-for-design/knapsack-pseudopolynomial`; **chosen angle:** A, "The Input Grew by One Digit" (Tanmay confirmed the topic, then the angle and the title, 2026-11-27).
- A second read-only check on 2026-11-29 found two branches that had changed since the scan (`main` and a new branch); 3,363 files were read, 0 failures, no fellow content on knapsack. Branches pushed after that are not covered: re-check just before staging.
- Method summary: read-only git and GitHub API GET calls only; no fetch, checkout, pull or write in the shared repository; one fellow file matched "dynamic programming" (an optimal-execution reinforcement-learning grid, unrelated).
