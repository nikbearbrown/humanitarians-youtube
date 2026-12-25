# FACTCHECK — research-assistant-part-7-short

Status: checked 2026-10-30 by Claude; every claim restates a row of the parent `../FACTCHECK.md`; signed off by Rishabh.

| Beat | Claim | Verdict | Parent row |
|---|---|---|---|
| S00 | A working pipeline rebuilt by hand without migrations | PASS | 1 |
| S01 | Every table is a copy of arXiv; drop + re-ingest in minutes | PASS | 2 |
| S02 | Alembic cost a container, a review and an image rebuild per change | PASS | 3 |
| S03 | Every entry point creates missing tables; schema change = drop, rebuild, re-ingest; migrations return when data is expensive to recreate | PASS | 3, 4 |
| S04 | The reset exposed two lost fixes, incl. tests never committed | PASS | 6 |
| S05 | arXiv sends errors with an XML header; the fake lacked it; fixed | PASS | 8 |
| S06 | Docling only in Airflow; API image 10.5 GB (unsaved Dockerfile) → 416 MB | PASS | 10 |
| S07 | Restart ≠ rebuild: the API copies its code; only a rebuild brought the new columns | PASS | 11 |
| S08 | Outro pointer to the full version | EXEMPT | — |
