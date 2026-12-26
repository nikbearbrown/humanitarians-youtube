# SOURCE-brief — "How Touchscreens Work"

## What was asked for

One of two STEM explainers for the week of 14–18 Dec, built late on 23 Dec (see [PROMPT.md](./PROMPT.md)). Rohan picked
the topic from a list of fifteen, and asked for a check that it had not been done before: no video on it was found in
his own folders or in the shared repository.

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who touch a screen all day and have never been
told how it knows where the finger is. No physics or electronics assumed.

## What it must leave them with

A touchscreen doesn't feel pressure. Under the glass is a grid of see-through wires; each crossing holds a small
electric field, and a finger pulls some of it away. A chip reads every crossing about a hundred times a second, and a
weighted average places the touch more finely than the wires are spaced. Reading every crossing is what makes two
fingers work. Gloves and plastic pens fail because they keep a conductor away from the glass.

## Evidence the reel stands on

`touchscreen.py` and its outputs in `evidence/` (a 3D field solve at one crossing, then a 480-crossing simulated
screen); controller datasheets, design guides and patents for how real screens do it. Details in
[SOURCES.md](./SOURCES.md) and [FACTCHECK.md](./FACTCHECK.md).
