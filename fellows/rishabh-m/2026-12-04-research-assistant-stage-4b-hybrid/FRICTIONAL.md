# Frictional log — AI Research Assistant, Stage 4B (hybrid search)

## 2026-12-04 — keyword and vector search fused by rank, and a default chosen by a rule

- **Drive:** https://drive.google.com/drive/folders/1DCEPyckXR0Xifu1cIT4qdHeZZn1zYrWx
- **Evidence of commit:** [`9000af0`](https://github.com/RishabhHM/AI-Research-Assistant/commit/9000af0b81aabc2029175b52cea98f1ce40c2084)

**What I was working on.** Combining keyword and vector search: fusing them by rank, a `/search`
endpoint with three modes, tests for its rules, and a judged relevance check to decide the default.

**What I tried, and what I expected.**
- I expected to fuse inside OpenSearch with its native hybrid query.
- I expected a plain vector search to return ten different papers.
- I expected hybrid to win the relevance check clearly.
- I expected "default to hybrid" to be a one-line change.

**Where it resisted, and what I did next.**
- **Native hybrid fused chunks, not papers,** and with `collapse` added it silently ignored the collapse.
  I moved fusion into the app, at paper level: BM25 over papers plus k-NN over chunks collapsed to
  papers. The papers index stays, so the "retire the papers index" step disappeared.
- **Ten vector hits were only five papers:** one parsed paper owned three of the nearest chunks.
  Collapsing by paper, with `k` set to ten times the papers wanted, fixed it.
- **Paging over a window that grew with the offset** would rank page two over a different candidate set.
  Vector and hybrid now rank a fixed window of 100 papers and page through it.
- **Hybrid cleared the bar with no margin:** P@5 0.675 vs 0.625, exactly the +0.05 the rule asked for.
  I wrote the rule before scoring, so I followed it — and wrote down that the gain is modest.
- **Making hybrid the default broke two things.** `?sort=date` without a mode would have become a 422,
  and a model outage would have turned the default search into a 503. And FastAPI fills defaults before
  validation, so my "is the mode missing?" check never fired; `Field(default=None, validate_default=True)`
  with a field validator fixed it.

**What Claude contributed, and what I did with it.**
- **Brainstorming:** I worked out each step's reasoning by brainstorming it with Claude, then wrote the
  code myself.
- **Error handling, tests and checks:** Claude helped with error handling as we had agreed, with the
  mode tests, and with checking the logic before each commit.
- **Relevance judgments:** the seven new papers the modes surfaced were judged by Claude at my request,
  to save time, blind to which mode found them; I rechecked the judgments.
- Accepted:
  - **Fusion in the app, at paper level,** over OpenSearch's native hybrid.
  - **RRF with k = 60;** k = 20 changed nothing here.
  - **A decision rule written before scoring,** and following it.
  - **A visible fallback to bm25 only for the default;** an explicit mode stays a 503.
- Rejected:
  - **A silent fallback for every mode,** which would hide an outage behind worse results.
  - **Retiring the papers index:** BM25 over papers is half of the fusion.

**What I understand now, and what I still do not.**
- Understood:
  - Fuse at the level the user sees — papers, not chunks — and by rank, never by scores from different
    scales.
  - Agreement wins: a paper both searches find ranks above one that only one search finds.
  - Write the decision rule before the numbers, or the numbers will move the rule.
  - Prove a test catches its bug by breaking the code on purpose.
- Not understood / not verified:
  - Only 38 of 803 papers have body chunks, so body sections are under-measured.
  - Sixteen queries can't separate small differences; more queries are needed.
