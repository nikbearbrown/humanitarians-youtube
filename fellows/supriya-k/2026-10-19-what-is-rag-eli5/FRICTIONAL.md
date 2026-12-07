# FRICTIONAL.md -- Week 12: What Is RAG? (Explained Like You're Six)

**Date:** 2026-10-19
*(Written retrospectively on 2026-12-04.)*

**What I worked on:** An explainer on Retrieval-Augmented Generation
using only plain, child-simple language in the narration, backed by a
real, runnable toy RAG demo (keyword-based page retrieval plus a local
llama3.2 model for the actual answer).

**What I tried, and what I expected:** Expected the main challenge would
be keeping the narration jargon-free throughout without drifting back
into technical terms partway through.

**Where it resisted:** The originally planned revision step ("bring back
the top 2 pages") would have picked the wrong page, because the raw word
counts tied -- caught while working the counts through on paper during
planning, before any code ran. A 4K-only letter-spacing
bug in the portrait renders was only visible in full-resolution crops,
not in the automated checks or in lower-res test renders. A later
accuracy gap surfaced after the build: a fact-check citation pointed to
reproducibility-proof files that existed only on my own machine, not in
the pushed repo -- fixed by re-verifying the claim and rewording it to a
self-testable method (re-run the script yourself) instead of citing
unshared files.

**What Claude contributed:** Caught a portrait-only letter-spacing bug
at 4K by inspecting full-resolution crops, and fixed it by building all
text at 3x and scaling down; then adjusted that fix so the gate
checker's stand-in Manim (whose `scale()` does nothing) still measured
the true size. Re-ran the
demo scripts today before proposing a reproducibility claim, rather than
assuming an earlier run still held. I made the final calls on using the
real local model (not a scripted answer) and on the exact wording of the
corrected fact-check line.

**What I understand now, and what I still don't:** I understand now that
a citation to supporting evidence is only as good as whether that
evidence actually ships with the repo it's cited in -- a true claim can
still become unverifiable if the proof lives somewhere else. I still
don't fully understand why the portrait-specific text bug didn't also
appear in the landscape version under the same renderer.
