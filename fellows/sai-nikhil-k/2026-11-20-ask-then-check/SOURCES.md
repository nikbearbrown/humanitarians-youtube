# SOURCES — Ask, Then Check

## Provenance (what Sai supplied)

- 2026-12-01: the link https://netflixtechblog.com/the-ai-evolution-of-graph-search-at-netflix-d416ec5b1151
  and the brief. The site refuses automated fetches (Cloudflare / HTTP 403), so Sai pasted the text and
  saved the page ("Web Page, Complete", now at `brutalist.art/netflix/` — untracked, not for commit).
- Post: "The AI Evolution of Graph Search at Netflix: From Structured Queries to Natural Language",
  Netflix Technology Blog, Alex Hutter and Bartosz Balukiewicz, Jan 26 2026. First of a three-part series.

## Figures used (images/src/nfNN.png + sidecars)

| Beat | File | Post's caption |
|---|---|---|
| B01 | nf00 | Example Content and Business Products application view |
| B01 | nf01 | The Complexity of filtering and DSL generation |
| B03 | nf05 | Graph Search index representation |
| B03 | nf07 | Controlled Vocabularies RAG |
| B03 | nf08 | Field and CV RAG |
| B05 | nf10 | DSL verification & hallucinations |
| B05 | nf11 | Generated filters visualisation |
| B02 (typeset) | nf03 | Graph Search Filter DSL |

All 14 figures are filed with sidecars; 7 are shown, one more is typeset.

## Claims from the post, as the reel states them

| Reel | Post |
|---|---|
| hundreds of tools / UIs | "When users interact with 100's of various UIs" |
| hundreds of fields, thousands of values | "Some indices have hundreds of fields and some controlled vocabularies have thousands of valid values." |
| first finds the few that match | Field RAG + controlled-vocabulary RAG (vector search, top K, deduplicate) |
| without values it invents them | "without them, the LLM would frequently hallucinate values that did not exist" |
| checks parse + real fields/values; can go back to the model | AST parser; "validating the generated filters against available index metadata"; feedback loop "with a limited number of retries" |
| chips a person can read and fix | "map that AST to the existing 'Chips' and 'Facets' in our UI" |

## Honesty log

1. The figure's example filter includes genre ACTION; the text's example question does not. Shown as the figure draws it.
2. Our evidence is a toy re-creation on a laptop, labelled so on screen; no Netflix data or system.
3. The pasted text has copy gaps; no quotes taken from them.
4. Field names shortened on the math card (genre, year, country) and the mapping printed under it.
