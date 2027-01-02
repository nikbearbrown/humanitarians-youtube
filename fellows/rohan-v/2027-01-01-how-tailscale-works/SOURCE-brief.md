# SOURCE-brief — "How Tailscale Works"

## What was asked for

One of two STEM explainers for the week of 28 Dec 2026 – 1 Jan 2027. Tailscale was Rohan's own pick; the other is "How AI Text
Watermarks Work" (see [PROMPT.md](./PROMPT.md)).

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who want to reach a computer at home from their phone.
No networking assumed.

## What it must leave them with

A home router lets replies in and blocks everything else. Tailscale gets two devices to call each other at the same moment, so each
router thinks the other call is a reply. Keys that never leave the devices lock the messages, so a relay that has to pass them on
can't read them.

## Evidence the reel stands on

`tailscale_test.py` and its outputs in `evidence/`: the real key exchange and encryption, a small model of two home routers, the
256-door search, and delays measured on Rohan's own network. Details in [SOURCES.md](./SOURCES.md) and [FACTCHECK.md](./FACTCHECK.md).
