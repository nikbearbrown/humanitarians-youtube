# FACTCHECK — Fifty Either Way

Episode 16. Subject: `D:\Projects\mycroft` @ **`2aa82a3`**, branch
**`feat/retail-anxiety-index-week1`**, pushed and contained in origin.

## What was run, and what was not

Two things were executed, both checked before running:

1. **The recipe's own self-test** (`retail-investor-anxiety-index-self-test.py`).
   Its docstring states: "Creates and removes a temporary directory outside the
   repository. Writes nothing in the repository. No network calls." Every write
   in it targets a temp copy. **Result: 30/30.** `git status` afterwards showed
   the tree unchanged — the one modified file, `.gitignore`, was already
   modified before this session's work began and is not mine.
2. **My own copy of the aggregator's two fallback lines**, pasted into a
   scratch file outside the repository and run with node. Nothing from mycroft
   executed there.

**Not run:** `npm run verify` (conformance compiles Python and would leave
`__pycache__`), `snickerdoodle run`, `snickerdoodle gate`. The commit's claim
that verify passes over 1,996 files is **attributed, not reproduced**, and is
not shown as a figure.

---

## The finding, reproduced

The original workflow's Signal Aggregator, verbatim (lines 67–82):

```js
const averageAnxietyScore = scoredPosts.length
  ? Math.round(scoredPosts.reduce((s, p) => s + p.finalScore, 0) / scoredPosts.length)
  : 50;

const avg = arr =>
  arr.length ? Math.round(arr.reduce((s, v) => s + v, 0) / arr.length) : 50;
```

Copied into a scratch file and run on three cases:

| case | `subredditScores` | `postCount` |
|---|---|---|
| A — stocks has **zero** posts | `{wallstreetbets: 46, investing: 54, stocks: 50}` | 2 |
| B — stocks **measured** at 50 | `{wallstreetbets: 46, investing: 54, stocks: 50}` | 3 |
| C — every source failed | `{wallstreetbets: 50, investing: 50, stocks: 50}` | 0 |

**A and B produce byte-identical `subredditScores`.** 50 is simultaneously the
midpoint of the scale and the no-data default, so the field cannot distinguish
them. In case C a total collapse reports as perfectly neutral.

---

## Verified, and on screen

| Claim | Beat | How checked | Result |
|---|---|---|---|
| Branch, HEAD `2aa82a3`, pushed | meta | `git rev-parse`, `git branch -r --contains` | ✓ |
| Clean set: 24 posts, 8 per subreddit | B06, B09 | counted children in all three clean files | ✓ 8/8/8 |
| Fictional tickers FAKEA–FAKEE | — | manifest `tickersBySubreddit` | ✓ |
| 15 planted defects, D01–D15 | B08, B09 | manifest `defects` | ✓ 15, ids D01…D15 |
| Each defect names a step **and** an output field | B08 | `expected_detection.step` + `.output_field` on all 15 | ✓ none missing |
| Defects due at steps 3 / 4 / 5 = 5 / 8 / 2 | B08 | tally over the catalogue | ✓ |
| Clean set index 50 over 24 posts | B06 | manifest `original_behaviour.sets.clean` | ✓ `anxietyScore: 50` |
| Defective set index 50 over 10 posts | B06 | manifest `original_behaviour.sets.defective` | ✓ `anxietyScore: 50` |
| Defective set: 2 of 3 files readable | B06 | manifest `files_unreadable` | ✓ one truncated file |
| 15 in → 12 after 1A → 10 after 1B | B07 | manifest `children_in` / `after_1A` / `after_1B` | ✓ |
| Drops are unreported by 1A and 1B | B07 | manifest `dropped_by_1A` / `dropped_by_1B` + defect notes | ✓ |
| `"1.2k"` becomes `null` silently | B07 | defect D07 | ✓ verbatim |
| `YOLO` and `WSB` extracted as tickers | B07 | defect D12 + manifest `tickersBySubreddit` | ✓ both present |
| D01 is genuinely unparseable | B09 | extracted the file, parsed it | ✓ 144 bytes, unterminated string |
| Run envelope: sample, frozen clock, no live calls | — | `run-envelope.json` | ✓ `2026-12-08T12:00:00+00:00`, `live_calls_approved: false` |
| 1 of 6 declared step scripts exists | B09 | each path in Script Locations against the tree | ✓ only `verify-provenance` |
| Self-test 30/30 | B09 | ran it | ✓ |

---

## Two corrections to the commit message — both on screen in B09

### 1. Six breaks, seven assertions

The commit says the self-test has "six deliberate breaks". The source carries
exactly six numbered `# Break N` comments — but the run prints **seven** lines
labelled `break:`, because **break 5 is asserted two ways**: `--sample` with a
*live* envelope, and `--sample` with *no* envelope.

Six breaks is right. Seven checks concern them. The reel states the distinction
rather than repeating either number alone.

### 2. "82 recipes nobody had begun" is bounded, not reproduced

The commit's 82 is a conjunction: no step script **and** no commit beyond
repo-wide sweeps **and** no data **and** no RUN_LOG entry **and** no branch.

I reproduced only the script half, over all 97 recipes at the parent commit:

| | recipes | none of their declared steps built | at least one |
|---|---|---|---|
| before `2aa82a3` | 97 | **91** | 6 |
| after | 97 | 90 | 7 |

91 ≥ 82, so the figures are consistent — the other nine presumably have data, a
log entry or a branch despite having no script. But **82 is not a number I
showed**, and B09 says so.

---

## Recorded, not shown

- **15 scripts already carry this recipe's prefix** under `scripts/tools/`
  (`keyword-pre-scorer`, `claude-1…5`, `anthropic-model-1…5`, and others). They
  are node-named artefacts of an earlier repo-wide sweep, **not** the recipe's
  declared steps. "1 of 6 steps built" is about the six paths in the recipe's
  Script Locations table, and that is what B09 shows.
- **D01's error position differs by reader.** The manifest records "position 144
  (line 1 column 145)"; my Python reports "line 1 column 115 (char 114)". The
  file is unparseable either way; the exact offset depends on the decoder, so no
  position appears on screen.
- The original's model is named in the workflow as `claude-sonnet-4-20250514`,
  via n8n's credential store, with no real credentials in the file. Not shown —
  the reel makes no claim about the model, because sample mode made **zero**
  model calls and every post's final score is just its keyword score.
- The commit records an assumption a human must confirm (the 48-hour freshness
  window is the corpus's, not the recipe's) and a list of what the corpus does
  **not** cover, including non-numeric model scores turning the whole average
  into NaN. Both are good practice; neither is a figure, so neither is shown.
