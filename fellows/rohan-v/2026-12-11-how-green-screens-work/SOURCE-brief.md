# SOURCE-brief — "How Green Screens Work"

## What was asked for

This week's STEM explainer for the week of 7–11 Dec, following the current Brutalist framework (see
[PROMPT.md](./PROMPT.md)), with its motion beats built in HyperFrames and three.js. Rohan picked the topic from a
list of options. It pairs with this week's progress video, "Finishing the We Will Be Music Video".

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who have seen green screens in films, on
streams and in video calls, but have never been told how software decides what to remove, or why it fails on hair,
see-through cloth and badly lit screens. No maths, video or programming background assumed.

## What it must leave them with

Keying isn't on or off: every pixel gets an alpha, from all subject to all screen, and edges sit in between. A
yes-or-no key loses hair and see-through things; measuring how much greener a pixel is than its red and blue keeps
them. Light bouncing off the screen tints the edges green, and a one-line rule removes it. Green is used because
sensors record it most cleanly, but anything the screen's colour also vanishes. And none of it works on an unevenly
lit screen. So: light the screen evenly, stand well back from it, and don't wear its colour.

## Evidence the reel stands on

`greenscreen.py` and its outputs in `evidence/` (a made-up studio shot where the right alpha of every pixel is
known, a simulated camera sensor, two keyers, spill suppression, a scarf test and an uneven-light test); the Kodak
colour-filter-array patent for the sensor layout; Adobe and Videomaker for the shooting advice. Details in
[SOURCES.md](./SOURCES.md) and [FACTCHECK.md](./FACTCHECK.md).
