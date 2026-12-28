# Script — SAGE: The AI Compliance Assistant That Shows Its Evidence

Narration as spoken (Kokoro `am_onyx`, speed 0.9). Spoken spellings for the voice: "Sage", "A I", "Lang Graph", "Lite L L M", "Lang fuse", "M C P", "Obli Q A", "B M twenty-five", "M R R", "C I S O", "O W A S P", "Finra", "G P T four o", "Norm A I", "P I I", "V P N", "A P I".

## B00 · ASK · `ClaudeComposerAsk` · 15.9 s

Hallo, I'm Yeshwanth Balaji, from Humanitarians AI. Today, a project of my own: Sage, an A I compliance assistant I built and am upgrading right now. What it does, the tools behind it, and why companies need this kind of A I.

*On screen:* Claude composer greets "Hallo, Yeshwanth" and types "What is SAGE, and why would a company use it?"; three answer lines summarize the film

## B01 · BLUF · `BrutalistHesitantWriter` · 14.3 s

Sage isn't an A I that hands you compliance answers to trust. It's an A I that shows its evidence: the exact policy sentence behind every claim. And a person still makes the final call.

*On screen:* the hesitant writer types "SAGE is an AI that gives compliance answers.", strikes "gives compliance answers" and corrects it to "shows its evidence"; then "A person still decides."

## B02 · BODY · `SageProblem` · 21.8 s

Here's the problem. An employee asks: can I work from Germany for six weeks? A company usually has two options. Ask the legal team every time, which is slow and expensive. Or use a generic chatbot, which can make up policy details. Sage sits in between: grounded in the actual policy text, automated, and auditable.

*On screen:* the question "Can I work from Germany for 6 weeks?"; three cards: Ask legal (slow and expensive), Generic chatbot (can make up policy details), SAGE (grounded in the actual policy text, automated, auditable), the SAGE card outlined in terracotta

## B03 · BODY · `SageWhyNow` · 28.2 s

Why now? Companies are moving compliance work onto A I. In July, Norm A I raised a hundred and twenty million dollars, and its compliance agent already runs inside Microsoft's Copilot. Finra, which oversees U S brokerage firms, proposed modernizing its rule on firms' communications, citing generative A I. But in one survey, only forty-two percent of compliance professionals trust what A I tools produce. The gap isn't fluency. It's evidence.

*On screen:* three cards: Norm Ai logo, "$120M", Series C July 2026; FINRA logo, "Rule 2210", proposal to modernize it citing generative AI (Regulatory Notice 26-14); "42%" of compliance professionals trust what AI tools produce; then "Evidence, not fluency."

## B04 · BODY · `SageAnswer` · 23.6 s

Here's a real answer from Sage, from my evaluation run, on a demo company's policies. The question: I need to access internal systems from a coffee shop. I have V P N enabled. Is this permitted? Verdict: complies, low risk. And it cites three policy clauses. Each quote was checked, word for word, against the clause it cites. All three verified.

*On screen:* the stored eval answer EXT-020 (TechNova demo policies, gpt-4o): the coffee-shop VPN question; verdict "complies", "Low risk"; confidence 88, 4.73 s, $0.017; three citation cards with verbatim quotes from POL-IS-2025 §4.1, POL-RW-2025 §3.4 and POL-IS-2025 §4.2, each ticked "verified"

## B05 · BODY · `SagePipeline` · 23.3 s

How does it work? Five stages. First, guards check the question for prompt injection, with pattern rules and a small local model. Then retrieval finds the relevant policy clauses. Then G P T four o reasons over them, orchestrated with Lang Graph. Then every quote is verified. And every answer is recorded: traced in Lang fuse and logged to Postgres.

*On screen:* five stage cards, left to right: Guard (pattern rules + local classifier; Hugging Face), Retrieve (vector + keyword search, fused; Chroma), Reason (GPT-4o via LiteLLM, LangGraph; OpenAI, LiteLLM, LangChain logos), Verify (every quote matched word for word), Record (Langfuse traces, Postgres query log)

## B06 · BODY · `SageStack` · 23.2 s

These tools follow where A I is heading. Retrieval over your own documents, with Chroma. Agents that use tools, with Lang Graph. Any model, swapped by configuration, through Lite L L M. Small local models for safety checks, from Hugging Face. Observability, so every answer can be traced. And shipping it as an A P I, a web app and a Docker container.

*On screen:* six trend tiles with tool logos: RAG (Chroma), Agents (LangChain/LangGraph), Any model (LiteLLM, OpenAI), Local models (Hugging Face), Observability (Langfuse, PostgreSQL), Shipping (FastAPI, Streamlit, Docker)

## B07 · BODY · `SageBench` · 29.3 s

Does retrieval work? I measured it on Obli Q A, a public benchmark of financial regulation: thirteen thousand passages, five hundred questions. Combining vector search with B M twenty-five keyword search, fused by rank, raised recall at ten from point seven two one to point seven eight six, and M R R from point six one three to point six nine nine, at ten milliseconds a search. A reranker added a little more, but took five seconds, so it's optional.

*On screen:* "ObliQA: 13,012 passages of financial regulation, 500 questions"; paired bars grow: recall@10 0.721 to 0.786, MRR@10 0.613 to 0.699 (v1 search vs hybrid + RRF, shipped); the real fusion line "score[i] += 1.0 / (k + rank)"; the reranker trade-off: +0.031 MRR at 4,953 ms a search, opt-in

