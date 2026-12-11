# 2026-12-10 - What Is a Knowledge Graph in Finance? (STEM/AI explainer)

**Week covered:** 2026-12-05 - 2026-12-11

**Video:** `WhatIsKnowledgeGraph_AishwaryaPatil121026.mp4` (16:9). No short was made.

**YouTube:** Not yet published.

## What it explains

- **What a knowledge graph is:** facts stored as triples (thing, relationship, thing). Each thing is a node and each relationship is an edge. Google popularized the name in 2012 with "things, not strings".
- **How finance uses one:** the nodes are companies, people, events and securities, and the edges are supplier, board seat, issuer and parent links. Dated prices attach to securities, so the graph can say what a price was on the day an event happened. A spreadsheet holds rows; a graph holds the paths between them.
- **Real examples:**
  - Bloomberg's internal knowledge graph, as described in a 2019 engineering talk (Meij), which is used to rank connections for market-moving news alerts.
  - GLEIF's free Level 2 "who owns whom" data, which traces legal entities up to their ultimate parents.
- **Why it matters for AI:**
  - A language model can give a fluent answer with nothing to trace it back to.
  - Multi-hop questions need a path through the data, not a document search.
  - GraphRAG (Microsoft Research, 2024) has a model build a graph first and then answer from it.
  - The catch: answers are only as good as the edges, and the edges go stale.

---

## The built reel

| | |
|---|---|
| 16:9 master | 3840×2160, 24fps, 158.54s |
| beats | 8: 4 Remotion bookends (B00A, B00, B05, B06) and 4 Manim content beats (B01-B04) |
| voice | Kokoro `af_bella` |
| build | 8 of 8 beats filled |
| gates | GATE P: `PEDAGOGY.md` signed `VERDICT: PASS` · GATE F: `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md` · GATE L: clean · GATE A/W/B: clean on all four Manim scenes · GATE V: 16 frames, 0 BLOCKER, 5 MAJOR |

---

## Figure → beat map

| Beat | Act | Scene | Duration | What it argues |
|---|---|---|---|---|
| B00A | Intro | `ClaudeComposerAsk` | 15.59s | Presenter summary: connections, not just facts |
| B00 | Intro | `ClaudeComposerAsk` | 21.35s | Cold open: the ICIJ loaded the Panama Papers into a graph and followed the lines |
| B01 | Method | `B01_TriplesThingsNotStrings` | 23.85s | Triples; nodes and edges; "Apple" the string becomes Apple the company |
| B02 | Method | `B02_FinanceGraph` | 23.32s | Companies, people, events and securities; dated prices; rows versus paths |
| B03 | Examples | `B03_BloombergAndGLEIF` | 26.22s | Bloomberg's graph from the 2019 talk; GLEIF's who-owns-whom chain |
| B04 | Why it matters | `B04_MultiHopGraphRAG` | 25.45s | Multi-hop questions; search finds, a graph walks; GraphRAG; stale edges |
| B05 | Handoff | `ClaudeComposerAsk` | 17.66s | Your turn: five triples about one public company, then draw them |
| B06 | Outro | `ClaudeTitleOutro` | 5.10s | Title restate |

The Manim scenes are in [scenes.py](./scenes.py).

## Things not to get wrong

1. **Bloomberg is described only from a 2019 engineering talk** (Meij, slides). Bloomberg's own story pages refused automated reading and were not used. Nothing is claimed about specific Terminal features.
2. **Google "popularized" the name in 2012.** It did not invent the idea.
3. **The B03 Bloomberg diagram is redrawn and simplified** from the talk, and it is captioned that way on screen.
4. **The B04 fund, supplier and recall question is illustrative,** and it is captioned that way. The graphs use generic labels (Company A, Supplier B, Bond X, Fund C).
5. **The Panama Papers "11.5 million documents" figure was dropped** because no page read could confirm it. The GLEIF relationship count was also left out so it won't go out of date.
6. **The composer screens show the template's "Fable 5 · High" label.**

See [PEDAGOGY.md](./PEDAGOGY.md) for the evidence table and [FACTCHECK.md](./FACTCHECK.md) for the claim-by-claim check.

## Known defects

From the build's Gate V report (5 MAJOR, no BLOCKERs):

- **Underfill:**
  - B01 at 50% and 85% (51% and 45% against a 55% minimum);
  - B04 at 50% (47%);
  - B06, twice: the shared outro template.
- **The B01 85% sample** lands on the "Apple" string-to-node morph, which lasts under a second. The end state is clean.
- **Low contrast was fixed:** the node tint went from 0.14 to 0.10, and B01, B02 and B04 were re-rendered, which cleared the 4 flags.
- **Minor:** B02's "paths" label sits a little far from the graph.
- **B04's narration is 77 words,** over the beat budget. This was accepted at review.

## Files

- [README.md](./README.md): this page.
- [NARRATION.md](./NARRATION.md): the approved narration, one paragraph per beat.
- [beat_sheet.json](./beat_sheet.json): the edit: 8 beats, narration, scene per beat, measured audio durations.
- [scenes.py](./scenes.py): the four Manim content scenes (B01-B04).
- [PEDAGOGY.md](./PEDAGOGY.md): act structure, evidence table, friction protected, `VERDICT: PASS`.
- [FACTCHECK.md](./FACTCHECK.md), [SHOTLIST.md](./SHOTLIST.md), [PROMPTS.md](./PROMPTS.md): the Gate F paperwork.
