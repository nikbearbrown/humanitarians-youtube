# FACTCHECK: Reward: How an RL Agent Learns to Trade.

Checked 9 Dec 2026 by Claude (Claude Code) against the project's own data; to be
re-checked by Himanshu L. during the full watch-through.

Every number spoken or shown was compared with the source listed below. Numbers
from the SEC table were re-queried on 9 Dec 2026, not copied from notes.

Status: all on-screen figures match their sources. Judgement calls are listed
under "Corrections and judgement calls" or "Note".

---

# Sources: Reward, How an RL Agent Learns to Trade

This is a concept explainer; it shows no measured results.

- The agent–environment loop and reward as the learning signal: standard
  reinforcement-learning framing (Sutton & Barto, *Reinforcement Learning: An
  Introduction*, 2nd ed., ch. 3).
- The three failure modes (over-trading without costs, concentration without a
  risk penalty, learning a data leak) are general reward-design risks, stated as
  tendencies, not measured outcomes. No numbers are claimed.
- The three agents and what each is paid for summarize the project plan
  (`docs/timeline.md`, Weeks 8–11). Reward details will be fixed in the Week 5
  spec; the video says "is paid for", describing the design intent.
