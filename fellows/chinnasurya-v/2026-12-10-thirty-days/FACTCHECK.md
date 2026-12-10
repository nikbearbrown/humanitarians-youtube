# FACTCHECK — THIRTY DAYS

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | The question, retrieved passages and prior turns are sent to a third-party model provider | The tutor orchestrator in the textbook application builds the message list and calls the provider's chat completions endpoint |
| 2 | B03 | API data is not used to train the models by default | OpenAI's published API data usage policy |
| 3 | B04 | API inputs and outputs are retained up to 30 days for abuse monitoring, then deleted | OpenAI's published enterprise privacy and retention policy |
| 4 | B05 | There is no self-serve mechanism to delete that copy early | Same policy; deletion of the abuse-monitoring copy is not exposed to API callers |
| 5 | B06 | A school may share records with a contractor acting as a school official under its direct control | FERPA, 34 CFR 99.31(a)(1) |
| 6 | B07 | Zero data retention is available on request for eligible endpoints | OpenAI's published retention controls |
| 7 | B07 | Our own calls do not attach an end-user identifier to the request | The orchestrator sets no `user` field on the call |

**Scope, stated precisely.** This is not a claim that the provider mishandles
data, and the thirty-day window is published, bounded and purposeful. It is also
not unique to one vendor; most major providers retain for abuse monitoring by
default. The point is that a retention window you did not choose is still a
retention window you must disclose.

**Invented values: none.** No question, answer or identifier is drawn. The only
literal figure shown is the thirty days, taken from the published policy.

