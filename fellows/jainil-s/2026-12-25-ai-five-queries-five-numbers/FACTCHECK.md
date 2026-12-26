# FACTCHECK — Five Queries, Five Numbers

Every claim that reaches the screen or the narration, with its verdict and
its source. A claim that cannot be sourced is cut, not softened.

Primary source: `query_spread_evidence.py`, seed `20261225`, **numpy only —
no pandas, no database**. Re-running reproduces `query_spread_results.json`
byte-for-byte.

---

## What this reel is, and is not, about

**It is about definitional disagreement over a frozen table.** Nothing is
revised, nothing arrives late, no number changes after it is computed. Five
people read the same unchanging rows and get five different totals.

**It is not the 2026-09-18 argument** (`dae-the-numbers-arent-final-yet`),
which was about a metric being *revised over time* — real-time versus watch
page versus final report, and comparing a fresh number to a settled one.
That mechanism is deliberately excluded here: late-arriving data was
considered as a sixth query and **cut**, precisely because it is that reel.

## The five answers

One question: *"How many orders did we ship in November?"* over 120,000
orders.

| Query | The one decision it turns on | Answer |
|---|---|---|
| `status = 'shipped'` | a NULL status is not a shipment | **91,065** |
| local calendar | November where the warehouse is | 99,479 |
| UTC calendar | November by UTC | 99,516 |
| raw feed | count the rows the source sent | 101,556 |
| order lines | one row per line, not per order | **173,091** |

| Claim | Verdict |
|---|---|
| Spread of 82,026 orders | **Measured** — `spread_abs` |
| 90% of the smallest answer | **Measured** — 90.1%, `spread_pct_of_lowest` |
| Every query is correct | **By construction.** Each is the query you would write having been told one reasonable thing about the data. None contains an error |

## What each single decision is worth

Holding everything else at the UTC-calendar baseline of 99,516:

| Decision | Delta | % |
|---|---|---|
| calendar: local instead of UTC | **−37** | **−0.04%** |
| nulls: require `status = 'shipped'` | −8,451 | −8.49% |
| duplicates: keep the replayed rows | +2,040 | +2.05% |
| grain: lines instead of orders | **+73,575** | **+73.93%** |

## The calendar result is a null, and the reel says so

**This is the honest centre of the piece.** The timezone decision — the one
teams hold meetings about — is worth **37 orders out of 99,516**.

| Claim | Verdict |
|---|---|
| Only 1.2% of rows change month when the clock changes | **Measured** — 1.22%, `pct_crossing_a_day_boundary_on_tz` |
| Those rows cancel out | **Measured, and explained**: orders leaving November at one boundary are replaced by orders arriving at the other |
| **It would not cancel on a table with a month-end spike** | **Stated, NOT measured.** This is a reasoned limitation, not a result. The narration says "measure it rather than take my word for it" |

That last row matters. The reel makes a claim about data it did not test —
that a month-end volume spike breaks the cancellation — and it **labels that
claim as untested on screen**. It would have been easy to add a skewed
condition and measure it; it was not done, so it is not claimed.

## The table, for the record

| Fact | Value |
|---|---|
| orders | 120,000 |
| cancelled | 5.94% |
| NULL status | 7.96% |
| replayed by the source | 2.06% |
| mean lines per order | 1.74 |
| rows changing month on timezone | 1.22% |

All stipulated by the generator, not drawn from any real system. **The 74%
grain figure is a direct function of `mean_lines_per_order`** — a table
averaging 1.2 lines per order would show roughly 20% instead. The *direction*
and the *dominance* generalise; the exact percentage does not.

## What was deliberately cut

- **Late-arriving and revised data.** It is the 2026-09-18 reel.
- **A sixth query using a different fiscal calendar.** Real, common, and one
  variant too many for the running time.
- **Any claim about which answer is "right".** The reel's position is that
  the question is underspecified, not that one query wins.
- **Any real dashboard, tool or vendor.** Nothing here names a system.
- **Any claim about how often this happens in practice.** Not measured.

## Assumptions stated rather than hidden

- **Orders are spread uniformly through time**, which is what makes the
  calendar effect cancel. Named on screen.
- **One question, one month, one table.** Real disagreements compound across
  joins of several tables.
- **The five queries are a chosen five.** There are more defensible readings
  than five; these are the ones that fit in a reel.

## Scope

Synthetic and frozen. The mechanism is general; every percentage is this
table's.
