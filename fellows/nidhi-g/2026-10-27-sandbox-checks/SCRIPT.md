# SCRIPT — "Checking AI-Written Code"

Skill: ai-explainer · Channel: claude-hai (@HumanitariansAI, kicker "Irreducibly Human") · Voice: Kokoro `af_bella`
Formats: 16:9 + native 9:16 (built together) · Target ~1:15 (draft ≈ 200 words; verified after audio)
Status: **DRAFT v1 — awaiting narration approval (GATE P). No audio generated.**
Source: Myelin DESIGN_SPECIFICATION.md §3 (AST validation; zero-network, zero-model sandbox; 98% gate on held-out 30%; rejection log).
Evidence: `demo/` — ast_check.py and sandbox_run.py were RUN on three candidate functions; every result on screen is copied from `demo/RUN-LOG.txt`.
Framing: part of Myelin's **initial plan**; the demo checker is an illustration of the technique, not the project's code. The runtime guard is a demonstration (Python audit hook), not a hardened sandbox, and is labelled so on screen.

---

## B00 — Opening (ClaudeComposerAsk) · ~11 s
**Show:** composer, `Hi, Nidhi`. Ask: *"How do you check code an AI wrote before trusting it?"* Results: `read it` · `box it` · `test it`.
> Hi, I'm Nidhi. This video looks at one step in the Myelin plan: checking code an AI wrote before trusting it. The voice is Bella, an AI narrator.

## B01 — Overview (BrutalistHesitantWriter) · ~10 s
**Show:** writer types *"Trust code once it runs."* — strikes "once it runs", types "once it's checked".
> Code that runs isn't code you can trust. In the plan, AI-written functions must pass three checks, in order, before an agent is allowed to use them.

## B02 — Layer 1: read it without running it · ~11 s
**Show:** a 3-line function on the left; it becomes a small syntax tree (Module → Import `requests` · FunctionDef → Call `open`); banned nodes get a mark. Label *AST: abstract syntax tree*.
> First, read the code without running it. Python turns it into a syntax tree, and a checker flags banned imports and calls, like network libraries or opening files.

## B03 — What the checker found (real run) · ~12 s
**Show:** terminal card with the real output, line by line: `extract_user_id.py: PASS` ✓ · `lookup_remote.py: REJECT line 1: import requests` ✗ · `sneaky_read.py: PASS` — then the sneaky line `getattr(builtins, "op" + "en")` appears beside it with a "?" mark.
> I ran a small checker on three functions. The clean one passed. One importing requests was rejected. But one built the word open from two strings, and slipped through.

## B04 — Layer 2: box it · ~10 s
**Show:** the function inside a box labelled *separate process · no files · no network*; real output: `sneaky_read.py: BLOCKED open: 'notes.txt'`; small note *demo guard, not a hardened sandbox*.
> So the second layer runs code in a separate process that blocks files and the network as they happen. It caught the sneaky one.

## B05 — Layer 3: test it on the future · ~10 s
**Show:** timeline *oldest 70%* | *newest 30% → test*; the gate *agreement ≥ 98%*; real example: two IDs in one message → `"unsure"`.
> Last, it's tested on the newest thirty percent of past decisions, and must match the model ninety-eight percent of the time, or say unsure.

## B06 — Your Turn (ClaudeComposerAsk) · ~12 s
**Show:** composer, title *Try it on code you didn't write*. Prompt (read verbatim): *"List everything this code could touch: files, the network, or other programs, and how you would block each one."*
> Your turn. Paste a function you didn't write into Claude and ask: list everything this code could touch: files, the network, or other programs, and how you would block each one.

## B07 — Outro (Manim, HAI) · ~5 s
**Show:** *Checking AI-Written Code* · *read it · box it · test it*, HUMANITARIANS AI wordmark, @HumanitariansAI.
> Read it, box it, test it. Then trust it.

---

## FACTCHECK notes

| Claim | Source | Verdict |
|---|---|---|
| Plan validates AI-written functions with AST checks banning network, disk I/O and dangerous modules | DESIGN_SPECIFICATION.md §3 | ✅ (plan) |
| Zero-network, zero-model subprocess sandbox | DESIGN_SPECIFICATION.md §3, §8 Phase 3 | ✅ (plan) |
| Tested on the newest 30%; ≥ 98% agreement on non-abstained cases | DESIGN_SPECIFICATION.md §1, §3, §5 | ✅ (plan) |
| Checker results PASS / REJECT line 1: import requests / PASS (sneaky) | demo/RUN-LOG.txt (ran) | ✅ measured |
| Runtime guard blocked open('notes.txt') | demo/RUN-LOG.txt (ran) | ✅ measured; labelled a demo, not a hardened sandbox |
| Two IDs in one message → "unsure" | demo/RUN-LOG.txt (ran) | ✅ measured |
| Banned module/call lists | illustrative (spec names categories only) | ✅ labelled as demo |