## B08 · BODY · `SageVerify` · 27.8 s

Now the part I care about most: grounding. Every answer is a structured object, and every citation carries a quote. Sage normalizes the text and checks that the quote appears in the section it cites. If the quote sits in another section, isn't there at all, cites a section that doesn't exist, or is under four words, the citation fails. Sage retries once. If nothing verifies, it withholds the answer. Result: every quote shown was found word for word.

*On screen:* the five outcome codes of verify() from app/sage/grounding.py: verified (found in the cited section), quote_in_other_section, quote_not_found, section_not_found, quote_too_short (under 4 words); then "100% of shown quotes found word for word in the cited clause (98.9% before the one retry)"; one retry; no verified citation, answer withheld

## B09 · BODY · `SageGuards` · 28.2 s

What about attacks? Prompt injection is number one on the O W A S P list of risks for language model apps. Sage layers its defenses: pattern rules, a small classifier, an output check and P I I masking. On three hundred and eighty-two attacks it never trained on, the patterns alone caught nineteen point six percent. All the input layers together caught eighty-six point nine. And they blocked under one percent of six hundred and fifty-one normal questions.

*On screen:* guard layers: 52 regex patterns in 9 attack families, an injection classifier that runs locally (Hugging Face), an output check for system-prompt leaks, PII masking; bars on pooled held-out sets: patterns alone 19.6% of 382 attacks, all input layers 86.9% (terracotta), normal questions blocked 0.8% of 651

## B10 · BODY · `SageTerminal` · 25.1 s

And this isn't a mock-up. Here's my laptop today, on the current commit, with no A P I key. The test suite: two hundred and forty-two passed, one skipped. The security eval: the classifier and fifty-two patterns block all thirty-seven of my own attacks, and none of my own normal questions. Attacks from an outside red-team tool are harder: only six of fourteen. That gap is why the held-out numbers matter.

*On screen:* a light terminal window (commit 5927166) replaying the real run: "$ pytest -q" → "242 passed, 1 skipped in 8.08s"; "$ python evals/run_eval.py security" → "Classifier: protectai-v2 (threshold 0.5), regex patterns: 52", "Own attacks blocked : 100.0% of 37", "Own legit blocked : 0.0% of 25", "promptfoo attacks : 6/14 blocked (42.9%)"; caption: run on my laptop, 15 Dec 2026, offline, no API key

## B11 · BODY · `SageLimits` · 27.1 s

Now the honest part. On my hundred-and-eleven-case evaluation, risk accuracy is sixty-five point two percent, averaged over three runs. It's strongest when the policy doesn't cover a question, and weakest on edge cases, at thirty-seven point five. The most common mistake: an answer that should say requires action says complies. And the guards refused three questions that deserved an answer, like someone claiming to be the C I S O.

*On screen:* "65.2%" risk accuracy (111 cases, mean of 3 gpt-4o runs); horizontal bars by category: not covered 100%, single-hop 75.0%, typical 70.8%, multi-hop 69.4%, new (A6) 66.7%, adversarial 61.1%, extended 50.0%, edge 37.5%; notes: "requires action" answered as "complies" (11 of 36); guards refused 3 questions that should get an answer

## B12 · BODY · `SageNext` · 27.4 s

What am I building now? A workflow with an optional review step: any answer that says violates, or that the risk check flags, waits for a person. The next version goes further: check any document, a contract, a marketing email, a chatbot reply, against a rule pack, and return findings with evidence. And it will plug into Claude, Chat G P T and Copilot Studio through M C P, an open standard for connecting A I apps to tools.

*On screen:* "Building now, not yet measured": an optional review step, where a "violates" verdict, or one the risk check flags, waits for a person; then the v2 design draft (14 Dec 2026): Artifact (contract, marketing email, social post, chatbot reply) → Rule pack (internal policy, FINRA Rule 2210, SEC Marketing Rule) → Findings with evidence spans; adapters: an MCP server for Claude, ChatGPT and Copilot Studio (MCP, Claude, ChatGPT, Microsoft logos), then a Word add-in

## B13 · VERDICT · `ClaudeVerdictArtifact` · 19.5 s

Recap. Sage answers policy questions with citations, and checks every quote against the policy, word for word. It's measured, retrieval, guards and accuracy, including where it's weak. And the lesson for any company adopting A I: don't trust fluent answers. Ask for the evidence, and let a person decide.

*On screen:* recap artifact page headed "Show the evidence. Let a person decide."

## B14 · HANDOFF · `ClaudeComposerAsk` · 19.9 s

Your turn. Paste this into Claude: Here is a short policy and a question about it. Answer with a verdict: complies, violates or needs review. Quote the exact sentence behind each claim. Then list any claim you could not quote. Then check its quotes yourself: are they really in the policy, word for word? That's Sage's whole idea, by hand.

*On screen:* Your Turn composer types the suggested prompt; two "look for" lines

## B15 · OUTRO · `ChannelTitleOutro` · 7.6 s

Sage: the A I compliance assistant that shows its evidence. Humanitarians AI.

*On screen:* title-restate outro with the @HumanitariansAI handle in the Claude serif
