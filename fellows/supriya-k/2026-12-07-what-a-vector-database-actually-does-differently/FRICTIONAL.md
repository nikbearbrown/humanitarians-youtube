# FRICTIONAL.md -- Week 19: What a Vector Database Actually Does Differently

**Date:** 2026-12-07
*(Written retrospectively on 2026-12-06.)*

**What I worked on:** The retrieval layer underneath RAG: what a vector
database actually does, mechanically, compared with a regular SQL
database. Same brief as the last five weeks: no unexplained jargon, no
dumbed-down ideas. The demo had to be real -- a real SQL query and a real
vector search on the same documents, with the real embeddings and scores
on screen rather than an invented picture of "closeness".

**What I tried, and what I expected:** Expected the contrast to be easy
to show: SQL finds nothing because no word matches, and the vector
search finds the right answer. I also expected to need a separate vector
database product to show the second half.

**Where it resisted:** The setup resisted first. The embedding model
(all-MiniLM-L6-v2) was already on the machine and runs fully offline, but
of the Pythons installed, only one could load SQLite extensions, so the
demo runs in its own small environment. That extension, sqlite-vec, meant
no separate product was needed: the text and the 384 numbers for each
note sit in the same SQLite row, so both searches really run on the same
table. The contrast itself also needed testing before it could be
trusted. "Finds nothing" was true but flat, so I added a ninth note, "No
pets are allowed on the school bus", which SQL's letter-matching returns
for the question -- the wrong note -- while the vector search still ranks
the hamster-food note first (0.486 against 0.246). Testing also turned up
an honest limit: for a question no note answers, SQL correctly returns
nothing, but vector search still returns its closest row (0.286), so
closest is not the same as right. On sources, the semantic-search docs
page came back truncated, so its wording was checked against the page's
source on GitHub, and the HNSW paper's abstract doesn't actually state
the speed-for-accuracy trade, so that claim is cited to the pgvector docs
instead. In the build, the automated checks caught several layout
problems (numbers past the frame edge, a label sitting on a line), each
fixed and re-checked before rendering.

**What Claude contributed:** Checked what could run locally and free,
found the cached model, and proposed sqlite-vec so both searches share
one table. Ran the contrast before planning anything, then suggested the
"No pets" note to turn "finds nothing" into "finds the wrong thing", and
surfaced the field-trip limit from the real results. Replaced an asserted
explanation of the score with one computed on screen: multiplying the two
real lists and adding them gives 0.486, the same number the database
returned. Read the sources at the source and quoted them word for word,
and flagged where a source didn't say what it's usually cited for. I made
the calls: approve the nine notes and the stack, describe SQL as matching
"exact letters" since the query uses LIKE, use real numbers only with no
invented closeness diagram, keep the limit, scale and RAG beats, soften
"perfect for" to "right for" in the summary, accept the bitrates, and
sign off the pronunciation after listening.

**What I understand now, and what I still don't:** I understand now that
a regular database keeps the rows where a condition is literally true, so
it can only find the letters you typed, while a vector database stores a
list of numbers with every row -- made by a model trained so that texts
that go together get similar numbers -- and returns the rows whose numbers
sit closest to the question's. That's why it finds meaning with no shared
words, and also why it always returns something. I still don't
understand how real systems decide where to draw the line: how close is
close enough to count as relevant, rather than just the least far away.
