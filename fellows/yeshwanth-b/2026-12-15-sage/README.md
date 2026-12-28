# SAGE: The AI Compliance Assistant That Shows Its Evidence

**Author:** Yeshwanth Balaji · **Channel:** @HumanitariansAI · **Built:** 2026-12-15
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth Balaji. It is not a recording of me.
**Subject:** my own project, SAGE (Secure AI Governance Engine), a compliance assistant that answers employee policy questions with citations and checks every quote. The film is pinned to branch `feature/agent-mcp` at commit `5927166` (15 Dec 2026).

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/1VymlEHeWq1qwfnC_j9VzsfLbIzTLnhMh?usp=drive_link

---

## Subject

This is a 6:02 ai-explainer for the claude-hai channel, filed as the STEM/AI topic video for week 15. It is for students and early-career engineers. It covers what SAGE does, the tools and technologies behind it, how they relate to current AI trends, why companies need this kind of system, and where it is still weak. It is built on the repo's ai-explainer spine (`skills/make/ai-explainer/SKILL.md`), with the same opening and closing as my earlier HAI films.

Why this topic: SAGE is the project I built and am upgrading now. Compliance is moving onto AI: Norm Ai raised a $120M Series C in July 2026, and FINRA is proposing to modernize Rule 2210, citing generative AI. But only 42% of compliance professionals trust what AI tools produce. SAGE's answer is evidence: every claim is backed by a quote that is checked word for word.

| Beat | What it shows |
|---|---|
| B00 | Cold open: Claude composer, "Hallo, Yeshwanth"; what SAGE is, in three lines |
| B01 | Hesitant writer: "gives compliance answers" is corrected to "shows its evidence"; "A person still decides." |
| B02 | The problem, from the SAGE README: "Can I work from Germany for 6 weeks?"; ask legal (slow, expensive), a generic chatbot (can make up policy), SAGE (grounded, automated, auditable) |
| B03 | Why now: Norm Ai $120M Series C; FINRA Regulatory Notice 26-14 on Rule 2210; 42% trust AI output; "Evidence, not fluency." |
| B04 | A real stored answer (EXT-020, TechNova demo policies, gpt-4o): the coffee-shop VPN question, "complies", low risk, three verbatim quotes, each verified |
| B05 | Five stages: guard, retrieve, reason, verify, record, each with its tools' logos |
| B06 | The stack and the trends it follows: RAG (Chroma), agents (LangGraph), any model (LiteLLM), local models (Hugging Face), observability (Langfuse, Postgres), shipping (FastAPI, Streamlit, Docker) |
| B07 | Retrieval on the public ObliQA benchmark (13,012 passages, 500 questions): recall@10 0.721 to 0.786, MRR@10 0.613 to 0.699, at 10 ms a search; the real fusion line of code; the reranker trade-off |
| B08 | Grounding: the five outcome codes of `verify()`; 100% of shown quotes found word for word (98.9% before one retry); no verified citation, no answer |
| B09 | Guards: 52 patterns, a local classifier, an output leak check, PII masking; on 382 held-out attacks, patterns alone 19.6%, all input layers 86.9%; 0.8% of 651 normal questions blocked |
| B10 | Not a mock-up: the real terminal run on my laptop today, offline, no API key: 242 tests passed, 1 skipped; 37 of 37 own attacks blocked, 0 of 25 normal questions; an outside red-team set only 6 of 14 |
| B11 | The honest part: risk accuracy 65.2% over 111 cases, by category (edge cases 37.5%); the most common error; 3 fair questions refused by the guards |
| B12 | Building next: an optional review step where a person checks any "violates" verdict (built, not yet measured); the v2 design draft (artifact + rule pack → findings with evidence spans) and an MCP server for Claude, ChatGPT and Copilot Studio |
| B13 | Recap: "Show the evidence. Let a person decide." |
| B14 | Your Turn: a prompt asking Claude for a verdict with exact quotes, then checking the quotes by hand, read aloud and discussed |
| B15 | Title outro with @HumanitariansAI in the Claude serif |

## Sources and evidence

- **Primary (my repo):**
  - The SAGE repo at `feature/agent-mcp` `5927166`: README, `docs/results.md`, ADRs 0001–0004, threat model, the v2 design draft, and code excerpts (`grounding.py`, `retrieval.py`, `workflow.py`, `router.py`). Copied into `evidence/repo/`.
  - One stored gpt-4o eval run (`answers_20261215T163333Z`, commit `3678802`), excerpted for the three cases shown.
  - A local run on 15 Dec 2026 of `pytest -q` and `python evals/run_eval.py security` on a scratch copy of `5927166`, offline and with no API key (`evidence/runs/`). The SAGE repo itself was only read.
