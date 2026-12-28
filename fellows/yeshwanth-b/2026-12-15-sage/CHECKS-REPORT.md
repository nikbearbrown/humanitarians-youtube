# CHECKS-REPORT — SAGE: The AI Compliance Assistant That Shows Its Evidence

Written before the slate (ai-explainer SKILL.md). Skill: `ai-explainer`, channel `claude-hai`, narrated as Yeshwanth
Balaji (Kokoro `am_onyx`, speed 0.9), `@HumanitariansAI` as ink serif text. Greeting: "Hallo, Yeshwanth" (German).

## Subject and pin

SAGE (Secure AI Governance Engine) is the narrator's own project. The film is pinned to branch `feature/agent-mcp` at
commit `5927166` (15 Dec 2026). The SAGE repo was read only; tests and the security eval ran on a scratch copy of that
commit, offline, with no API key. The answer numbers (B04, B11) come from the stored gpt-4o eval run
`answers_20261215T163333Z` (commit `3678802`, three runs); no new paid calls were made.

## SHOW / HOLD / PUNT

| Beat | Pattern | Verdict | Why |
|---|---|---|---|
| B00 | ClaudeComposerAsk | SHOW | the question typed into the composer |
| B01 | BrutalistHesitantWriter | SHOW | the misconception struck and corrected on the page |
| B02 | SageProblem | SHOW | the README's own question and its three options |
| B03 | SageWhyNow | SHOW | three dated sources with company logos (Norm Ai, FINRA) |
| B04 | SageAnswer | SHOW | a real stored answer with its verbatim, verified quotes |
| B05 | SagePipeline | SHOW | the five stages with the real tools' logos |
| B06 | SageStack | SHOW | trend tiles, each with the tool's logo |
| B07 | SageBench | SHOW | measured bars plus the real line of fusion code |
| B08 | SageVerify | SHOW | the real outcome codes of `verify()` |
| B09 | SageGuards | SHOW | measured bars on held-out attacks |
| B10 | SageTerminal | SHOW | executable evidence: the real commands and output, run today |
| B11 | SageLimits | SHOW | measured weaknesses by category |
| B12 | SageNext | HOLD | design draft and unmeasured workflow, labelled as such on screen |
| B13 | ClaudeVerdictArtifact | SHOW | recap page |
| B14 | ClaudeComposerAsk | SHOW | the Your Turn prompt typed and read aloud |
| B15 | ChannelTitleOutro | SHOW | title restated, serif handle |

SHOW 15 · HOLD 1 · PUNT 0.

## Teaching arc

- **FRAMEWORK:** guard → retrieve → reason → verify → record (B05); "evidence, not fluency" (B03).
- **WORKED EXAMPLE:** the coffee-shop VPN question, EXT-020, with three verified quotes (B04).
- **FALSIFIABILITY:** every quote is checked word for word, and the five failure codes are shown (B08); the weak
  categories, the commonest error and the over-blocking are on screen (B11); the outside red-team result (6 of 14) is
  shown next to the 100% on its own attacks (B10).
- **SCAFFOLDED TASK:** Your Turn asks for a verdict plus exact quotes, then has the viewer check the quotes by hand (B14).
- **BOOKENDS:** composer ask (B00) and Your Turn (B14) in the same composer; title restated (B15).
- **NO-SOURCE-NO-VERDICT:** 87 evidence checks in `make_sheet.py`; the build stops if a string is missing.

## GATE L (library first)

`./art scenes` was queried for a terminal replay, an answer card with verified quotes, a before/after bar chart and a
pipeline with tool logos. The leads were `NikBearBrownTerminalAsk` (Teardown palette, dark, red accent), `ExecutedData`
(generic rows), `BarChart` (teal accent) and `HaiBrutalistE01Pipeline` (fixed stage names). None fits the Claude palette
with these props, so `SageEngine.tsx` adds 11 compositions (each with a native `*916` portrait layout), indexed with
`./art scene-index`.

## Gates

**Gates:** beat-lint clean (16:9 and 9:16) · GATE T PASS (`TYPECHECK.md`, `vertical/TYPECHECK.md`) · Gate V 0 BLOCKER / 0 MAJOR on both masters (`_qc/`, `vertical/_qc/`) · frames of every beat reviewed by eye on both masters.

**Toolkit:** `./art remotion-version` reported Remotion 4.0.549 behind 4.0.550 at the first render, so the render was stopped, `./art remotion-upgrade` was run, and every beat was rendered on 4.0.550.

**Corrected during the build:**

- **GATE T §8.5:** the B07 reranker note was 13 words; it is now 11 ("bge-m3 reranker: +0.031 MRR at 4,953 ms a search, so opt-in.").
- **GATE T §8.1 (9:16):** on B02 the soft-grey subtitle "Can make up policy" was split by the checker's ink mask into a 32 px fragment (the top of the "C"); portrait option subtitles are now ink. On B12 the small head circle of a person icon read as 49 px text; the icon was removed from the portrait card.
- **GATE T §8.2 (9:16):** the six-line outro title ran outside title-safe; it is now five lines.
- **16:9 layouts re-done after reading frames:** B11 (the last category bars ran into the notes), B04 and B12 (the source line wrapped into the content), B12 (the draft tag touched the card above), B07 (legend words wrapped).
- **9:16 layouts re-done after reading frames:** B10 (the terminal was blank: a missing per-line flag read as "hide"), B04 (citations ran off the page; quotes now in sans at the portrait floor), B07 (the code card covered the legend), B11 (notes overlapped the bars), B12 (tags wrapped into the boxes).
- The checkers were not changed.

**Lint note:** the skin lint prefers `ClaudeTitleOutro` for the claude palette; this reel keeps `ChannelTitleOutro` (as TrojanPony and the retina film did) so the @HumanitariansAI handle is serif text, not a logo.
