# FRICTIONAL — How an Agent Uses a Computer

Append-only. Newest entry at the bottom.

Built 19–20 October 2026 alongside `hai-why-ai-guesses`; shared build friction is in that
reel's `FRICTIONAL.md`.

---

## 2026-10-19 — Where to stop the progress story

**Tried / expected.** The obvious ending is "agents now beat people". Several leaderboard
aggregators list 2026 scores above the 72% human mark.

**Where it resisted.** They disagree with each other, mix official results with self-reported
ones under different harnesses and step limits, and the official leaderboard wouldn't load for
checking.

**What I did next.** Stopped at the one primary, dated claim I could read: Anthropic's 61.4% on
OSWorld-Verified (29 Sep 2025), labelled vendor-reported, with the step limit beside each bar
(15 in 2024, 100 in 2025) so the two numbers aren't read as a like-for-like comparison.

---

## 2026-10-19 — Gate A's stub doesn't do arithmetic on positions

Three scenes crashed inside Gate A because I built paths from `get_x()` / `get_y()`, which the
stub returns as objects. Rebuilt them from `get_center()` coordinates. The loop scene then read
as static (only colours changed); each step now draws an underline inside its box.

---

## 2026-10-19 — The portrait opener title, before it bit

Last round's portrait opener title ran off the frame and Gate V blocked the master. This time
"How an Agent Uses a Computer" was checked first and the 9:16 opener carries "The Agent Loop";
the outro card has the full title on two lines.

**By eye:** a mis-click dot landed on the "plan" label; the image editor's dropdowns overlapped
each other; the 9:16 closing loop had shrunk to unreadable. All fixed before the 4K build.
