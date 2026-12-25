# Stage 3B — keyword search (BM25), tested and measured

- **Video:** *Measure Before You Tune* — Building a Research Assistant · Part 10
- **Status:** reviewed and signed off by Rishabh
- **Channel:** @HumanitariansAI · **Voice:** Kokoro `af_sarah` · **Greeting:** Hello (slug pick)
- **Long:** 3840×2160 · 5:29 · 19 beats — `research-assistant-part-10.mp4`
- **Short:** 2160×3840 · 1:13 · 8 beats — `short/research-assistant-part-10-short.mp4`
- **Week:** 16–20 Nov 2026 (commit days Nov 16 · 18 · 20)
- **Project:** AI Research Assistant — [repository](https://github.com/RishabhHM/AI-Research-Assistant)
- **Evidence of commit:** [`578d8cd`](https://github.com/RishabhHM/AI-Research-Assistant/commit/578d8cd9e0a1f64b2022821bb4a7e32ab54983d5)
- **Drive:** https://drive.google.com/drive/folders/1lopNexZi4Dq6w49QvXoyxA_Vlbk94DHG
- **Report:** [REPORT.md](REPORT.md) · **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Subject
Stage 3B, Nov 16–20: the search half of Stage 3. A pure query builder and parser, `GET /api/v1/search`
with 422s for bad input and 503s only when search is unavailable, API tests that prove they guard
something, and a judged relevance check that keeps the baseline (P@5 0.62, MRR 0.89), rejects fuzziness
with numbers, and names what keyword search can't do.

## Who did what
I brainstormed each step with Claude and wrote the code myself; Claude helped with error handling, tests and logic checks.
The relevance judgments were made by Claude at my request, to save time, and I rechecked them; Claude
also designed the variants.

## Notes
- Covers work done from Nov 16–20.
