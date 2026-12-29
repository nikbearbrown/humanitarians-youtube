# Sources: Zero Errors in Fifty: What a Clean Check Proves.

Every project number was counted on 28 Dec 2026 from the frozen data (manifest commit `bb05904`).

| On screen | Value | Source |
| --- | --- | --- |
| 50 values, 14 concepts, 0 mismatches | 50 of 50 match | `docs/audit-week-4.csv`: one value per firm, with the link to each filing and the verdict |
| 95% ceiling with 0 errors in n checks | 50: 5.8%; 149: 2.0%; 299: 1.0% | `1 - 0.05 ** (1 / n)`; the shortcut is `3 / n` |
| 2% error rate passes 50 checks 36% of the time | 36.4% | `0.98 ** 50` |
| 6% error rate passes 5% of the time | 4.5% | `0.94 ** 50`, rounded up |

Concept: the rule of three is described in Hanley and Lippman-Hand, "If nothing goes wrong, is everything all right?", *JAMA*, 1983.
