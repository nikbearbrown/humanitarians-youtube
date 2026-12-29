# Sources: Pipeline-Induced Alpha, Week 4.

Every project number was counted on 28 Dec 2026 from the frozen data (manifest commit `bb05904`).

| On screen | Value | Source |
| --- | --- | --- |
| 40 tags, 5.7 M facts, 4,366 firms | 5,674,840 rows; 40 tags | `pit_facts` |
| 190,733 snapshots | 190,733 | `fundamentals_as_of` |
| Atmos Energy total assets at 30 Sep 2010 | $6,763,791,000 (10-K, 2010-11-12); $6,763,791 (10-Q, 2011-02-09); $6,763,791,000 (10-Q, 2011-05-05) | `raw_facts`, cik 731802, tag Assets |
| About ten thousand values, more than twelve hundred companies | 10,501 at 1,225 firms | versions that change the previous value of the same period by 500 times or more |
| 50 values, 14 concepts, 0 mismatches | 50 of 50 match | `docs/audit-week-4.csv`: one value per firm, with the link to each filing and the verdict |
| 95% ceiling with 0 errors in n checks | 50: 5.8% | `1 - 0.05 ** (1 / n)`; the shortcut is `3 / n` |
