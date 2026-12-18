# SHOTLIST — Every Step Worked

Week ending 2026-12-11 · `ai-` track · 8 beats · master 16:9 3840×2160.

SHOW authored before narration. Durations are the measured Kokoro `am_onyx`
MP3s — the master clock.

| # | Act | Scene | Audio | What the viewer WATCHES |
|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | 19.16s | Greeting (`Habari, Jainil`) · the question types in · the answer: *none of them* |
| B01 | BLUF | `BrutalistHesitantWriter` | 10.67s (+0.8 lead) | Types **succeeded**, deletes it, types **failed** |
| B02 | SETUP | `ClaudeBarChart` | 18.01s | Four bars falling 95.1% → 36.6% as steps go 5 → 100 |
| B03 | BODY | `CardSet` | 21.12s | Two cards: what 20 steps demands, what 100 steps demands |
| B04 | BODY | `PairedBars` | 29.28s | Five rows · the no-retry bar identical every time · the retry bar shrinking to meet it |
| B05 | LAND | `StageRail` | 18.56s | Count the steps → derive the rate → split the failures |
| B06 | HANDOFF | `ClaudeComposerAsk` | 26.47s | "Your turn." · the prompt types in and is read aloud |
| B07 | OUTRO | `HaiTitleOutro` | 3.33s | Title restate · `@HumanitariansAI` |

**Total 146.6s + 0.8s lead = 147.4s — 2:27.4.** Master window 2:00–5:00 ✓ ·
Short cap 3:00 ✓. Inside on the first audio pass.

---

## The spine

Cold open → BLUF → the collapse → what it would actually take → the fix, and
where the fix stops → what to do → handoff → outro.

## B01 is the title and the thesis

`succeeded` → **failed**. The sentence *"Every step worked, so the run
succeeded"* is the assumption every pipeline is built on, and it is wrong by
arithmetic rather than by anyone's mistake. Correcting that one word in the
first twelve seconds is the whole reel in miniature.

## B04 is the beat that stops this being a doom reel

B02 and B03 are bad news: the chain collapses, and the reliability you would
need is far beyond what anyone quotes for a model call. A reel that ended
there would be true and useless.

B04 is the turn — and then the turn's own limit. Three retries take 37% to
effectively 100%, which is why everyone reaches for them. Then the terracotta
bar shrinks down the stack as more of the failures become deterministic, until
on the last row it is exactly level with a bar that never moved at all.

**The left-hand bar is constant by construction**, and the repetition is
deliberate: the permanent share only governs what a retry can recover. Same
device as the training-serving skew reel, where the offline-test bar was
identical on every row while the served bar collapsed.

## What this reel does not claim

- **It does not say agent pipelines are hopeless.** The arithmetic is
  unforgiving and the fix is real; the point is knowing which failures the fix
  touches.
- **It does not claim any real per-step reliability.** 99% is a stated
  assumption on screen, never a measurement of any model.
- **It does not model correlated failures**, where a bad step corrupts its
  successors. That makes real pipelines *worse* than shown — which is exactly
  why it is left out. A reel cannot claim a bound it has not measured, even a
  conservative one. Recorded in `FACTCHECK.md`.

## Accent discipline

One terracotta moment per beat: B01 the deleted word · B02 the 100-step bar ·
B03 the hundred-step card · B04 the retry series · B05 the split-the-failures
stage · B07 the period.

## Fill (GATE V)

`ClaudeBarChart` four bars, `CardSet` two cards, `PairedBars` five rows with
`total: null`, `StageRail` three stages — every one a count these components
have shipped at before. Checked, not assumed (A25, A26).

B01 and B07 carry `qc.sparse` waivers, as on every prior reel.
