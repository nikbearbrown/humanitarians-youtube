# SOURCES — How AI Agents Are Scored

Pages fetched and read 2026-12-23. No person is named here, in the narration or on screen (fellows-repo rule).

## How agents are scored

- Anthropic, "Demystifying evals for AI agents". The outcome is "the final state in the environment", not what the agent says;
  checking exact steps is "too rigid"; grade "what the agent produced, not the path it took"; run several trials; pass@k (at
  least one of k works) and pass^k (all k work). <https://www.anthropic.com/research/demystifying-evals-for-ai-agents>
- "τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains", arXiv 2406.12045 (2024), abstract page read. It
  compares the database at the end with the goal state, and introduces pass^k. <https://arxiv.org/abs/2406.12045>

## The model used in the test

- Qwen2.5-1.5B-Instruct (Apache 2.0), 4-bit file, run on this computer with llama.cpp build b13673. The model file is not in
  this folder; its answers are.

## The test material

All made here: a small studio's bookings, ten requests, and the wanted result and steps for each.
