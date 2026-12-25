# SCRIPT — "When the Score Lies: Rebuilding the Agent"

Skill: ai-explainer · Channel: claude-hai (@HumanitariansAI, kicker "Irreducibly Human") · Voice: Kokoro `af_bella`
Formats: 16:9 + native 9:16 (built together) · Target ~2:00
Status: **APPROVED (GATE P), DRAFT v2 + B04/B09 revisions.** No version 2 results in this video (separate video).
Sources: version 1 scorecards and committed prompt (agentic_search_pi), LongBench v2 paper (arXiv 2412.15204), agentic-repl-v2 RESEARCH_PLAN.md.

---

## B00 — Opening (ClaudeComposerAsk)
Ask: "My agent scored above human experts. Can I trust it?" · `check the test` · `rebuild the agent` · `pick better tests`
> Hi, I'm Nidhi. This video covers why I rebuilt my document-search agent, and why its first scores couldn't be trusted. The voice is Bella, an AI narrator.

## B01 — Overview (BrutalistHesitantWriter): "A high score means it works." → "check the test"
> A high score isn't proof. My first version scored well, but when I looked closely, the way I was testing it was the real problem. So I started over.

## B02 — Version 1's scores: LongBench v2 55.3% (503) vs human experts 53.7% (15 min) · BABILong 93% (200)
> Version one scored fifty-five percent on LongBench v2, slightly above human experts with a fifteen-minute limit, and ninety-three percent on BABILong.

## B03 — Problem 1: guessing · A–D, chance 25% · no-document baseline never run
> But LongBench is four-option multiple choice, so guessing alone gets a quarter right. And I never measured how much the model knew with no document at all.

## B04 — Problem 2: the test was used up · 503 tiles all "seen" · rerun = not a fair test
> And I'd already run the agent on every one of LongBench's five hundred and three questions while building it. With nothing unseen left, rerunning it there would no longer be a fair test.

## B05 — Problem 3: fragile scoring · 112 answers named 2+ options, 41 scored correct · same 50 rerun, 14 changed
> A pattern pulled the answer letter out of free text. In 112 answers that named two or more options, it still picked one. And rerunning the same 50 questions changed 14 answers.

## B06 — Problem 4: a hint in the prompt · BABILong-style worked example · 93% → 88% without it
> On BABILong, my prompt included a worked example in the benchmark's own style. So part of that ninety-three percent was the hint. Without it, the score fell to eighty-eight.

## B07 — Reworking the agent · sandboxed session: search · grep · read · llm · note · submit · every fact quotes a cited passage
> So I rebuilt the agent. Version two writes Python in a sandboxed session, with keyword search, exact matching, notes and model calls, and every fact in an answer must quote a cited passage.

## B08 — Better, more varied tests · MuSiQue · HotpotQA · LV-Eval · DocFinQA (guard) · short answers
> And I chose harder, more varied tests: multi-step MuSiQue, HotpotQA, LV-Eval's huge collections with decoy facts, and financial reports as a guard. All short answers, so no letter guessing.

## B09 — Testing honestly · sealed, run once · tuning set shares no sub-questions · no-document run · keyword search · IRCoT
> Tuning used a separate set that shares no sub-questions with the test. The test sets are sealed and run once, so no question is ever seen twice, with a no-document run to measure memory, and keyword search and IRCoT to compare against.

## B10 — What's next · closed card "results: next video"
> How the rebuilt agent actually did gets its own video.

## B11 — Your Turn (ClaudeComposerAsk) · prompt read verbatim
> Your turn. Paste a benchmark result into Claude and ask: what could a model score here by guessing or from memory alone, and how would you check?

## B12 — Outro (Manim, HAI): When the Score Lies · rebuilding the agent
> When the score lies, check the test.

## FACTCHECK
| Claim | Source | Status |
|---|---|---|
| LongBench v2 55.3% (278/503) | longbench_v2_scorecard.json | ✅ |
| Human experts 53.7% (15 min); 4 options | LongBench v2 abstract | ✅ |
| BABILong 93% (186/200) | babilong_grand_200_scorecard.json | ✅ |
| No no-document baseline on LongBench | run_longbench_benchmark.py; no scorecard | ✅ |
| All 503 used in development; 50 re-run after changes | both LongBench scorecards (same IDs) | ✅ |
| 112 answers named 2+ options, 41 scored correct | scorecard + regex (runner line 35) | ✅ |
| Same 50 rerun: 14 answers changed | both scorecards | ✅ |
| BABILong-style worked example in prompt | agent/prompts.py (committed) | ✅ |
| 88% (176/200) without it | babilong_grand_200_domain_agnostic.json | ✅ (other wording also changed) |
| Version 2 design, datasets, sealed runs, tuning split | RESEARCH_PLAN.md §4–§8; once_runs.json | ✅ |
