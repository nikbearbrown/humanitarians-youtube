# Five Queries, Five Numbers

**Track:** educational (STEM / AI) · **Week ending:** 2026-12-25 ·
**second explainer of the week**

> Five analysts write five correct queries against one frozen table and get
> five different totals. The number is not a property of the data. It is a
> property of four decisions nobody wrote down.

Two cuts delivered separately: a 16:9 master at 3840×2160 and a 9:16 Short at
2160×3840, both 2:45.5. **No video files are in this repo** — this is the
record of how they were built and why each claim holds.

## The argument

One table of 120,000 orders. One question: *"How many orders did we ship in
November?"*

| Query | The decision it turns on | Answer |
|---|---|---|
| `status = 'shipped'` | a NULL status is not a shipment | **91,065** |
| local calendar | November where the warehouse is | 99,479 |
| UTC calendar | November by UTC | 99,516 |
| raw feed | count the rows the source sent | 101,556 |
| order lines | one row per line, not per order | **173,091** |

Spread: **82,026 orders — 90% of the smallest answer.** Nobody has made a
mistake. Every one of those is the query you would write having been told one
reasonable thing about the data.

### Which argument was worth having?

Change one decision, hold the rest at the UTC baseline of 99,516:

| Decision | Delta | % |
|---|---|---|
| calendar: local instead of UTC | **−37** | **−0.04%** |
| nulls: require `status = 'shipped'` | −8,451 | −8.49% |
| duplicates: keep the replayed rows | +2,040 | +2.05% |
| grain: lines instead of orders | **+73,575** | **+73.93%** |

**The timezone decision is worth 37 orders out of 99,516.** It is also the
one every team holds a meeting about. Only 1.22% of rows change month when
the clock changes, and they cancel — orders leaving November at one boundary
are replaced by orders arriving at the other.

**What a row means is worth +74%, and nobody raises it.**

### The limit of that result, stated rather than buried

The cancellation is a property of a table where orders are spread evenly
through time. **If your volume spikes at month end it will not cancel.** That
case was **not measured**, and both the reel and this README say so instead
of letting a reasoned guess sit beside four measured figures.

## Reproduce it

```bash
python query_spread_evidence.py
```

Seed `20261225`, **numpy only — no pandas, no database**. Each query's logic
is written out as array operations with a comment naming the SQL it stands
for, so the semantics can be checked without trusting a query planner.
Re-running reproduces `query_spread_results.json` byte-for-byte.

## Beats

| # | Act | Scene | What it does |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | Finance says 91k, Ops says 173k. Which is wrong? |
| B01 | BLUF | `BrutalistHesitantWriter` | types **wrong**, deletes it, types **correct** |
| B02 | SETUP | `ClaudeBarChart` | The five answers, ascending |
| B03 | BODY | `PairedBars` | One decision at a time against one baseline |
| B04 | BODY | `CardSet` | The argument you have vs the one that matters |
| B05 | LAND | `StageRail` | The clock · the grain · the null rule · the dedup rule |
| B06 | HANDOFF | `ClaudeComposerAsk` | Ask your dashboard owner the same four questions |
| B07 | OUTRO | `HaiTitleOutro` | Title restate · @HumanitariansAI |

## Built for this reel

**Nothing new.** Two existing components gained a capability they were
missing, both backward-compatible: `PairedBars` could only print one decimal
place, so order counts rendered as `99516.0` (X18); and `StageRail`'s
`activeNote` could run off the right edge when the accented stage was the
last one (X19).

## Not the 2026-09-18 freshness reel

`dae-the-numbers-arent-final-yet` was about a metric being **revised** as data
settles. This table is **frozen** — nothing is revised and nothing arrives
late. A sixth query using late-arriving data was considered and **cut**
precisely to keep the two arguments apart.

## Honesty notes

- **The 74% grain figure is a direct function of 1.74 mean lines per order.**
  A table averaging 1.2 lines would show roughly 20%. The direction and the
  dominance generalise; the number does not.
- **The calendar null depends on orders being uniform in time**, which is
  stated on screen, and the month-end-spike case is explicitly untested.
- **No answer is called right.** The reel's position is that the question is
  underspecified, not that one query wins.
- **Five is a chosen five.** There are more defensible readings than these.
- **Nothing names a real system, vendor or dashboard.**
- **No claim about how often this happens in practice.** Not measured.

Full ledger in `FACTCHECK.md`, method and prior work in `SOURCES.md`, build
record in `FRICTIONAL.md`.
