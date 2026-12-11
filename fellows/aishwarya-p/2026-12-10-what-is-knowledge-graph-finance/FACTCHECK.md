# FACTCHECK — What Is a Knowledge Graph in Finance?

Scope: a STEM/AI concept video on knowledge graphs in finance. Every outside claim is checked against a primary or near-primary source, read on 2026-12-10. Illustrative graphs use generic labels (Company A, Supplier B, Bond X, Fund C) and are captioned as illustrative.
Method: each claim was checked against the source page. Where a page refused automated reading, that is noted, and the claim rests only on what could be read. One commonly repeated figure was dropped, and one count was made general so it won't go out of date.

| Beat | Claim | Source | Status |
|---|---|---|---|
| B00A | Knowledge graphs store connections between companies, not just facts about them | Standard definition; see B01 | OK |
| B00 | Panama Papers, 2016, offshore records from the law firm Mossack Fonseca, ICIJ | ICIJ Offshore Leaks Database, "About" page ("Panama Papers (2016)… comes from Panama law firm Mossack Fonseca") | VERIFIED |
| B00 | ICIJ loaded the records into a graph: officers, clients, companies, addresses | Neo4j blog, "Analyzing the Panama Papers with Neo4j", Apr 8 2016 (four entity types: Officer, Client, Company, Address; graph of nodes and edges; explored in Linkurious) | VERIFIED |
| B00 | "To find a story, reporters followed the lines" | Paraphrase of the Linkurious exploration workflow in the same post | OK (framing) |
| B01 | A fact as thing, relationship, thing; nodes and edges | Standard definition; Bloomberg's SIGIR 2018 summary describes a fact as two entities and the relationship between them (seen in search results; the page itself returned 403) | VERIFIED |
| B01 | Example: Bill Gates, founder of, Microsoft | Meij, "Understanding News Using the Bloomberg Knowledge Graph" (slides, 2019): query example founderOf(Microsoft, Bill Gates) | VERIFIED |
| B01 | Google popularized the name in 2012 with "things, not strings" | Google blog, Amit Singhal, "Introducing the Knowledge Graph: things, not strings", May 16 2012 | VERIFIED ("popularized", not "invented") |
| B02 | Finance nodes: companies, people, events, securities; edges: supplier, board seat, issuer, parent | Meij 2019 slides ("bbKG Universe" and relationship list) | VERIFIED. Events come from the slides' news and event framing |
| B02 | Prices attach to securities, dated | A design point about how such graphs are built, not a claim about any one vendor | OK (framing) |
| B03 | Bloomberg builds a knowledge graph internally; a 2019 talk lists companies, people, products, financial instruments, currencies, places; supply chain, subsidiary, issuer, board relationships | Meij 2019 slides, "bbKG Universe" | VERIFIED |
| B03 | Used to read the news and rank which connections matter for market-moving alerts | Meij 2019 slides: "Ranking and explaining relevant connections is essential when generating alerts based on market-moving news and events" | VERIFIED. No claim about specific Terminal features |
| B03 | GLEIF publishes free "who owns whom" data, tracing legal entities to their ultimate parents | GLEIF, "Level 2 Data: Who Owns Whom" (direct and ultimate accounting consolidating parents; free download and API) | VERIFIED |
| B04 | A language model can write a fluent answer with nothing to trace it back to | Framing | OK |
| B04 | The question about funds, a supplier and a recall | Illustrative, captioned as such on screen | OK (illustrative) |
| B04 | GraphRAG has a model build a graph from documents first, then answer from it | Microsoft Research blog (2024); Edge et al., arXiv 2404.16130 (LLM-derived entity knowledge graph, then answers from it) | VERIFIED |
| B04 | Answers are only as good as the edges, and edges go stale | Framing; Microsoft notes the upfront indexing cost | OK (stated as a limitation) |
| B05 | Handoff exercise | n/a | OK |
| B06 | Outro | n/a | OK |

Corrections applied:
- Dropped the "11.5 million documents" figure for the Panama Papers. It could not be confirmed from any page read.
- GLEIF's relationship count (about 654k records in a June 2026 file listing) is said as "hundreds of thousands" so it doesn't go out of date. The final merged B03 drops the count entirely.
- Bloomberg is described from a 2019 engineering talk, and the narration says so. Bloomberg's own story pages returned 403 and were not used.

Limit: this is an author self-check against public sources, not an independent review.
