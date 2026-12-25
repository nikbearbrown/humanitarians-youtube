# FRICTIONAL — How ZIP Files Work

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it resisted, what was
done about it and what was learned, appended as the work goes and never rewritten. What an entry contains, and why:
<https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-23 — Writing a ZIP maker to see inside one

> Written during the build (23 Dec), late, for the week of 14–18 Dec.

**Working on.** One of two STEM explainers for last week. I asked for options, picked this one and "How Touchscreens Work",
and asked for a check that neither had been done before.

**Tried, and expected.**
- No prediction was written down before the build.
- What was tried: a ZIP maker from the public specification, run on a song, notes, a table, a tune as WAV and MP3, a JPEG
  and random bytes, with three other programs opening the results.

**Where it resisted, and what I did next.**
- The chorus is 233 characters, but the copy the encoder found is 235, because the line breaks round it match too. The
  film says 235, since that is what the note says.
- The practice table shrank by 87%, which flatters ZIP: the table is made up and very regular. FACTCHECK and the
  description say so.
- A plain library call would have given the sizes but hidden the insides, so the encoder was written by hand. It matches
  the library exactly on the song and comes within about 4% elsewhere.
- Snapshot review found an empty moment in B06 and, on the phone, labels touching or at the edge. All were fixed before
  the renders.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude offered the topics, searched the repository for earlier videos, wrote the ZIP maker, the test song, the narration
  and the docs, and built the scenes. I picked the topic and set the scope (two explainers, no progress video). Review of
  the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: a ZIP replaces repeats with "go back and copy" notes and gives common letters shorter codes; nothing is thrown
  away; and no method can shrink every file, because there aren't enough shorter files to go round.
- Still don't: how newer methods beat this one, and how much a real recording or photo would differ from my made-up ones.

Evidence: [`evidence/run.log`](./evidence/run.log), [MEASUREMENTS](./MEASUREMENTS.txt).
