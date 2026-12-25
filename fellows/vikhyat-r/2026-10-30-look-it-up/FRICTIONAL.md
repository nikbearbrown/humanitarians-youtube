# FRICTIONAL — Look It Up First

Append-only. Newest entry at the bottom.

Built 30 October 2026 alongside `hai-step-by-step`; shared friction is logged here.

---

## 2026-10-30 — Reading the paper, not a summary of it

**Where it resisted.** The web fetcher returned the arXiv PDFs as raw bytes and offered numbers
"from memory" instead. I didn't use them. The PDFs were saved locally, so I converted them with
`pdftotext -layout` and took every number from the text: Table 1 (44.5 / 36.6), Appendix G (626M
vs 11B), §4.3 (42.7% vs 7.1%), §4.5 (70 / 68 / 12 / 4).

**One number left out.** The extracted Table 4 lays out the "both good / both poor" rows
differently from the paper's own sentence ("a further 17%"), so the reel only says the rest were
ties or no majority.

---

## 2026-10-30 — What the voice said

Transcribing the narration (faster-whisper, small) caught three lines: "match it best" heard as
"match at best", "asked who held" as "asked to held", and RAG read as letters in one beat but as a
word in the others. All three reworded; the second pass matched except for digits vs words.

---

## 2026-10-30 — Pre-check

- The aligner keeps "search-engine" as one word, so the anchor "On real search" never matched.
  The cue now fires on "On real".
- "and four" was 0.04 s late: the "twelve percent" cue now ends before it.
- Two portrait results sat just past the right safe edge, and the axis's "0%" label just past the
  left one.
- The takeaway was too sparse at the halfway frame (fill 33%). Wider sources, the tags shown from
  the start, and a separate landing point for each arrow — the three arrowheads had piled up into
  one large blot.

---

## 2026-10-30 — Two builds at once, my mistake

**What happened.** `pipeline_seq.sh` splits each reel argument at its last colon, so a Windows
path with no `:land` suffix became "C" and was skipped — but the portrait argument after it was
valid, and that build started. I restarted with the right suffix without first stopping the
original chain, so for a few minutes the 16:9 and 9:16 builds ran together: the overlap the
sequential script exists to prevent.

**What I did next.** Found both chains by command line, stopped the older one and its render
tree (bash, manim, python, ffmpeg), and left the new chain to build 16:9 and then 9:16. The
portrait build resumes from its first unfilled slot. Next time: always pass `:land`, and check
for a running chain before starting another.
