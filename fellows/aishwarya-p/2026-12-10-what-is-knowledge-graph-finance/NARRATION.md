# STEM Video: What Is a Knowledge Graph in Finance? — Narration Draft

## B00A — Presenter intro
Hi, I'm Aishwarya from the Humanitarians AI team.
This video is about knowledge graphs: how financial firms store not just facts about companies, but the connections between them, and why AI in finance needs those connections.

## B00 — Cold open
In 2016, journalists at the ICIJ had a leak of offshore records from the law firm Mossack Fonseca, the Panama Papers. They didn't read it as a pile of files. They loaded it into a graph: officers, clients, companies and addresses, each one a dot, each relationship a line. To find a story, reporters followed the lines.

## B01 — What a knowledge graph is
Method: a knowledge graph stores facts as three parts. A thing, a relationship, another thing. Bill Gates, founder of, Microsoft. Each thing is a node, each relationship is an edge. Google popularized the name in 2012 with a slogan: things, not strings. The word "Apple" is a string. Apple the company, with a CEO, suppliers and a stock ticker, is a thing.

## B02 — What finance puts in the graph
In finance, the nodes are companies, people, events and securities. The edges say how they connect: this company supplies that one, this person sits on that board, this bond was issued by that parent. Prices attach to the securities, dated, so the graph can say what the price was on the day an event happened. A spreadsheet holds rows. A graph holds the paths between them.

## B03 — Real examples: Bloomberg and GLEIF
Bloomberg builds one of these internally. In a 2019 talk, its engineers listed companies, people, products, financial instruments, currencies and places, linked by supply chain, subsidiary, issuer and board relationships. They use it to read the news and rank which connections matter for market-moving alerts. There's an open one too: GLEIF publishes free "who owns whom" data, tracing legal entities up to their ultimate parents.

## B04 — Why it matters for AI in finance
A language model can write a fluent answer about a company with nothing to trace it back to. Some questions need several hops: which funds hold bonds from a supplier to a company that just issued a recall? Search finds documents. A graph walks the path. Microsoft's GraphRAG has a model build a graph from documents first, then answer from it. The catch: the answer is only as good as the edges, and the edges go stale.

## B05 — Handoff
Your turn. Pick one public company and write five facts about it as triples: thing, relationship, thing. One supplier, one board member, one parent or subsidiary, one security it issued, one recent event. Then draw them. You've just built a small knowledge graph.

## B06 — Outro
What Is a Knowledge Graph in Finance? Built with Claude, for Humanitarians AI.
