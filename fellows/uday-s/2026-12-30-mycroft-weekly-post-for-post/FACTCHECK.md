# FACTCHECK — Post For Post

Episode 19. Subject: `D:\Projects\mycroft` @ **`faa9a33`**, branch
**`feat/retail-anxiety-index-step4`**, pushed and contained in origin.

**Title policy, set this week:** the weekly reel reports what was built. The
title names the accomplishment; verification detail belongs in the body (B09).

---

## The accomplishment, verified independently

The original workflow's two cleaning nodes were ported to Python. I compared the
port's output against the reference's record of the original's own node-1B
output, on the original's nine fields, in the original's order:

| set | original | port | same order | all 9 fields equal |
|---|---|---|---|---|
| clean | 24 | 24 | ✓ | **24 of 24** |
| defective | 10 | 10 | ✓ | **10 of 10** |

`original_fields` = `id, title, cleanTitle, subreddit, tickers, isQuestion,
wordCount, score, upvoteRatio`. Each verified record carries exactly those,
plus `_provenance` and `_quality`, which are additive.

The defective set reaches 10 posts with one of its three source files
unparseable — the port matches the original there too.

---

## Every hash, recomputed from git

`original-reference.json` records the SHA-256 of the workflow file and of all
six fixtures. I recomputed all seven with `git show` piped to `hashlib`:

| | result |
|---|---|
| workflow `workflow.json` | `1d63af0c0e195baff5…` — **match** |
| 6 fixture files | **6 of 6 match** |

The self-test additionally checks that this workflow hash equals the one step 1
recorded weeks ago (`reference: produced from the same workflow file step 1
hashes (SHA-256 matches)`), so editing the original breaks the parity check
loudly rather than silently changing the baseline.

---

## Verified, and on screen

| Claim | Beat | How checked | Result |
|---|---|---|---|
| Branch, HEAD `faa9a33`, pushed | meta | `git rev-parse`, `git branch -r --contains` | ✓ |
| Port output equals the original's, post for post | B05 | field-for-field comparison, above | ✓ 24/24, 10/10 |
| Record carries the original's 9 fields plus 2 | B01, B04 | `original_fields` + record keys | ✓ |
| Reference runs the original's 5 code nodes unchanged | B06 | `nodes_run` in the reference | ✓ all five named |
| 7 hashes recorded and correct | B06 | recomputed, above | ✓ 7 of 7 |
| Hash chains back to step 1 | B06 | self-test check, run here | ✓ |
| `"1.2k"` reproduced as null **and** flagged | B07 | self-test check `D07 reproduced as the original does it … AND flagged` | ✓ |
| 8 issues reported, at their named fields | B07 | self-test checks, one per defect | ✓ D05–D11, D14 |
| The manifest assigns exactly those 8 to step 4 | B07 | tallied the catalogue myself | ✓ exact match |
| Clean set reports none of them | B07 | `duplicates`, `filtered_out`, `flags` all empty on clean | ✓ |
| Self-test 114/114 | B09 | ran it | ✓ |
| Repository unchanged afterwards | B09 | `git status` | ✓ (the `.gitignore` edit predates this work) |
| 4 of 6 declared step scripts built | — | Script Locations against the tree | ✓ |

---

## Attributed, not reproduced — on screen in B08 and B09

- **The mutation run.** Eight bugs planted in a copy of step 4, all eight caught
  — including a "well-meant improvement" that deduplicates the id-less pair and
  merges subreddits alphabetically. Reproducing it means writing a mutated copy
  of the step into the tree, so it was not rerun. **The commit's word.**
- **`npm run verify`.** Conformance compiles Python and would leave
  `__pycache__` in a tree this series keeps read-only.

---

## My own error, third week running

I guessed the output field names before reading the schema — looking for
`records` and `verified` — and got zero matches, which briefly produced a
**parity failure on screen that was entirely my own doing**. The real key is
`verified_records`, and the authoritative field list is in `original_fields`.

The same class of mistake appeared in episode 17 (comparing whole files instead
of the `records` field) and episode 18 (guessing `parse_errors` as a top-level
key). The fix is the same each time: print the keys before comparing anything.
It is on screen in B09 because three repetitions makes it a habit worth naming.

---

## Recorded, not shown

- The reference reads one quarantined file — the original workflow — which the
  maintainer allowed; nothing in the pipeline runs it.
- `freshness_window_is` records "a fixture assumption, not a recipe decision",
  which is why D09's staleness flag is labelled as an assumption in the data.
- The self-test now runs 114 checks (80 last episode + 34 new).
