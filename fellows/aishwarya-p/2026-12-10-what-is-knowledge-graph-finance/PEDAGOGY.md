# PEDAGOGY — What Is a Knowledge Graph in Finance? (hai cli-explainer, STEM/AI concept video)

A concept video on knowledge graphs in finance. It opens on the Panama Papers, where ICIJ journalists loaded leaked offshore records into a graph and reporters followed the links. It then defines a knowledge graph as facts stored as triples (thing, relationship, thing) and uses Google's 2012 "things, not strings" to show the shift from words to entities. Next it shows what finance puts in the graph: companies, people, events and securities, with dated prices. Two real examples follow: Bloomberg's internal graph and GLEIF's open "who owns whom" data. It closes on why AI in finance needs graphs (questions that take several hops, answers you can trace, GraphRAG) and the limit: a graph is only as good as its edges.

## Act structure

- B00A presenter intro
- B00 cold open: in 2016 the ICIJ turned the Panama Papers into a graph and reporters followed the lines
- B01: what a knowledge graph is. Triples, nodes and edges, Google's "things, not strings" (2012)
- B02: what finance puts in the graph. Companies, people, events, securities; dated prices; rows versus paths
- B03: real examples. Bloomberg's internal graph (2019 talk: entity and relationship types, used for news and alerts) and GLEIF's open who-owns-whom data
- B04: why it matters for AI. Fluent answers with no trace; a question that takes several hops; GraphRAG; edges go stale
- B05: HANDOFF exercise. Write five triples about one company and draw them
- B06: OUTRO

## Evidence discipline

| Claim | Source | Verdict |
|---|---|---|
| Panama Papers (2016), from the Panama law firm Mossack Fonseca, investigated by ICIJ | ICIJ Offshore Leaks Database, "About" page ("Panama Papers (2016)… comes from Panama law firm Mossack Fonseca") | OK, quoted |
| ICIJ built a graph of nodes and edges in Neo4j, with four entity types (Officer, Client, Company, Address), and explored it in Linkurious | Neo4j blog, "Analyzing the Panama Papers with Neo4j", Apr 8, 2016 | OK, quoted. "Reporters followed the lines" paraphrases the Linkurious exploration workflow |
| The 11.5 million documents figure | Not found on any page read | NOT USED |
| A knowledge graph stores facts as two entities (nodes) and a relationship (edge) between them | Bloomberg SIGIR 2018 research summary (from search results; the page itself returned 403); standard definition | OK, standard definition |
| Example triple: Bill Gates, founder of, Microsoft | Meij, "Understanding News Using the Bloomberg Knowledge Graph" (slides, 2019), query example founderOf(Microsoft, Bill Gates) | OK |
| Google introduced its Knowledge Graph in 2012 under the line "things, not strings" | Google blog, Amit Singhal, "Introducing the Knowledge Graph: things, not strings", May 16, 2012 | OK, quoted title. The narration says "popularized the name", not "invented the idea" |
| Finance graphs hold companies, people, events and securities, with edges such as supplier, board seat and issuer | Meij 2019 slides ("bbKG Universe": companies, people, financial instruments; supply chain, employment/boards, issuer relationships) | OK. "Events" comes from the slides' news/event framing, and the dated-price line is a design point, not a Bloomberg claim |
| Bloomberg's graph holds companies, people, products, financial instruments, currencies and places, linked by supply chain, subsidiary, issuer and board relationships | Meij 2019 slides, "bbKG Universe" | OK, listed on the slide |
| Bloomberg uses it to read the news and rank which connections matter for market-moving alerts | Meij 2019 slides ("Ranking and explaining relevant connections is essential when generating alerts based on market-moving news and events") | OK, quoted. Bloomberg's own story pages returned 403. The video makes no claim about specific Terminal features |
| GLEIF publishes free "who owns whom" (Level 2) data on direct and ultimate parents | GLEIF, "Level 2 Data: Who Owns Whom" | OK. The count is said as "hundreds of thousands" (about 654k relationship records in a June 2026 file listing) so the video doesn't date |
| Microsoft's GraphRAG has an LLM build an entity graph from documents first, then answer from it | Microsoft Research blog (2024); Edge et al., arXiv 2404.16130 | OK |
| The multi-hop question (funds, bonds, supplier, recall) | Illustrative | OK. Shown on screen as a made-up example with no real company names |
| "The edges go stale" | Reasoning; Microsoft notes the upfront indexing cost; Bloomberg's team names point-in-time relationships as a challenge | OK, framed as a limitation, not a finding |

## Friction protected

- Kept: Bloomberg is described from a 2019 engineering talk, and the narration says so. The video does not claim what the graph powers in today's Terminal, and it gives no size figure because none was published.
- Kept: the Panama Papers cold open uses no document count; the widely repeated 11.5 million could not be confirmed from a primary page.
- Kept: GLEIF's count is "hundreds of thousands", not a specific number that will drift.
- Kept: GraphRAG is presented as one approach with a cost, not as proof that graphs beat search. B04 ends on the limit.
- Kept: Google "popularized the name", which is accurate. The idea of semantic networks is older.
- Kept: no on-screen node or edge in B02 or B04 names a real company in a made-up relationship. Illustrative graphs use generic labels (Company A, Supplier B, Fund C).

## Open item for the reviewer

- B04 is 77 words, over the 45–70 word body budget. The made-up question lands on screen as a path, so the voice could drop it. Left as approved by the reviewer.

VERDICT: PASS (signed by the human reviewer, 2026-12-10)
