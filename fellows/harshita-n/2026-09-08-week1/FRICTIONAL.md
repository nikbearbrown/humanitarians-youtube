# FRICTIONAL — Week 1 (Sep 8–14, 2026)

> Written retrospectively on 2026-12-04, not written live that week.

## 2026-09-08 — Initial Brutalist install + first 4 videos

**What was worked on:** Initial Brutalist toolkit install, plus the first 4
videos (`ai-harness-vs-model.mp4`, `ai-ux-evolution.mp4`,
`code-vs-experience.mp4`, `latency-is-design.mp4`).

**What was tried / expected:** Followed the toolkit's `HOW-TO.md` setup
instructions expecting a clean install.

**Where it resisted:**
- System Python (3.14) was incompatible with Manim's `<3.13` requirement.
- `pip install` was blocked by PEP 668 (externally-managed environment).
- Fixed by installing Python 3.12 via Homebrew and creating a project-local
  `.venv`.
- Also discovered `./art final` repeatedly failed on an "underfill" density
  defect across shared components, while the review-cut (`-slate.mp4`)
  output was fully watchable and used instead.

**What Claude contributed:** Diagnosed the Python version conflict, set up
the `.venv`, ran the Brutalist setup script, and built each video's beat
sheet, narration, audio, and compiled previz through Claude Code.

**What's understood now / still open:** The underfill defect on shared
components was a recurring, not one-off, issue — not fully resolved until
later weeks.
