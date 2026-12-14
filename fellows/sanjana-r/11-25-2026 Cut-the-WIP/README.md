# Cut the WIP. — Little's Law & flow metrics (cli-explainer)

A **cli-explainer** made for **Sanjana**, produced with the Brutalist video toolkit and
watermarked **@HumanitariansAI**. Narrated by **Liam** (local Kokoro `am_onyx` voice).

**Topic (project management):** Little's Law and flow metrics — why **cutting work-in-progress,
not adding people**, makes a team ship faster. The law: **cycle time = WIP ÷ throughput**.

---

## The files

| File | What it is | Use |
|---|---|---|
| `LittlesLaw-CutTheWIP-16x9-4K.mp4` | 16:9 landscape master, 3840 × 2160 (4K) | main video |
| `LittlesLaw-CutTheWIP-9x16-4K.mp4` | 9:16 vertical master, 2160 × 3840 (4K) | Shorts / Reels |
| `BEATSHEET-16x9.json` / `BEATSHEET-9x16.json` | Shot-by-shot scripts | Source / re-edit |
| `PROOF-REVIEW-RESULTS.md` | Self-review (production gate + teaching rubric) | QA record |
| `README.md` | This file | — |

- 24 fps · AAC stereo · H.264 (`yuv420p`, `+faststart`). Force **2160p** on YouTube for true 4K.

## What's in the video

Opening line: *"Hi, this is Liam for Sanjana, and this video is about Little's Law…"* Then:

1. **The problem + the law** — everything's in progress, nothing ships; the instinct is to add
   people. Little's Law: **cycle time = WIP ÷ throughput**, and throughput is capped by the bottleneck.
2. **Pass 1 — "add people?"** — the real `littles_law.py`: hiring starts more work, WIP climbs
   24 → 32, throughput unchanged.
3. **Output v1** — Before 4.0 weeks; add 3 people → 5.3 weeks (**slower**, flagged).
4. **Pass 2 — "cap WIP"** — hold throughput, cap WIP at 12.
5. **Output v2** — cycle time drops to **2.0 weeks** — half the wait, same throughput, no new hires.
6. **Limits** — Little's Law holds for a *stable* system; it's an average, not a per-item promise.
7. **Your turn, Sanjana** — count WIP, divide by weekly throughput, set a WIP cap below it.

## How it was built

- **Executable evidence:** `../src/littles_law.py` run live; the on-screen bars are its real output.
- **Dual-aspect** native-4K Remotion render; one terracotta accent marks only the worse (over-WIP) case.

## Branding

- **@HumanitariansAI** in the intro composer chrome, a corner watermark throughout, and the outro card.

## Source

- `../beat_sheet.json`, `../src/`, `../FACTCHECK.md`, `../SOURCES.md`, `../PROMPTS.md`,
  `../SHOTLIST.md`, `../vertical/`
