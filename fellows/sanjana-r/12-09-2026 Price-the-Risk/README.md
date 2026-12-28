# Price the Risk. — Expected Monetary Value (cli-explainer)

A **cli-explainer** made for **Sanjana**, produced with the Brutalist video toolkit and
watermarked **@HumanitariansAI**. Narrated by **Liam** (local Kokoro `am_onyx` voice).

**Topic (project management):** choosing a risk response with **Expected Monetary Value** — the math
that stops the cheapest-upfront option from quietly being the most expensive. A decision tree:
**EMV = upfront + Σ(probability × impact)**; pick the highest (least negative).

---

## The files

| File | What it is | Use |
|---|---|---|
| `EMV-PriceTheRisk-16x9-4K.mp4` | 16:9 landscape master, 3840 × 2160 (4K) | main video |
| `EMV-PriceTheRisk-9x16-4K.mp4` | 9:16 vertical master, 2160 × 3840 (4K) | Shorts / Reels |
| `BEATSHEET-16x9.json` / `BEATSHEET-9x16.json` | Shot-by-shot scripts | Source / re-edit |
| `PROOF-REVIEW-RESULTS.md` | Self-review (production gate + teaching rubric) | QA record |
| `README.md` | This file | — |

- 24 fps · AAC stereo · H.264 (`yuv420p`, `+faststart`). Force **2160p** on YouTube for true 4K.

## What's in the video

Opening line: *"Hi, this is Liam for Sanjana, and this video is about choosing a risk response with Expected Monetary Value…"* Then:

1. **The problem + formula** — risk decisions get compared by upfront cost; instead, each option is a
   branch of chances. EMV = upfront + Σ(probability × impact); highest wins.
2. **Pass 1 — "which is cheapest?"** — the real `emv.py` sorts by upfront cost.
3. **Output v1** — Accept (do nothing) at **$0** looks cheapest (the trap).
4. **Pass 2 — compute EMV** — price the risk in for each option.
5. **Output v2** — **Mitigate wins at −$10.5k**; Accept is now **worst at −$15k** (30% × −$50k).
   Cheapest today, costliest in expectation.
6. **Limits** — EMV is an average over many bets; only as good as your probabilities — calibrate them.
7. **Your turn, Sanjana** — list responses with upfront + outcomes (p × impact), rank by EMV, sanity-check the odds.

## How it was built

- **Executable evidence:** `../src/emv.py` run live; the on-screen option cards are its real output.
- **Dual-aspect** native-4K Remotion render; terracotta marks only the trap (cheapest-upfront) option.

## Branding

- **@HumanitariansAI** in the intro composer chrome, a corner watermark throughout, and the outro card.

## Source

- `../beat_sheet.json`, `../src/`, `../FACTCHECK.md`, `../SOURCES.md`, `../PROMPTS.md`,
  `../SHOTLIST.md`, `../vertical/`
