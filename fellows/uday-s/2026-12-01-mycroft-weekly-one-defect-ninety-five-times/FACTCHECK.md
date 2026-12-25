# FACTCHECK — One Defect, Ninety-Five Times

Episode 15. Subject: `D:\Projects\mycroft` @ **`3afab8c`**, branch
**`feat/check-gate-tests-that-cannot-fail`**, pushed and contained in origin.

## What was run, and what was not

`snickerdoodle check --all` **was** run. Before running it I read the CLI's
source: its only two write calls — `fs.mkdirSync` and `fs.writeFileSync` — are
both inside `cmdGate`, so `check` reads and prints and touches nothing. That is
the same basis on which earlier episodes ran it.

**Not run:** `npm run verify` (conformance compiles Python and would leave
`__pycache__`), `snickerdoodle gate`, `snickerdoodle run`. The commit's claim
that `npm run verify` passes is therefore **attributed, not reproduced**, and
does not appear on screen as a figure.

---

## The independent reimplementation — the reel's main evidence

The four shapes were rewritten **in Python, from the commit's prose
description**, and run over all 97 recipes read out of git with `git show`. This
is a separate implementation, not a re-print of the tool's output.

| | my Python detector | `snickerdoodle check --all` |
|---|---|---|
| recipes with lifecycle frontmatter | 97 | 97 |
| recipes with ≥1 flagged gate test | 95 | 95/97 |
| **total flagged gate tests** | **473** | **473** (378 + 95) |
| `\|\| true` | 95 | — |
| `find … -exec … \;` | 95 | — |
| self-grep | 188 | — |
| placeholder | 95 | 95 `cannot-pass` |
| cannot-fail subtotal | 95+95+188 = **378** | **378** |

Both arrive at 473 with the same split. `scenariostresstestingagent` flags gates
**1, 3, 4, 5, 6** and `market-sentiment-analysis-part-1` flags gates **1, 3, 6**
— both exactly as the commit states, including that market-sentiment's gates 4
and 5 are **not** flagged.

---

## Verified, and on screen

| Claim | Beat | How checked | Result |
|---|---|---|---|
| Branch, HEAD `3afab8c`, pushed | meta | `git rev-parse`, `git branch -r --contains` | ✓ |
| 97 recipes | B06 | status frontmatter sweep | ✓ (99 `.md`; `README.md`, `_shared.md` are not recipes) |
| 95 of 97 recipes affected | B06 | independent recount | ✓ |
| 494 total defects | B06 | `check --all` header line | ✓ verbatim |
| 473 gate findings; 378 + 95 | B06, B08 | per-recipe tally + independent recount | ✓ both agree |
| `-exec … \;` exits 0 on a broken file; `{} +` exits 1 | B05 | scratch repro, one invalid JSON | ✓ 0 and 1 |
| Unquoted `[DATE]` is a one-character class | B05 | scratch repro | ✓ exit 1; after creating `agent-D.json`, exit 0 |
| The tool prints the template reframe | B06 | `check --all` output | ✓ quoted verbatim |
| Two promoted recipes flagged | B07 | independent recount | ✓ gates as stated |
| Both sign-offs checked gate substance by hand | B07 | RUN_LOG entries, both promotions | ✓ |
| `check` not in CI, hooks, or `npm run verify` | B09 | `package.json`; `git grep` over `.github`, `.husky` | ✓ verify = conformance + manifest-check |
| `package.json` ends `postsvg-to-png` in `\|\| true` | B09 | `git show 3afab8c:package.json` | ✓ verbatim |
| Detector correct on all 7 "left alone" cases | — | re-ran each against my implementation | ✓ all clean |
| Detector catches all 4 broken shapes | — | same | ✓ all flagged |

---

## Did NOT reproduce — both on screen in B08

### 1. "15 defects to 494" does not add up

The commit frames the change as going *from 15 defects to 494*. 494 is correct
and reproduces. But the new gate findings are 473, so the non-gate defects now
total **494 − 473 = 21**, not 15.

The "15" comes from an earlier `status.md` line (5 in `gru.md`, 10 undocumented
flags in `portfolio-price-fetcher.md`). A per-kind tally at `3afab8c` shows
`built-not-documented` now at 16 rather than 10, among others. So the baseline
moved for reasons **this commit did not cause**, and the before/after framing
compares against a stale number.

### 2. A latent false positive on a bare `[TODO]`

`PLACEHOLDER = /\[[A-Z][A-Z_]*\]/` is matched against the **whole test text**,
not only against path-shaped tokens. Consequences:

- `[TODO: DEV]` does **not** match (colon and space) — correct, and this is the
  form the repository actually uses.
- A bare `[TODO]` **does** match, and would be reported `cannot-pass` with the
  message "names a path with the literal placeholder" — even when it is a search
  pattern rather than a path.

Checked across every gate test at `3afab8c`: the only placeholder present is
`[DATE]`, appearing **190 times** (two per gate-6 test, reported once per gate).
No bare `[TODO]` exists. So this is a **trap, not a wrong answer**, and B08 says
exactly that.

---

## Recorded, not shown

- **Two recipes carry no gate-test defect, not one.** `check --all` reports "1
  recipe with no defects" (`contradiction-detection-agent`), which is about
  *overall* cleanliness. My recount finds a second recipe with no *gate-test*
  defect: `gru.md` — but only because its "Phase Gates" section is an unfilled
  template (`Test: [exact command…]`, no backticks), so no test is parsed, and
  it carries other defects. Both statements are true at different scopes; the
  reel uses the commit's framing and this file records the nuance.
- 578 gates parsed across 97 recipes (96 × 6, plus `gru.md`'s 2 template lines).
- `missing_fields` / step-name rows in the per-recipe output are step names, not
  defects; an early tally of mine over-counted by matching them, and the figure
  on screen comes from the per-kind totals instead.
