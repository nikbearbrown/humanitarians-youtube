# FACTCHECK — agentic-pipeline-week-2

Status: **GATE F OPEN — pending author sign-off (2026-09-24).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) **and
against the underlying repository** — `githubbss/runway-risk-scorer-Agentic-Pipeline`
(`agent/research_agent.py`, `agent/research_agent_v2.py`, `ingest/fetch_news.py`,
`schema/signal.py`).

**How execution was done.** `langgraph` and `feedparser` are not installed in this
machine's Python, and nothing was installed. Both imports were stubbed, and the
repo's **real** `plan`, `search_and_read`, `decide` and `route` functions from
`research_agent_v2.py` were driven in the same `plan → search → decide → loop|stop`
order that `build_agent()` wires into the `StateGraph`. `fetch()` was replaced with
fixture feeds, so no network was touched. This verifies the decision logic; it does
**not** exercise LangGraph itself or a live RSS pull.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED-BY-EXECUTION | Claude **ran** the repo's code and observed this result. |
| ✅ VERIFIED | Checked against the beat sheet or the repo source. Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own run/process. Outside Claude's verification. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | "Last week I built the foundation — a schema that rejects bad data" | ✅ VERIFIED | `agentic-pipeline-week-1` reel + `schema/signal.py`; week-1 FACTCHECK row 10 verified 7/7 rejections by execution |
| 2 | B00 | Greeting "Hello, this is Amruta"; SPRINT 2 | ✅ VERIFIED | `metadata.hello` matches B00 `greeting` verbatim; `research_agent.py` header: "Sprint 2: the LangGraph research agent" |
| 3 | B02 | Built "as a state machine" using LangGraph | ✅ VERIFIED | `build_agent()`: `StateGraph(AgentState)`, nodes `plan`/`search`/`decide`, `add_conditional_edges("decide", route, {"loop": "plan", "stop": END})` |
| 4 | B02 | "don't just repeat — try a WIDER search" | ✅ VERIFIED-BY-EXECUTION | v2 `STRATEGIES = ["exact", "alias", "broad"]`; fixture run logged `exact → alias → broad` across rounds 1–3. 📝 v1 (`research_agent.py`) **does** repeat the identical search each round — the reel correctly describes v2 only |
| 5 | B02 / B03 | Hard stop: "never loop more than a set number of times" / "hit my maximum rounds — stop, do NOT invent data" | ✅ VERIFIED-BY-EXECUTION | `max_rounds=1`, empty feed → `[decide] STOP: hit max_rounds (1) with 0 signals -- not inventing data`; 0 signals gathered, none fabricated |
| 6 | B03 | "I have enough signals — stop, target reached" | ✅ VERIFIED-BY-EXECUTION | B04 scenario → `[decide] STOP: reached target (3)` |
| 7 | B03 | "the last two rounds found nothing new — stop" | ✅ VERIFIED-BY-EXECUTION | Fixture with 1 matching item, `max_rounds=5` → rounds 2 and 3 find 0 → `[decide] STOP: 2 rounds with no new signals -- more looping won't help (have 1)`. Stops at round 3, before `max_rounds` |
| 8 | B03 | Shown `decide()` pane | 📝 NOTE | Faithful pseudocode, not verbatim: real code computes `enough`/`exhausted`/`stuck` booleans and sets `state["done"]`; `STOP`/`LOOP` are illustrative. Branch order (enough → max_rounds → stuck → loop) matches the source exactly. Title does not claim to be a file, so no issue |
| 9 | B04 | Shown run log (1 → 0 → 2, target 3, STOP) | ✅ VERIFIED-BY-EXECUTION (logic) · ⚠️ AUTHOR-ATTESTED (numbers) | A fixture reproducing 1/0/2 produces exactly this sequence of decisions. 📝 Log is lightly **paraphrased**: real lines read `[search] round 1 ('exact'): found 1 new (total 1)` and `[decide] LOOP: not enough yet -- try a wider strategy`; the pane drops `('exact')` and "not enough yet --". Nothing false. The specific counts from a live run "on real news" can't be reproduced — RSS content changes daily |
| 10 | B04 | Round 3 "broad search — found two more, hit its target" | 📝 NOTE | True as the code counts, but worth knowing: `broad` adds the substrings `"ai"`, `"model"`, `"funding"`, `"launch"` matched with `in` against lowercased titles. `"ai"` alone matches words like "said", "again", "rain". In the fixture, "Startup funding climbs" (no OpenAI mention) counted toward OpenAI's target. So a broad-round hit may be off-topic — which is exactly what the human validation in B05 exists to catch. Not a reel error; a repo observation for Sprint 3 |
| 11 | B05 | "Every signal the agent gathered is still marked UNVALIDATED" | ✅ VERIFIED-BY-EXECUTION | Every gathered item carried `validated_by: None`; `fetch_news.py:95` sets `"validated_by": None  # P2`; v2 prints `NOTE: signals UNVALIDATED (P2)` |
| 12 | B05 | "one line in that log matters more than the rest" | 📝 NOTE | The real program prints the UNVALIDATED note at the end of its output, but **B04's on-screen log does not include that line** — so the viewer can't see the line the narration points to. B05's own pane shows `validated_by = None` instead. Minor; author's call |
| 13 | B02 | "I used LangGraph, because this branching, looping decision flow is exactly what it's built to model" | ⚠️ AUTHOR-ATTESTED | Rationale matches `research_agent.py` header ("decide -> loop is a state machine, which is exactly what LangGraph models") |
| 14 | BOUT | "Next week, a language model starts turning what the agent finds into real structured signals" | ✅ VERIFIED | Both agent files: "No LLM extraction yet (that's Sprint 3)" |
| 15 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` and ignores `handle`/`subline`. Swapped to `HaiTitleOutro` (real `handle`/`subline` props) so the card matches `metadata.channel` |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Author approved keeping the swap on 2026-09-24.
- Rows 9, 10 and 12 left as-is by author decision (2026-09-24).

Two beats edited to clear Gate V MAJORs found on marker-free frames (the draft's
18 `edge-bleed` BLOCKERs are its own burned-in markers and masked these). Author
approved both on 2026-09-25. **No narration changed; audio not regenerated.**

| Beat | Defect measured | Change | Claims affected |
|---|---|---|---|
| B05 | `low-contrast` 0.29–0.30 < 0.30 | Every line began with `#`, so `ClaudeCodeBeat` greyed the whole pane. The two thesis lines had their `# ` removed — **wording character-identical** — so they render in ink | **None** |
| BVDT | `underfill` 45–46% < 55% | The same four claims rewritten as fuller sentences (141–155 chars) so each wraps to two lines. First pass (104–119 chars) measured 53% — two lines didn't wrap; second pass **passes** | **None added.** Line 2 ↔ rows 5–7; line 3 names the exact/alias/broad strategies (row 4); line 4 ↔ row 11 and restores "never fakes success" |

Verified after the edit: **0 BLOCKER / 0 MAJOR** on 18 marker-free frames
(2 per beat, at 40% and 80%) extracted from the `media/` renders.
