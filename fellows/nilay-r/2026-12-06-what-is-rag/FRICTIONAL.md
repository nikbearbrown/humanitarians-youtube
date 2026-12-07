# Frictional Log — 2026-12-06-what-is-rag

Dated entries, appended as the work happens. Never rewrite an earlier entry.

## 2026-12-06

"Work and expectation", "What I try", "What I do next", "AI and other contributions" and "Evidence" were drafted by Claude from the build record and my review notes, then reviewed by me. I wrote the other fields.

- **Work and expectation:** Make this week's Brutalist video ([README](README.md)) to the fellows submission standard: native 4K, the required opening line, AI narration disclosed.
- **What I try:**
  - Reused my proposal reel's pipeline: beat sheet, Pillow cards, Kokoro narration, `./art run` / `./art final`, sidecar captions.
  - Reviewed the narration and cards and applied fixes before audio; redrew the cards natively at 3840×2160 after reading the submission guide.
- **Where it resists:** Keeping a simple explanation exact. My made-up example graded a claim ("Tuesday to Sunday") that the answer never made. "The retriever finds the most relevant passages" says too much, because a retriever can miss. RAGTruth's answers came from models that were handed documents, not from real RAG products. Each line sounded fine until I checked it.
- **What I do next:** build the native 9:16 vertical version next week; move the file to the shared fellowship Drive folder once I have the link.
- **AI and other contributions:** see "Human and AI work" in the [README](README.md): Claude Code drafted the narration and scripts and ran the renders; I chose the content, corrected the lines listed there, and approved the result. Kokoro `am_onyx` voiced the narration.
- **What I understand:** RAG fetches passages first, then writes the answer from the question plus those passages (Lewis et al., 2020). It cuts down made-up content but doesn't stop it: models still add things or contradict the source. Checking claim by claim gives three verdicts: supported, contradicted, or not in the source. "Not in the source" doesn't mean false, and that gap is what my research is about.
- **Still unresolved:**
  - The vertical 9:16 version (next week).
  - The video doesn't cover the retriever bringing back the wrong passages, a second way RAG goes wrong.
- **Evidence:** [README](README.md), [beat_sheet.json](beat_sheet.json), [FACTCHECK.md](FACTCHECK.md), [make_cards.py](make_cards.py).
