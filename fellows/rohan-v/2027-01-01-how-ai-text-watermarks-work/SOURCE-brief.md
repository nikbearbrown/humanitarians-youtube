# SOURCE-brief — "How AI Text Watermarks Work"

## What was asked for

One of two STEM explainers for the week of 28 Dec 2026 – 1 Jan 2027, picked by number from a list. The other is "How Tailscale Works"
(see [PROMPT.md](./PROMPT.md)).

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who read, mark or publish text and wonder whether an AI wrote
it. No programming assumed.

## What it must leave them with

A text watermark isn't a hidden character. It is a pattern in which words were chosen, and only someone with the key can count it. It
needs enough text and enough free choices, small edits leave it in place, and heavy rewriting takes it away. Finding the mark is good evidence.
Not finding it proves nothing.

## Evidence the reel stands on

`watermark.py` and its outputs in `evidence/`: a hundred marked and a hundred ordinary short stories from one small open model,
checked as written, at shorter lengths, after swapping words, and after rewriting; plus 150 passages from an old novel. Details in
[SOURCES.md](./SOURCES.md) and [FACTCHECK.md](./FACTCHECK.md).
