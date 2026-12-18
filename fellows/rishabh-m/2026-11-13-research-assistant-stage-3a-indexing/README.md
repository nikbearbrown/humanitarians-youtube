# Count What Landed

- **Status:** reviewed and signed off by Rishabh
- **Series:** Building a Research Assistant · Part 9 (Stage 3A)
- **Channel:** @HumanitariansAI · **Voice:** Kokoro `af_sarah` · **Greeting:** Olá (slug pick)
- **Long:** 3840×2160 · 4:47 · 18 beats — `research-assistant-part-9.mp4`
- **Short:** 2160×3840 · 0:57 · 8 beats — `short/research-assistant-part-9-short.mp4`
- **Week:** 9–13 Nov 2026 (commit days Nov 9 · 11 · 13)
- **Evidence of commit:** [`70ba895`](https://github.com/RishabhHM/AI-Research-Assistant/commit/70ba8959134c568e32c059a60b82ca699ad62020) · **Drive:** https://drive.google.com/drive/folders/1iL-FzEHufKBDzbFrftWNIgIHItVxWGQr
- **Report:** [REPORT.md](REPORT.md) · **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Subject
Stage 3A, Nov 9–13: the 803 papers in Postgres copied into a strict, versioned OpenSearch index that
can always be rebuilt — analyzers chosen from real text, an `indexed_at` queue that marks the version
it read, a bulk indexer, a DAG branch that doesn't wait for PDFs, and a blue-green rebuild. Its first
version swapped search onto an empty index because it counted papers sent, not papers landed.

## Notes
- Covers work done from Nov 9–13.
