# Frictional log

## 2026-12-13 — Build, re-trace and port

- **Tried and expected:** build the finding video from my script, which named
  two subsystems with no callers: the concept map's verified output and the
  Memory API.
- **Where it resisted:** the script's trace was about two months old. Re-run
  against `origin/main` @ `8774ac7`, the Memory API half no longer held: the
  cancer and quantum textbooks call it. I dropped that scene rather than
  reframe it. The concept map finding passed every check. See
  [SOURCES.md](SOURCES.md).
- **Build issue:** the authored silence on the hero beat was flattened when
  audio was regenerated, because the short's audio files are symlinks to the
  master's. Re-padded and verified in both cuts. See [_qc/REPORT.md](_qc/REPORT.md).
- **Claude's part:** Claude built the video from my script and notes, re-ran
  the trace, ran visual QC, and ported the source into this repository.
  I decided to drop the Memory API scene and to keep both cuts.
- **Still open:** not published. No separate fact-check file beyond the
  re-trace in SOURCES.md.
