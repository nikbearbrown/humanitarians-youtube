# Built, Finished, Never Plugged In

A finding video. Before a big rewrite, I asked a dull question of our
architecture diagram: for each box, who actually calls it today? One box had
nobody. The concept map review tool works and was built well. It writes a
verified file to storage, and nothing reads that file back. That makes it the
cheapest subsystem to change: the rewrite should decide, in writing, whether to
connect it or retire it.

| | |
|---|---|
| **Runtime** | 3:27 (207.71 s) · 9:16 short 2:43 (163.26 s) |
| **Format** | 30 fps · 3840×2160 master · 1080×1920 short |
| **Voice** | Kokoro `af_bella`, the series voice |
| **Beats** | 14 (B00–B13) · `ai-explainer` spine intact |
| **Brand** | `claude` · `@HumanitariansAI` |
| **Presenter** | Chaitanya M. |
| **Series** | Medhavi Hub — subsystem research reels |
| **Traced against** | `medhavi-hub` `origin/main` @ `8774ac7` (2026-12-10) |
| **Status** | Built · QC'd · not published |
| **Renders** | [Google Drive](https://drive.google.com/drive/folders/17fbvQu3dP4PzBrAFZpMxKRLyIzHInZ_v) |

A shorter cut of the same finding is in
[2026-12-13-never-plugged-in-condensed](../2026-12-13-never-plugged-in-condensed/).

## Correction carried into this video

The script also claimed the Memory API has no callers. Re-traced at build time,
that is no longer true: the cancer and quantum textbooks call it. The scene was
dropped, so this is a one-finding video. Evidence: [SOURCES.md](SOURCES.md).

## Files

- [beat_sheet.json](beat_sheet.json) · [PEDAGOGY.md](PEDAGOGY.md) · [SOURCES.md](SOURCES.md) · [BUILD-PROMPT.md](BUILD-PROMPT.md)
- Subtitles: [claude-hai-built-never-plugged-in.srt](claude-hai-built-never-plugged-in.srt) · short: [short/](short/)
- Visual QC: [QC-REPORT.md](QC-REPORT.md) · [contact sheet](qc-sheet-mid.png)
- Process log: [FRICTIONAL.md](FRICTIONAL.md)

Renders (master, short, narration audio, clips) are on Drive, per `fellows/README.md`.
