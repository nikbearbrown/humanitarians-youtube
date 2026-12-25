# A Cache Needs No Migrations

- **Status:** reviewed and signed off by Rishabh
- **Series:** Building a Research Assistant · Part 7 (Stage 2 redo, 2A + 2B)
- **Week:** 26–30 Oct 2026 (commit days Oct 26 · 28 · 30)
- **Channel:** @HumanitariansAI · **Voice:** Kokoro `af_sarah` · **Greeting:** Ciao (slug pick)
- **Long:** 3840×2160 · 4:50 · 18 beats — `research-assistant-part-7.mp4`
- **Short:** 2160×3840 · 1:24 · 9 beats — `short/research-assistant-part-7-short.mp4`
- **Evidence of commit:** [`707d8a1`](https://github.com/RishabhHM/AI-Research-Assistant/commit/707d8a130c7fd876f4d5868afc0162a0f5a31ab9) · **Drive:** https://drive.google.com/drive/folders/17U8Ix1dKXu1yql94NNUSO13rnzT_dJ1e
- **Report:** [REPORT.md](REPORT.md) · **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Subject
Stage 2 redo, Oct 26–30. Why a working pipeline was rebuilt without Alembic — every table is a copy
of arXiv, so migrations protected nothing — and what rebuilding ingestion and PDF processing by hand
caught the second time: two lost Stage 1 fixes, a fake that didn't copy arXiv's real header, a
restart that ran old code, and a 10.5 GB image that should have been 416 MB.

## Notes
- Covers work done from Oct 26–30.
