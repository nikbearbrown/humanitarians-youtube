# SHOTLIST — research-assistant-part-12

Typed work order per beat. Every beat is a Remotion composition rendered by `remotion_scenes.py`; no stills, no pantry, no generation.

| Beat | Act | Pattern | Type | What's on screen | Accent | Why this shape |
|---|---|---|---|---|---|---|
| B00 | OPEN | ClaudeComposerAsk | REMOTION | Cold open — composer ask, answered | — | bookend (COLD OPEN / HANDOFF law) |
| B01 | OPEN | BrutalistHesitantWriter | REMOTION | Executive summary — written and corrected on screen | 'Pick the better search' → 'Fuse both searches' | EXECUTIVE-SUMMARY law |
| B02 | I — Where Fusion Runs | AgenticPatternDiagram | REMOTION | Probes on the real chunk index | d | a flow or decision, drawn (ILLUSTRATE) |
| B03 | I — Where Fusion Runs | AgenticPatternDiagram | REMOTION | BM25 over papers + k-NN over chunks → RRF → papers | f | a flow or decision, drawn (ILLUSTRATE) |
| B04 | I — Where Fusion Runs | ClaudeCodeFile | REMOTION | The real reciprocal rank fusion | lines 6 | the real file is the evidence (EXECUTABLE-EVIDENCE) |
| B05 | I — Where Fusion Runs | AgenticPatternDiagram | REMOTION | GNN: found by both → fused top 3 | b | a flow or decision, drawn (ILLUSTRATE) |
| B06 | II — The Endpoint | AgenticPatternDiagram | REMOTION | /search?mode=bm25|vector|hybrid | c | a flow or decision, drawn (ILLUSTRATE) |
| B07 | II — The Endpoint | AgenticPatternDiagram | REMOTION | Fixed window of 100, then page through it | a | a flow or decision, drawn (ILLUSTRATE) |
| B08 | II — The Endpoint | AgenticPatternDiagram | REMOTION | Ollama stopped: vector/hybrid 503 with a hint; bm25 200 | b2 | a flow or decision, drawn (ILLUSTRATE) |
| B09 | III — Tests | AgenticPatternDiagram | REMOTION | Three deliberate breakages → exactly one failing test each | d | a flow or decision, drawn (ILLUSTRATE) |
| B10 | IV — Let The Numbers Decide | AgenticPatternDiagram | REMOTION | Rule written before scoring | b | a flow or decision, drawn (ILLUSTRATE) |
| B11 | IV — Let The Numbers Decide | AgenticPatternDiagram | REMOTION | P@5: bm25 0.625 · vector 0.613 · hybrid 0.675 | c | a flow or decision, drawn (ILLUSTRATE) |
| B12 | IV — Let The Numbers Decide | AgenticPatternDiagram | REMOTION | Per-query: better on concepts, worse on exact topics | a2 | a flow or decision, drawn (ILLUSTRATE) |
| B13 | IV — Let The Numbers Decide | AgenticPatternDiagram | REMOTION | Hybrid default; two consequences handled | d | a flow or decision, drawn (ILLUSTRATE) |
| B14 | IV — Let The Numbers Decide | ClaudeCodeFile | REMOTION | The real default-only fallback | lines 6,7,8 | the real file is the evidence (EXECUTABLE-EVIDENCE) |
| B15 | V — When Not To | AgenticPatternDiagram | REMOTION | One search clearly better → keep it; complementary + measured → fuse | d | a flow or decision, drawn (ILLUSTRATE) |
| B16 | VI — Verdict | ClaudeVerdictArtifact | REMOTION | Verdict artifact page — seven rules | — | verdict page |
| B17 | VI — Verdict | ClaudeComposerAsk | REMOTION | Handoff — the viewer's prompt | — | bookend (COLD OPEN / HANDOFF law) |
| B18 | OUTRO | HaiTitleOutro | REMOTION | Title-restate outro | — | OUTRO law (HAI title restate) |
