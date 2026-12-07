# SOURCE-brief — "How MIDI Works"

## What was asked for

The STEM video for the week of 2026-11-23 to 2026-11-27 (late: built 2026-12-03), following the current Brutalist
framework (see [PROMPT.md](./PROMPT.md)), with its motion beats built in HyperFrames and three.js. Rohan asked for
audio-related topics and picked this one; he asked that the late week be made too, and that the slides be skipped
for now.

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who have seen "MIDI" on a keyboard, a cable
or a file in a music app, but have never been told what actually travels down the cable or sits in the file. No
music theory, electronics or maths assumed.

## What it must leave them with

MIDI carries instructions, not sound: pressing a key sends three bytes (note on, which key, how hard), and letting go
sends note off. A MIDI file is a list of those messages, each with a wait before it, like a player-piano roll, so it
is tiny next to recorded audio. On the original cable a note takes about a millisecond to send, and a chord arrives
one note at a time, the last note just under three milliseconds after the first. Because it is instructions, it is easy to edit: a
tempo change or an instrument change is a few bytes. The instrument that receives the messages decides the sound,
so the same file can sound completely different. MIDI came from rival makers agreeing on one language in the early
1980s, and the same note messages are still used today. So: open a free music-making app, play or draw a few notes,
and change the instrument.

## Evidence the reel stands on

`midi.py` and its outputs in `evidence/`, including the two renders B05 plays; the MIDI Association's message
summary, electrical specification and history pages; the Standard MIDI Files specification and file-format
references; Wikipedia's MIDI article for the 320 µs a byte; GarageBand and BandLab help pages for the advice card.
Details in [SOURCES.md](./SOURCES.md).
