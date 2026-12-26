# Frictional log — AI Research Assistant, Stage 3B (search)

## 2026-11-20 — `/search` with BM25, and a baseline measured instead of eyeballed

- **Drive:** https://drive.google.com/drive/folders/1lopNexZi4Dq6w49QvXoyxA_Vlbk94DHG
- **Evidence of commit:** [`578d8cd`](https://github.com/RishabhHM/AI-Research-Assistant/commit/578d8cd9e0a1f64b2022821bb4a7e32ab54983d5)

**What I was working on.** The search half of Stage 3: a query builder, the client's search method,
`GET /api/v1/search` with 422/503 handling, API tests, and a judged relevance check that sets the
baseline for Stage 4.

**What I tried, and what I expected.**
- I expected a date-only upper bound (`lte: "2026-09-04"`) to mean midnight and miss most of Sep 4.
- I expected every hit to come back with title and abstract highlights.
- I expected the starting boosts and no-fuzziness to need tuning once measured.

**Where it resisted, and what I did next.**
- **My date assumption was wrong, in a good way.** On the real index, `lte "2026-09-04"`, `lt "2026-09-05"`
  and `lte "2026-09-04||/d"` all counted 198: OpenSearch rounds a date-only upper bound to the end of the
  day. No `+1 day` workaround needed.
- **A field's highlight is missing when that field didn't match** (an author-only match has none), and
  `_score` only survives date sorting because it's the tie-breaker. The parser handles both; a live
  surname search confirmed the missing-highlight path.
- **Validator errors could have become 500s.** Using `SearchQuery` as the query-parameter model makes its
  `model_validator` errors 422s; tests check that `search()` is never called for bad input.
- **A small judged set can't separate close variants.** `equal_boosts` led by 0.03 P@5; I kept the
  baseline rather than tune to noise.

**What Claude contributed, and what I did with it.**
- **Brainstorming:** I worked out each step's reasoning by brainstorming it with Claude, then wrote the
  code myself.
- **Error handling, tests and checks:** Claude helped with error handling as we had agreed, with the
  API tests, and with checking the logic before each commit.
- **Relevance judgments:** I asked Claude to judge the 115 pooled papers, to save time, and I rechecked
  the judgments. Caveat: Claude also designed
  the variants. Mitigation: judged against each query's written need, title and abstract only, blind to
  which variant found a paper. 61 of 115 relevant. Re-judging is a `true`/`false` edit and a re-score.
- Accepted:
  - **GET, not POST**, and **503 only for "search isn't available"**, so a malformed query (our bug) stays
    a 500.
  - **Keeping the baseline settings** after the measurement.
- Rejected:
  - **Fuzziness**, which the course reference uses: it helped nothing and hurt "RAG".
  - **`title_heavy`** (worse on both metrics) and **`all_terms` as the default** (wrecks queries where
    papers say one term *or* the other).

**What I understand now, and what I still do not.**
- Understood:
  - Measure relevance before tuning it; a pooled, blind, need-based judgment set is cheap to build.
  - Filters belong in filter context: they decide *which* papers count, not *how well* they match.
  - Keyword search's real limits are acronyms and concepts, which is what Stage 4's vectors must fix.
- Not understood / not verified:
  - The judgments are Claude's, on 16 queries; more queries and human judgments are needed before small
    differences mean anything.
  - A `minimum_should_match` middle ground (e.g. 2 of 3 terms) is untested.
