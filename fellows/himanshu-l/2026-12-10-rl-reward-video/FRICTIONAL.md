# Frictional log: Reward: How an RL Agent Learns to Trade.

## 9 Dec 2026

**Tried and expected.** Make the Week 2 stem / ai topic video with the Brutalist toolkit:
audio first (Kokoro, Bella), Remotion scenes, compiled to 4K. I expected the toolkit
to run as documented.

**Where it resisted.**
- The toolkit is built for macOS. On Windows, its setup check reported audio and
  captions as blocked even though both worked when tested directly.
- The scene renderer could not start `npx` on Windows (it needs the full path to
  `npx.cmd`); every beat failed until that one line was changed.
- 4K rendering is slow on a laptop (about 70 s for a 4 s clip at the default
  setting), so concurrency was raised from 1 to 3.
- Preview frames showed three layout faults, fixed before the final render: a
  label crossed by an arc, notes cut off mid-word, and a card that named an
  internal beat ID.
- The toolkit's HAI channel requires the fixed kicker "Irreducibly Human"; the
  per-video labels were replaced and the two composer beats re-rendered.
- Two toolkit quality checks were **waived, by my decision on 9 Dec 2026**:
  - the final-frame "underfill" check (content should cover 55% of the frame)
    ran in lenient mode. It flagged sparse beats, including the library's own
    typed-sentence beat; no clipping or contrast faults were found.
  - the text-size check (GATE T) still fails three beats per video: labels of
    about 34 px against a floor of about 42 px. The toolkit's own outro card
    fails the same check.

**What Claude contributed.** Claude (Claude Code) wrote the script and every scene,
including six new scene components for this project's charts, queried the project
data for the numbers, generated the audio, rendered the video and checked sample
frames. I chose the topics and the voice. **I have not yet watched the full render
end to end**; that review is mine to do before the video is shared.

**Now understood.** The numbers on screen are only as trustworthy as the query
behind them, so each figure is listed with its source in `SOURCES.md`.

**Still open.** My full watch-through and any corrections from it.
