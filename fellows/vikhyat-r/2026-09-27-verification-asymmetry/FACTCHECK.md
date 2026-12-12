# FACTCHECK.md — hai-verification-asymmetry

Every claim that reaches the screen or the narration. Verified 2026-09-26 against
the sources linked, which were fetched that day. This was written **before** any
narration was synthesised: nothing in `SCRIPT.md` was drafted without a row here.

Verdicts:
- **SUPPORTED (primary)** — the paper, or the publisher's own page, says it
- **SUPPORTED (secondary)** — reliable reporting of a primary source I could not open in full
- **AUTHOR'S FRAMING / REASONING** — my argument, stated as such in the narration's register

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | AI has improved fastest at maths and code | AUTHOR'S FRAMING, supported | RLPR (B07 row) says RLVR's success "remains largely confined to mathematical and code domains". Stated as a question the reel answers, not as a measured ranking |
| B01 | In 2024, Google DeepMind's systems solved 4 of 6 IMO problems — a silver-medal score | SUPPORTED (primary) | [Nature, 12 Nov 2025 — *Olympiad-level formal mathematical reasoning with reinforcement learning*](https://www.nature.com/articles/s41586-025-09833-y); [DeepMind, Jul 2024](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/). AlphaProof solved 3; AlphaGeometry the geometry problem. Hence "systems", plural |
| B01 | AlphaProof wrote its proofs in Lean, where a computer checks every step | SUPPORTED (primary) | Same Nature paper: an RL agent that finds formal proofs "within the Lean theorem prover environment" — a verifiable environment |
| B02 | Checking an answer is cheaper than producing one — the assumption most recent progress rests on | SUPPORTED (secondary) + FRAMING | Stated as the premise of outcome-reward / RLVR methods in the RLVR literature (see RLPR). "Most recent progress" is my framing; the reel says "rests on one assumption", not "all progress" |
| B02 | Proofs checked line by line; code run against tests; maths answers match or don't | SUPPORTED | Lean (above); code test suites (B08 row); DeepSeek-R1 answer matching (B04 row) |
| B03 | The loop: try → automatic check → reward if right, nothing if wrong → update → repeat | SUPPORTED (primary) | [Tülu 3, arXiv 2411.15124](https://arxiv.org/abs/2411.15124): completions are checked by a deterministic function; verifiably correct earns a reward, otherwise 0 |
| B03 | "Millions of times" | SUPPORTED (primary) | Nature AlphaProof paper: trained on millions of auto-formalised problems. Illustrative for the loop in general |
| B03 | The name: reinforcement learning with verifiable rewards | SUPPORTED (primary) | Term introduced in Tülu 3 (Allen Institute for AI, Nov 2024) |
| B04 | DeepSeek-R1: for maths, answers in a set format so a rule could mark them | SUPPORTED (primary) | [Nature, Sep 2025 — *DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning*](https://www.nature.com/articles/s41586-025-09422-z): "the model is required to provide the final answer in a specified format (for example, within a box), enabling reliable rule-based verification". The reel says "for maths" because R1 also used model-based rewards for general data |
| B05 | With no answer key, the usual stand-in is a second model trained to predict human preference | SUPPORTED (primary) | [Gao, Schulman & Hilton, ICML 2023](https://proceedings.mlr.press/v202/gao23h.html): in RLHF "it is common to optimize against a reward model trained to predict human preferences" |
| B06 | A 2022 experiment: one reward model played human judgement; training against a smaller imitation made the true score rise, peak, then fall | SUPPORTED (primary) | Gao et al. (arXiv [2210.10760](https://arxiv.org/abs/2210.10760), Oct 2022): a fixed "gold-standard" reward model stands in for humans and labels data for a proxy; optimising the proxy, the gold score rises then declines — Goodhart's law. **Described as a controlled experiment, not a real deployment** |
| B07 | "remains largely confined to mathematical and code domains", because of domain-specific verifiers | SUPPORTED (primary) | [RLPR, Yu et al., arXiv 2506.18254, Jun 2025](https://arxiv.org/abs/2506.18254), abstract, quoted verbatim (8 words) |
| B08 | Test suites can pass wrong code, and accept the same wrong program every time | SUPPORTED (primary, preprint) | [arXiv 2607.11022, Jul 2026](https://arxiv.org/abs/2607.11022): RLVR code test suites have "natural false positives … that accept the same wrong programs every time". Single-author preprint; used only for this general, easily-checked point |
| B09 | Read AI news by asking whether the task has an answer key | AUTHOR'S REASONING | The reel's argument. Worded as advice ("a useful way to read"), not as a finding |
| B10 | Transfer from checkable to other tasks exists to some degree and is still being measured | AUTHOR'S REASONING | Deliberately framed as open. DeepSeek-R1 mixing rule and model rewards (B04 row) is why the reel does not say transfer is zero |
| B11 | Narration is an AI voice (Kokoro) | SUPPORTED | Build fact |

## Cut, and why

| Considered | Why it is not in the reel |
|---|---|
| "AI is superhuman at code" | Overclaim. Nothing sourced supports "superhuman" in general |
| METR's "task length doubles every 7 months" curve | Widely circulated already, and three sources give three doubling times (7 months all-time; ~4; ~3 since 2024). It is also a benchmark of **software** tasks, which is the reel's point — but using it would put a contested number at the centre |
| Agent-reliability figures ("63% failure", "5 agents → 77%") | Traced to vendor blog posts, not papers |
| Naming the lab behind the 2022 experiment | The proceedings page shows no affiliations. Not needed for the point |
