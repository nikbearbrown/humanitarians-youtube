# Frictional Log — rl-foundations

## 2026-11-08 — Build Explainer Video on RL Foundations in 16:9 and 9:16 format

Drafted by Claude Code from the video build folder (`claude-liam-rl-foundations`) and reviewed by me.

- **Work and expectation:** In the scenario, I turn my RL notes into a 12-beat explainer (16:9 and 9:16, voiced by Kokoro `am_onyx` as Liam in for Kriti). I asked for about 60 seconds; the final cut runs about 2 minutes.
- **What I try:**
  - Explain the agent–environment loop, trajectories, the discounted return and the three definitions to remember.
  - Contrast infinite and finite horizons, and define $V(s)$ and $Q(s, a)$.
  - Work the Bellman equation through the robot example from my notes: $V(A) = 5 + 0.9 \times 20 = 23$.
  - Show how an MLP becomes a Gaussian policy.
- **Where it resists, and what I do next:**
  - *Wording:* before the audio was recorded, I revised B04 into three plain definitions and B07 into a two-part Bellman intuition (reward now, plus the value of the next state).
  - *How much math:* I kept the math minimal, so only the Bellman example is typeset.
  - *Layout:* the B02 environment box and the B08 last column overflowed in frame review and were widened; in the 9:16 version, B08's "log-likelihood: how probable" label was cut to "log-likelihood".
- **AI and other contributions:** Claude Code compiled the 12-beat sheet, built the Remotion scenes, fact-checked each claim against my notes and OpenAI Spinning Up in `FACTCHECK.md` (including $0.9^2 = 0.81$ and the Bellman arithmetic), and ran the Gate T / Gate V checks (0 blockers, 0 major issues). Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow wrote the RL notes, revised B04 and B07, chose minimal math and kept the pauses, and approved the narration.
- **What I understand:** a state's value is the reward now plus the discounted value of where it leads, and the policy that maximizes expected return is the goal. With a finite horizon, value also depends on how much time is left.
- **Evidence:** [beat_sheet.json](beat_sheet.json)