- **Industry context (`evidence/web/`):** Under30CEO and FinTech Global on Norm Ai, FINRA Regulatory Notice 26-14, Kiteworks, OWASP LLM01:2025, the Model Context Protocol introduction, Microsoft Learn on Copilot Studio and MCP, and the ObliQA dataset card.
- `SOURCES.md` lists every URL.
- **Check:** `make_sheet.py` checks all 87 on-screen values against those saved files and stops the build if any is missing. `FACTCHECK.md` maps each value to its source.
- **Where the wording differs from the sources (`FACTCHECK.md`):**
  - The 42% trust figure comes from the Kiteworks article. My SAGE design draft also says 58% require a person to validate AI output. That figure is not in the saved Kiteworks article, so it is not used.
  - LangGraph is shown with the LangChain logo, and Copilot Studio with the Microsoft logo.
  - "Attacks it never trained on" is the pooled held-out set (n = 382) in `docs/results.md`.

**Honest limits, stated in the film:**

- The B1–B7 upgrades are on GitHub (`feature/agent-mcp`). The README's live demo is a Hugging Face Space deployed in June 2026, and the film does not claim the upgrades run there.
- The review workflow is built but off by default and not measured, because there was no API budget for a run.
- The v2 check engine is a design draft dated 14 Dec 2026.
- Risk accuracy is 65.2%, and the weakest categories are on screen.
- SAGE shows a "not legal advice" disclaimer with every answer.

## Human and AI work

**My decisions:**

- The brief: a STEM/AI topic video for week 15 about SAGE, my own project, which I built and am upgrading. It covers the tools and technologies, how they relate to current trends, and why the project is useful to companies.
- SAGE itself: its design, code, evaluations and every measured number come from my repo.
- The format: the repo's ai-explainer, consistent with my earlier HAI films.

**Claude (Claude Code):**

- Read the SAGE repo (main, the design branch and `feature/agent-mcp`) and pinned the film to `5927166` after the branch moved during the work.
- Ran the test suite and the security eval on a scratch copy, offline, with no paid calls.
- Researched and saved the industry sources, and checked each claim against them.
- Wrote `src/SageEngine.tsx`: 11 concept scenes, each with a native 9:16 layout, in the Claude palette with the handle as serif text.
- Added six logos to the toolkit (`src/logos/`): Norm Ai, FINRA, Chroma, Langfuse, LiteLLM and MCP, each from the project's own published mark.
- Wrote the narration timing, both cuts, and these records.

**Corrected during the build (`CHECKS-REPORT.md`):**

- Remotion was one patch behind (4.0.549 vs 4.0.550). The first render was stopped, the toolkit was upgraded, and every beat was rendered on 4.0.550.
- GATE T flagged:
  - a 13-word note on B07, now shortened;
  - two small glyph fragments read as text on 9:16 B02 and B12;
  - a six-line 9:16 outro title outside title-safe, now five lines.
- Four 16:9 pages and five 9:16 pages were re-laid out after reading frames.
- One 9:16 bug was fixed: the terminal page rendered blank.
- The checkers were not changed.

**Not done:**

- YouTube 4K processing has not been checked.
- The review workflow and the v2 engine have no measured results yet.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, upgraded to Remotion 4.0.550, with local uncommitted changes: `SageEngine.tsx` (+ registration, `src/`), `icons/logos/{norm-ai,finra,chroma,langfuse,litellm,mcp}`. The outro uses the `ChannelTitleOutro` `handleStyle` / `gap` options added for TrojanPony (in `BackgroundAgents.tsx`, also uncommitted) |
| Build | `BUILD-PROMPT.md`: `make_sheet.py` → Kokoro at speed 0.9 → `remotion_scenes.py` → `./art final`; vertical via `./art vertical` + `make_vertical.py` |
| Checks | beat-lint clean on both; GATE T PASS on both masters (`TYPECHECK.md`, `TYPECHECK-vertical.md`); Gate V 0 BLOCKER / 0 MAJOR on both (`qc/`); frames of every beat reviewed by eye |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`sage_yeshwanth_16x9.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1VymlEHeWq1qwfnC_j9VzsfLbIzTLnhMh?usp=drive_link) | 3840×2160, 26 MB | 362.2 s | `f3ea10f523f0748a8fa56dcd3e8edb40b71b584f729b908a8fdf60c15700139c` |
| Vertical (`sage_yeshwanth_9x16.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1VymlEHeWq1qwfnC_j9VzsfLbIzTLnhMh?usp=drive_link) | 2160×3840, 26 MB | 362.2 s | `e337b58a9179129be438351e4314348e864f6904d18d176eec92755ef90d655c` |

The vertical is a native 9:16 cut, not a crop. It keeps the same narration and timing, has its own layouts, and uses the toolkit's 916 compositions for the composer, writer, recap and outro.

| Review step | Status |
|---|---|
| Professor review | pending |
