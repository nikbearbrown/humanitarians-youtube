# SOURCE-brief — "How Prompt Injection Works"

## What was asked for

One of two STEM explainers for the week of 21–25 Dec 2026, about AI agents (see [PROMPT.md](./PROMPT.md)). Rohan asked for
something AI related, more technical, then agent related, and picked this one from a numbered list.

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who use an AI assistant, or are about to connect one to
their email. No programming assumed.

## What it must leave them with

An AI assistant reads its instructions and a stranger's text as one stream, and nothing inside it enforces who may give orders.
So a line in an email can take it over. Marking the text helps, a phrase filter helps a little, and the thing that holds is a
limit outside the AI: what it is allowed to do.

## Evidence the reel stands on

`injection.py` and its outputs in `evidence/`: a small open model as an email assistant, 200 attacked emails, the same 200 with
the text marked, 40 with no attack, and 120 where sending was the job. Details in [SOURCES.md](./SOURCES.md) and
[FACTCHECK.md](./FACTCHECK.md).
