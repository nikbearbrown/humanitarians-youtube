# 2026-12-10 - How AI Agents Use Stablecoins for Payments (STEM/AI explainer)

**Week covered:** 2026-12-05 - 2026-12-11

**Video:** `AIAgentsStablecoins_AishwaryaPatil121026.mp4` (16:9). No short was made.

**YouTube:** Not yet published.

Companion to [How AI Agents Are Changing Payments](../2026-10-29-how-ai-agents-are-changing-payments/) (card-network agent payments, AP2). This video doesn't repeat its examples.

## What it explains

- **Why bank payments don't fit agents:** they were built around a person. EU online card payments usually need two proofs (password and phone), a US bank transfer can take a business day to settle, and card fees make fraction-of-a-cent payments impractical.
- **What a stablecoin is:** a blockchain token designed to hold one dollar. Circle says USDC is backed by cash and cash equivalents, mostly short-term US Treasuries, checked monthly by a Big Four firm. Since July 2025 the GENIUS Act requires payment stablecoins to be fully backed.
- **Why agents prefer them:** programmable (a wallet key and code-set rules), fast (settles in seconds), auditable (public ledger). The catch: a confirmed payment is final, with no chargeback.
- **Real examples:**
  - x402: Coinbase launched it in May 2025, with Circle among the launch partners. It turns HTTP 402 Payment Required into a way to pay, mostly in USDC.
  - The XRP Ledger supports x402 in XRP or RLUSD. t54 Labs reports over 16 million agent payments worth about $125K, under a cent each (company-reported).
- **The open question:** US unauthorized-transfer rules were written for people, and it's unresolved whether giving an agent credentials counts as authorization. The ledger proves what was paid, not who should have stopped it.

---

## The built reel

| | |
|---|---|
| 16:9 master | 3840×2160, 24fps, 190.45s |
| beats | 9: 4 Remotion bookends (B00A, B00, B06, B07) and 5 Manim content beats (B01-B05) |
| voice | Kokoro `af_bella` |
| build | 9 of 9 beats filled |
| gates | GATE P: `PEDAGOGY.md` signed `VERDICT: PASS` (2026-12-10) · GATE F: `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md` · GATE L: clean · GATE A/W/B: clean on all five Manim scenes · GATE V: 18 frames, 0 BLOCKER, 6 MAJOR |

---

## Figure → beat map

| Beat | Act | Scene | Duration | What it argues |
|---|---|---|---|---|
| B00A | Intro | `ClaudeComposerAsk` | 15.00s | Presenter summary: why bank payments don't fit agents, and what happens when a payment goes wrong |
| B00 | Intro | `ClaudeComposerAsk` | 22.66s | Cold open: an agent gets a 402 Payment Required, pays in a stablecoin, gets the data, no person involved |
| B01 | Method | `B01_BankRailsVsAgent` | 19.78s | Two gates built around a person; card fee versus a sub-cent payment |
| B02 | Method | `B02_WhatIsAStablecoin` | 28.05s | A dollar token; Circle's reserves; monthly check; GENIUS Act |
| B03 | Method | `B03_WhyAgentsPreferThem` | 33.85s | Programmable, fast, auditable; final, no chargeback |
| B04 | Examples | `B04_RealExamples` | 26.18s | x402 (Coinbase, Circle, USDC); XRP Ledger (XRP, RLUSD); t54 Labs' count |
| B05 | Open question | `B05_WhoIsLiable` | 21.29s | Rules written for people; no chargeback; who should have stopped it is still open |
| B06 | Handoff | `ClaudeComposerAsk` | 17.28s | Your turn: three wallet rules, then who you'd call if one broke |
| B07 | Outro | `ClaudeTitleOutro` | 6.36s | Title restate: "final isn't the same as accountable" |

The Manim scenes are in [scenes.py](./scenes.py).

## Things not to get wrong

1. **Only Circle is named as an x402 launch partner.** Anthropic and AWS were dropped because only one secondary source supports them. Coinbase's own launch page refused automated reading.
2. **The t54 Labs figures are the company's own** (Bitcoin.com, 30 Nov 2026, quoting t54's recap). The narration says "over 16 million", not 16.4 million, so the number won't go out of date. "Under a cent each" is arithmetic.
3. **Circle's reserves are worded as "cash and cash equivalents, mostly short-term US Treasuries",** because Circle's page also lists overnight repos.
4. **The cold open shows how x402 works, not a logged transaction.** No price is shown on screen.
5. **The liability question is left open.** No source assigns liability, and the video doesn't guess.
6. **Dropped:** the x402 Foundation (single source), Coinbase's "97% of agent transactions" claim, and Mastercard–RLUSD volume.
7. **Open checks:** the GENIUS Act's July 2025 signing and the B01 bank facts (SCA, ACH timing) were written from general knowledge and July 2025 briefings, not checked against the regulations themselves.
8. **The composer screens show the template's "Fable 5 · High" label.**

See [PEDAGOGY.md](./PEDAGOGY.md) for the evidence table and [FACTCHECK.md](./FACTCHECK.md) for the claim-by-claim check.

## Known defects

From the build's Gate V report (6 MAJOR, no BLOCKERs). Approved at review on 2026-12-10:

- **Underfill:**
  - B01 at 50% (34% against a 55% minimum). The sample lands while the second gate is still being written.
  - B02 at 50% (54%).
  - B03 at 50% (38%).
  - B05 at 50% (51%).
  - B07, twice (14%): the shared outro template.
- **Scene text is small,** at the same font sizes as earlier videos in this series. This is the main reason for the underfill.
- **Layout fixes before render:** B01's path line ran through the gate cards and was replaced with arrows between them. B03's cross over "undo" was replaced with a fade.

## Files

- [README.md](./README.md): this page.
- [NARRATION.md](./NARRATION.md): the approved narration, one paragraph per beat.
- [beat_sheet.json](./beat_sheet.json): the edit: 9 beats, narration, scene per beat, measured audio durations.
- [scenes.py](./scenes.py): the five Manim content scenes (B01-B05).
- [PEDAGOGY.md](./PEDAGOGY.md): act structure, evidence table, friction protected, `VERDICT: PASS`.
- [FACTCHECK.md](./FACTCHECK.md), [SHOTLIST.md](./SHOTLIST.md), [PROMPTS.md](./PROMPTS.md): the Gate F paperwork.
