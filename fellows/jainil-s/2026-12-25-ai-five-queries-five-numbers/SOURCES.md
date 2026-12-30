# SOURCES — Five Queries, Five Numbers

## Primary source: this reel's own measurement

`query_spread_evidence.py` — seed `20261225`, **numpy only**. No pandas, no
SQL engine, no downloads.

```bash
python query_spread_evidence.py
```

Writes `query_spread_results.json`. Every number on screen is read from that
file by `build_sheet.py`; none is typed by hand. Re-running reproduces the
file byte-for-byte.

**Why numpy and not a database.** The argument is about what five queries
*mean*, not about any engine's behaviour. Each query's logic is written out
explicitly as array operations with a comment naming the SQL it stands for,
so a reader can check the semantics without trusting a query planner. Nothing
here depends on a dialect.

What it builds: a frozen table of 120,000 orders carrying a shipped timestamp,
a warehouse UTC offset, a line count, a status that is sometimes NULL, and a
flag for rows the ingest replays. Then five readings of one question.

## Prior work this re-derives rather than cites

The reel cites nothing on screen. For the record, none of this is new:

- **Grain and fan-out** — that joining to a child table multiplies parent rows
  — is the oldest error in reporting SQL and appears in every dimensional
  modelling text; Kimball's *The Data Warehouse Toolkit* is the standard
  reference for declaring grain before anything else.
- **Three-valued logic**, where `NULL` is neither equal nor unequal to a
  value, is in the SQL standard itself. The `LEFT JOIN` then `WHERE` collapse
  to an inner join is its most common practical consequence.
- **Timezone boundary disputes** in reporting are universal and undocumented.

Nothing above was consulted to produce a number.

## Related work in this folder's own history

`dae-the-numbers-arent-final-yet` (2026-09-18) covered metric **revision** —
the same number changing as data settles. This reel covers **definition** —
different numbers from an unchanging table. Late-arriving data was considered
as a sixth query and cut to keep the two arguments separate.

## Components

Every scene is an existing composition. Nothing was built for this reel.

## Cost

$0.00. Kokoro `am_onyx` locally, Remotion locally, evidence in numpy.
