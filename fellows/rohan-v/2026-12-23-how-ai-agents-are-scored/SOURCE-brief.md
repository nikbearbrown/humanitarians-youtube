# SOURCE-brief — "How AI Agents Are Scored"

## What was asked for

One of two STEM explainers for the week of 21–25 Dec 2026, about AI agents (see [PROMPT.md](./PROMPT.md)). Rohan asked for
something AI related, more technical, then agent related, and picked this one from a numbered list.

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people trying out an AI agent and wondering whether it really
works. No programming assumed.

## What it must leave them with

Checking an agent's steps fails good work, and believing its message passes bad work. Compare what it left behind with what you
wanted, accept any safe route, and run the job many times: once is not every time, and a short test can mislead.

## Evidence the reel stands on

`evals.py` and its outputs in `evidence/`: a small open model doing ten booking jobs, forty tries each, every run scored three
ways. Details in [SOURCES.md](./SOURCES.md) and [FACTCHECK.md](./FACTCHECK.md).
