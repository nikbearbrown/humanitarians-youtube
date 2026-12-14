# SCRIPT — "Recursive Language Models"

Skill: ai-explainer · Channel: claude-hai (@HumanitariansAI, kicker "Irreducibly Human") · Voice: Kokoro `af_bella`
Formats: 16:9 + native 9:16 (built together) · Target ~2:00 (draft ≈ 320 words; verified after audio)
Status: **DRAFT v1 — awaiting narration approval (GATE P). No audio generated.**
Sources: Zhang, Kraska & Khattab, *Recursive Language Models*, MIT CSAIL, arXiv 2512.24601 (v3) — abstract, §2 mechanics, Table 1. Critique: *When Are Recursive Language Models Useful?* (NeurIPS 2026), as summarized in agentic-repl-v2/RESEARCH_PLAN.md §2.
No dates on screen. Paper numbers shown only with their citation line.

---

## B00 — Opening (ClaudeComposerAsk) · ~10 s
**Show:** composer, `Hi, Nidhi`. Ask: *"How can a model read a document bigger than its memory?"* Results: `store it in a variable` · `read it with code` · `call itself on pieces`.
> Hi, I'm Nidhi. This video explains Recursive Language Models, or RLMs, and the REPL loop that makes them work. The voice is Bella, an AI narrator.

## B01 — Overview (BrutalistHesitantWriter) · ~10 s
**Show:** writer types *"Put the document in the prompt."* — strikes "in the prompt", types "in a variable".
> The idea: don't put a huge document in the prompt. Put it in a variable, and let the model write code to read it, one piece at a time. That's the whole trick.

## B02 — The problem: context rot · ~11 s
**Show:** schematic curve, *accuracy* falling as *input length* grows, steeper for a "harder task" line; label *context rot*; note *schematic, no data*.
> Long prompts have a known problem. As inputs grow, models get worse at using them, especially on harder tasks. Researchers call this context rot.

## B03 — What a REPL is · ~10 s
**Show:** the loop drawn as four stations: *Read → Evaluate → Print → Loop*, with a variable `x = 42` surviving each lap.
> A REPL is an interactive coding session: read some code, evaluate it, print the result, and loop. Variables survive from one step to the next.

## B04 — The RLM setup · ~13 s
**Show:** left, the REPL box holding `context = "…"` with *8,000,000 characters*; right, the model, which sees only `len(context)` and a short preview; the model's code goes in, a short printout comes back.
> In an RLM, the whole document sits in that session as a variable. The model sees only its length and a short preview, then writes code to search it and slice it up.

## B05 — The recursive part · ~12 s
**Show:** code `for part in parts:` / `notes.append(llm_query(question, part))`; small sub-model boxes light up, one per slice; results land in a list.
> The recursive part: from inside its code, the model can call a model on each slice, even in a loop, and keep the answers in variables.

## B06 — What the model actually sees · ~10 s
**Show:** two columns: *stays in the session* — the document, slices, intermediate results · *goes to the model* — its code and short printouts; the answer is finalized from a variable.
> Only short printouts go back to the model. The document and the working results stay in the session, so the model's own context stays small.

## B07 — Reported results · ~14 s
**Show:** bar chart, BrowseComp-Plus (1,000 documents, 6–11 million tokens), GPT-5: *base 0* (didn't fit) · *search agent (BM25) 51.0* · *summarizing agent 70.5* · **RLM 91.3**; citation line *Zhang, Kraska & Khattab, MIT, arXiv 2512.24601*.
> The paper reports a striking result. On a search task with up to eleven million tokens of documents, an RLM built on GPT-5 scored ninety-one percent, against seventy for a summarizing agent and fifty-one for a search agent.

## B08 — The catch · ~12 s
**Show:** three short cards: *needs a strong coder* · *first plan matters* · *sub-calls add up*; below, a citation card: *critique: no reliable edge over keyword search on multi-document search (NeurIPS 2026)*.
> There are catches. The model must be a strong coder, results depend on its first plan, and sub-calls add up. One critique found no reliable edge over plain keyword search.

## B09 — Where my project fits · ~10 s
**Show:** the REPL loop again, now with tool chips inside it: `search` · `grep` · `note` · `submit` with citations.
> That's why my project keeps the REPL loop but puts cheap tools inside it: keyword search, exact matching, and notes that carry their sources.

## B10 — Your Turn (ClaudeComposerAsk) · ~13 s
**Show:** composer, title *Try it yourself*. Prompt (read verbatim): *"If you could only inspect a huge document by writing Python, what code would you run first to answer a question about it?"*
> Your turn. Ask Claude: if you could only inspect a huge document by writing Python, what code would you run first to answer a question about it?

## B11 — Outro (Manim, HAI) · ~4 s
**Show:** *Recursive Language Models* · *code over context*, HUMANITARIANS AI wordmark, @HumanitariansAI.
> Recursive Language Models: code over context.

---

## FACTCHECK notes

| Claim | Source | Verdict |
|---|---|---|
| RLM: prompt stored as a variable in a persistent Python REPL; model writes code to examine and decompose it; recursive sub-calls over snippets | arXiv 2512.24601 abstract + §2 | ✅ |
| Model sees constant-size metadata (length, short prefix); only a truncated printout returns each turn | arXiv 2512.24601 §2 | ✅ |
| Sub-calls made from inside code loops; results kept in variables; answer finalized from a variable | arXiv 2512.24601 §2 | ✅ |
| Context rot: performance degrades as inputs grow, worse on harder tasks | cited in paper's intro (Hong et al., 2025); Fig. 1 | ✅ (B02 curve is labelled schematic) |
| BrowseComp-Plus (1K docs, 6–11M tokens), GPT-5: base 0.0, CodeAct+BM25 51.0, compaction 70.5, RLM depth 1 91.3 | arXiv 2512.24601 Table 1 | ✅ ("summarizing agent" = compaction; "search agent" = CodeAct + BM25) |
| Limits: needs strong coding ability; first decomposition matters; sub-call costs can grow | arXiv 2512.24601, limitations | ✅ (partly from a summarized section of the paper) |
| Critique: no reliable advantage over keyword search on multi-document search | RESEARCH_PLAN.md §2 (NeurIPS 2026, OpenReview EP6juBg2Vz) | ⚠️ not independently fetched; worded as one critique's finding |
| Project: REPL loop with search, grep, notes, submit with citations | agentic-repl-v2 RESEARCH_PLAN.md §4.3 | ✅ |
| "8,000,000 characters" in B04 | illustrative | ✅ labelled as an example |
