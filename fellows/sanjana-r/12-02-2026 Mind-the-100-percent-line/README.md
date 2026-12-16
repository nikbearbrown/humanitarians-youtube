# Mind the 100% Line. — resource over-allocation (cli-explainer)

A **cli-explainer** made for **Sanjana**, produced with the Brutalist video toolkit and
watermarked **@HumanitariansAI**. Narrated by **Liam** (local Kokoro `am_onyx` voice).

**Topic (project management):** finding who is **over-allocated across concurrent projects** — and
why the team-level capacity number (96% utilized, "looks fine") hides people who are double-booked.
The rule: **capacity is per person; sum each person's load across projects; flag anyone over 100%.**

---

## The files

| File | What it is | Use |
|---|---|---|
| `ResourceAllocation-MindThe100Line-16x9-4K.mp4` | 16:9 landscape master, 3840 × 2160 (4K) | main video |
| `ResourceAllocation-MindThe100Line-9x16-4K.mp4` | 9:16 vertical master, 2160 × 3840 (4K) | Shorts / Reels |
| `BEATSHEET-16x9.json` / `BEATSHEET-9x16.json` | Shot-by-shot scripts | Source / re-edit |
| `PROOF-REVIEW-RESULTS.md` | Self-review (production gate + teaching rubric) | QA record |
| `README.md` | This file | — |

- 24 fps · AAC stereo · H.264 (`yuv420p`, `+faststart`). Force **2160p** on YouTube for true 4K.

## What's in the video

Opening line: *"Hi, this is Liam for Sanjana, and this video is about finding who on your team is quietly over-allocated…"* Then:

1. **The problem + rule** — people split across projects; capacity is per person, so sum each
   person's load and flag over 100%.
2. **Pass 1 — "do we have capacity?"** — the real `resources.py` aggregate: 480% of 500% = **96%**.
3. **Output v1** — one bar, 96%, "**looks fine**" (the averaging trap).
4. **Pass 2 — per person** — regroup the same data; sum across projects; flag >100%.
5. **Output v2** — three people **over 100%** (125/125/110), with the **100% line** and the overage
   in terracotta; Raj has slack (35%) — move work there.
6. **Limits** — percentages are *planned, not actual*; 100% is a ceiling, not a target.
7. **Your turn, Sanjana** — sum per person, flag over 100%, rebalance to the people with slack.

## How it was built

- **Executable evidence:** `../src/resources.py` run live; the on-screen bars are its real output.
- **Dual-aspect** native-4K Remotion render; terracotta marks only the over-100% overage.

## Branding

- **@HumanitariansAI** in the intro composer chrome, a corner watermark throughout, and the outro card.

## Source

- `../beat_sheet.json`, `../src/`, `../FACTCHECK.md`, `../SOURCES.md`, `../PROMPTS.md`,
  `../SHOTLIST.md`, `../vertical/`
