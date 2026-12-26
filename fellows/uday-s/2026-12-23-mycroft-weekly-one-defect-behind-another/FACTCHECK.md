# FACTCHECK — One Defect Behind Another

Episode 18. Subject: `D:\Projects\mycroft` @ **`5cbdda6`**, branch
**`feat/retail-anxiety-index-step3`**, pushed and contained in origin.

## What was run, and what was not

**Run:** the recipe's own self-test. Its docstring states it works in a temp
directory outside the repository and writes nothing inside it. **80/80.**
`git status` afterwards showed the tree unchanged; the one modified file,
`.gitignore`, predates this series' work and is not mine.

**Not run:**

- `npm run verify` — conformance compiles Python and would leave `__pycache__`.
- **The mutation run** (seven planted bugs, all caught). Reproducing it means
  writing a mutated copy of the step into the tree.
- `snickerdoodle run`, `snickerdoodle gate` — both write.

Both unreproduced claims are **attributed to the commit** and B09 says so on
screen.

---

## The catalogue contract, checked independently

Episode 16's corpus recorded 15 defects, each naming the step and output field
that must catch it. Reading that manifest at this commit:

| manifest says step 3 | output field it demands | step 3 reported |
|---|---|---|
| D01 unparseable_file | `parse_errors` | ✓ at `(whole file)` |
| D02 malformed_row | `shape_errors` | ✓ at `data.children[2]` |
| D03 missing_required_field | `missing_fields` | ✓ at `data.children[3].data` |
| D04 missing_required_field | `missing_fields` | ✓ at `data.children[4].data` |
| D15 count_mismatch | `record_count` | ✓ `declared 8`, `posts_found 7`, `count_matches_declared false` |

**The manifest assigns exactly those five to step 3, and step 3 reports exactly
those five.** Nothing belonging to steps 4–5 appears, and the output carries a
`deferred_to_later_steps` field naming the six checks it is not doing.

---

## The withholding rule, from the output itself

`sample-001-defective/reddit-investing.json`, `shape_validation.missing_fields`:

| field | locator | reason | `row_withheld` |
|---|---|---|---|
| title | `data.children[3].data` | blank | **true** |
| id | `data.children[4].data` | key_absent | **false** |
| id | `data.children[5].data` | key_absent | **false** |

Same finding type, opposite decision. The blank title is withheld because
nothing downstream can score it; both id-less posts are kept because **D06 is
that those two are duplicates**, and duplicates are step 4's job. Withholding
them would have made step 4 report clean.

Totals: defective set **15 found, 13 promoted, 2 withheld** (the no-data-object
post and the blank-title post). Clean set **24 found, 24 promoted, 0 withheld,
no findings** — all verified from the output files.

---

## Verified, and on screen

| Claim | Beat | How checked | Result |
|---|---|---|---|
| Branch, HEAD `5cbdda6`, pushed | meta | `git rev-parse`, `git branch -r --contains` | ✓ |
| Five defects caught at their named fields | B05 | manifest vs output, above | ✓ |
| Manifest assigns exactly five to step 3 | B05 | tallied the catalogue | ✓ |
| 15 found / 13 promoted / 2 withheld | B06 | `shape_validation` across both defective files | ✓ |
| Both id-less posts promoted | B06 | `row_withheld: false` on both | ✓ |
| `deferred_to_later_steps` names six checks | B07 | the field itself | ✓ |
| "Their absence above is not a finding." | B07 | `validate-audit.md` | ✓ verbatim |
| The audit refuses to say pass | B07, B09 | read, not counted — see below | ✓ |
| 24 of 24 promoted posts identical to source | B08 | compared verified records against raw ingested posts, field for field | ✓ **0 differences** |
| `"1.2k"` still a string in the verified layer | B08 | located post `dw3`, `score` is `str` | ✓ |
| Self-test 80/80 | B08 | ran it | ✓ |
| Halts on the defective set after reporting | B08 | self-test check `halts (status stop) …` | ✓ |
| 3 of 6 declared step scripts built | — | Script Locations against the tree | ✓ |

---

## B09: two errors of mine

### 1. I counted a word instead of reading it

To test "the audit never says pass" I grepped for `pass`. **One hit in each
audit file** — which read like a contradiction of the commit.

Reading the hit settles it. It is:

> "This audit reports what step 3 found. It does not say pass; whether the
> result is adequate is the human decision at gate 3."

The only occurrence of the word is the sentence declaring that it does not say
it. **Counting would have reported a defect that does not exist**, and the reel
shows that rather than quietly fixing it.

### 2. I guessed the schema twice, wrong both times

My first tally looked for `parse_errors`, `shape_errors`, `missing_fields` and
`record_count` as **top-level** keys, and for `records_found` / `withheld`.
They live under `shape_validation`, with different names. Both guesses returned
empty structures that I could have read as "no findings reported".

The fix both times was to print the actual keys first. The same error class as
episode 17's whole-file comparison, which is why it is on screen again.

---

## Recorded, not shown

- The self-test now runs 80 checks (51 last episode + 29 new), and 18 of its
  assertions are labelled `break:` across all three steps. The commit makes no
  break-count claim for step 3, so the counting convention noted in episodes 16
  and 17 does not arise here.
- The step writes only under `data/verified/` — one of the 80 checks.
- No written file has CRLF line endings — another of the 80.
