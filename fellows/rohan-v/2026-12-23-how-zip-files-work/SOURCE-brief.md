# SOURCE-brief — "How ZIP Files Work"

## What was asked for

One of two STEM explainers for the week of 14–18 Dec, built late on 23 Dec (see [PROMPT.md](./PROMPT.md)). Rohan picked
the topic from a list of fifteen, and asked for a check that it had not been done before. No video on it was found in
his own folders or the shared repository; the repository's "compression journey" folders are about shrinking an AI
model, a different subject.

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who have zipped a folder to email it and wondered
where the missing size went. No programming or maths assumed.

## What it must leave them with

A ZIP gets smaller in two steps: it replaces repeats with short "go back and copy" notes, and it gives common letters
shorter codes. Nothing is thrown away, so every byte comes back. Files that repeat shrink a lot; music, photos and random
data don't, and no method can shrink everything. So zip text and tables, and use a zip to send a folder as one file.

## Evidence the reel stands on

`zipfiles.py` and its outputs in `evidence/`: a ZIP maker written from the specification, run on seven files and checked
by three other programs. Details in [SOURCES.md](./SOURCES.md) and [FACTCHECK.md](./FACTCHECK.md).
