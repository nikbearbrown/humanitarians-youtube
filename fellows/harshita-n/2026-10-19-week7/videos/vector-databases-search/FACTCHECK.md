# FACTCHECK — vector-databases-search

Status: **GATE F — PASS.** This reel makes a real, substantive claim
about why vector databases exist and how their search problem differs
from a regular database's — this gets a genuine accuracy pass, not just
a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Once everything's converted into embeddings, just rows of numbers, you still need somewhere to actually store and search millions of them, fast. That storage and search problem is exactly what a vector database is built to solve." | ✓ PASS — accurate, standard industry framing | Accurate: embeddings by themselves are just numeric vectors; a vector database is a purpose-built system for storing large collections of them and performing fast similarity search over them at scale — a standard, widely-documented category of infrastructure in AI product stacks | — |
| 2 | B02 | "A regular database is built to find exact matches — give it an ID, it returns one row. A vector database is built to find 'close enough' matches, across millions of items, in milliseconds. That's a fundamentally different search problem." | ✓ PASS — accurate, a well-established distinction | Accurate: traditional databases are optimized for exact-match or range lookups (e.g., by primary key or indexed field); vector databases are optimized for approximate nearest-neighbor search — finding the vectors closest to a query vector by some distance metric, across potentially millions of items, within tight latency budgets. This is a standard, well-documented architectural distinction in information retrieval, not a speculative or obscure claim. Correctly uses "close enough" to gesture at approximate (not always exhaustively exact) nearest-neighbor search, which is how most production vector databases operate for speed | — |
| 3 | B03 | "Every instant 'you might also like' result is really a nearest-neighbor search happening in real time, underneath the interface." | ✓ PASS — a fair, accurate generalization | Accurate as a general statement about how recommendation-style features are commonly implemented when powered by embeddings — correctly frames it as what's happening "underneath," not a claim about every single recommendation system in existence (some use other methods) | — |
| 4 | B04 | "Vector Databases: Where 'Similar to This' Actually Gets Searched." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. The core claims (vector databases solve the storage+fast-search
problem for embeddings; this is a distinct search problem from exact-
match lookup, served via approximate nearest-neighbor search) are
standard, well-established infrastructure concepts, not obscure or
speculative claims. No specific product, vendor, or real measured scale
is cited anywhere in the script or visuals — the "id = 42" example and
the illustrative embedding-count are generic, schematic placeholders, not
a real system's actual schema or benchmark.

## Terminology note (not a correction, for reference)

The script avoids technical terms like "approximate nearest neighbor
(ANN)," "cosine similarity," or specific indexing algorithm names (e.g.
HNSW, IVF), using plain-language glosses ("close enough matches,"
"millions compared, in milliseconds") instead. This keeps the explanation
accurate at the conceptual level a general, AI-curious audience needs,
without requiring familiarity with information-retrieval algorithm
internals.
