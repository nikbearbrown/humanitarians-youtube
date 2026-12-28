# FACTCHECK — It Arrives Still Wrong

Episode 17. Subject: `D:\Projects\mycroft` @ **`fc94c49`**, branch
**`feat/retail-anxiety-index-step2`**, pushed and contained in origin.

Dating: the commit is 2026-12-15 and the deliverable is named for that date, as
every episode in this series has been. The build ran across the 15th and 16th.

Title note: the working title was "Transport, Do Not Repair". That title and
slug were already used by the delivered 2026-09-03 episode, so this one was
retitled. See `LOST-SOURCES.md` in that folder for what the collision cost.

## What was run, and what was not

Two things were executed, both checked before running:

1. **The recipe's own self-test.** Its docstring states it works in a temp
   directory outside the repository and writes nothing inside it. **51/51.**
   `git status` afterwards showed the tree unchanged; the one modified file,
   `.gitignore`, predates this series' work and is not mine.
2. **`snickerdoodle check retail-investor-anxiety-index`** — read-only;
   established in episode 15 by reading the source that both of the CLI's write
   calls live in `cmdGate`.

**Not run:** `npm run verify` (conformance compiles Python and would leave
`__pycache__`), `snickerdoodle run`, `snickerdoodle gate`. The commit's claim
that verify passes is **attributed, not reproduced**, and is not shown.

---

## The transport claim, checked three ways out of git

| check | method | result |
|---|---|---|
| the 5 readable listings | `git show` both the fixture and the ingested file; compare the ingested `records` field against the whole fixture body | **5 of 5 identical** |
| the truncated D01 file | `git show` both; SHA-256 each | **identical** — `05008244baefcc10…` both ends |
| defect D15 | read `source_declared_record_count`, count `records.data.children` | **declares 8, holds 7** |

**A first pass got this wrong.** Comparing whole files showed DIFFER on all
five, and I nearly reported that as contradicting the commit. The ingested file
wraps the listing in a provenance envelope — `_provenance`, `fetched_at`,
`source_declared_record_count`, `recount_performed` — with the listing body
under `records`. "Content-identical" is a claim about `records`, and against
`records` it holds exactly. Recorded here because the error was mine.

Alongside D15 the ingested file carries `recount_performed: false` and
`recount_note: "Deliberately absent. Recounting and comparing against
source_declared_record_count is step 3."`

---

## Verified, and on screen

| Claim | Beat | How checked | Result |
|---|---|---|---|
| Branch, HEAD `fc94c49`, pushed | meta | `git rev-parse`, `git branch -r --contains` | ✓ |
| 5 readable listings carried identical | B05 | above | ✓ |
| D01 byte-identical | B05 | SHA-256 both ends | ✓ |
| D15 declares 8, holds 7, not recounted | B04, B05 | above | ✓ |
| 7 outside connections: 3 available, 4 approval-required | B06 | `source-check.json`, `state` tally | ✓ 3 / 4 |
| `credential_values_read: false` | B06 | top-level field | ✓ |
| Only whether each env var is set | B06 | `credential_env_set`, boolean | ✓ |
| The Supabase key is typed into the node | B07 | the original workflow's `Insert to Supabase` headers | ✓ `apikey: YOUR_SUPABASE_ANON_KEY`, `Authorization: Bearer …` |
| The finding cites the recipe's stop condition | B07 | `credential_findings[0].recipe_stop_condition` | ✓ quoted in the output |
| Not escalated, with a reason | B07 | `applies_now: false` + `why_not_now` | ✓ placeholder; never run in sample mode |
| Self-test 51/51 | B08 | ran it | ✓ |
| "every listing transported unchanged" is a check | B08 | in the run output | ✓ |
| "a rerun produces byte-identical files" is a check | B08 | in the run output | ✓ |
| Frozen clock `2026-12-08T12:00:00+00:00` | B08 | `fetched_at`, `checked_against_clock` | ✓ not the run date |
| 2 of 6 declared step scripts built | — | Script Locations against the tree | ✓ steps 1 and 2 |
| Recipe declares only `--sample` for this step | — | Step Commands table | ✓ |

---

## B09: one counting convention, one non-finding

### Six breaks, five numbered

The commit says "six deliberate breaks" for step 2. The step-2 block carries
five numbered `# Break N` comments; **Break 4 is asserted two ways** (no
envelope, through the step and through the runner), so it produces **six**
`break:` assertions.

File-wide: 11 `# Break N` comments (labels 1–5 twice, 6 once) and 13 `break:`
assertions — 7 from step 1 (verified in episode 16) and 6 from step 2.

Episode 16 found the same shape. **Two weeks running makes it a convention, not
a slip,** and the reel says so rather than calling it an error.

### `--input` and `--output` — a defect that wasn't

Step 2 declares `--input` and `--output` via argparse; the recipe lists only
`--sample`. Episode 15 established that `check` reports exactly this as
`built-not-documented`, so I expected it.

`check` reports **5 defects, none of them that** — all five are the template
gate-test defects from episode 15 (gates 1, 3, 4, 5 cannot fail; gate 6 cannot
pass).

The source explains it: `const PLUMBING = new Set(['--input', '--output',
'--help']);` at line 555, with `if (PLUMBING.has(f)) continue;` in the
comparison loop. Exempt **by design**. On screen as a non-finding.

---

## Recorded, not shown

- The commit lists "the five model calls, the Supabase write, the chart URLs and
  the webhook replies" as approval-required. In the ledger those are **4 rows**,
  the five model calls collapsed into one (`Claude 1-5 (Anthropic Model 1-5)`).
  4 categories, 4 rows — consistent; the reel shows the rows.
- `handoff_condition_met: true` against "every source is available, skipped with
  a reason, or approval-required". Checked, not shown.
- The mutation run (six planted bugs, all caught) is the commit's claim and was
  **not** reproduced — that would mean writing a mutated copy of the step. The
  self-test's six break checks cover the same ground and were run.
