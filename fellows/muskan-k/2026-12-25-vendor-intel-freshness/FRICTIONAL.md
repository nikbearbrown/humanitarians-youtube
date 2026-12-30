# Frictional log — Vendor Intelligence update: How Fresh Is This?

## 2026-12-25 — weekly project-update reel (changelog), 16:9 + 9:16
Project: Mycroft Vendor Intelligence
PM: Tanmay Sangam

- **Drive:** https://drive.google.com/drive/folders/1zhv9xw6eNUDYDYet6ezF8uMIOTIlg__G

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md` (GATE P: PASS),
`PROOF-REVIEW.md` (8/12, gate PASS), `_qc/REPORT.md`, `vendor-intel-freshness.mp4`,
`short/vendor-intel-freshness-short.mp4`. Source: my PR (surface data freshness on every
brief). (YouTube: TBD.)

**What I was working on.** One ticket, two points: surface data freshness on every brief.
It's the sequel to the 2026-12-09 auth reel — same project, next change. The bug was quiet
but real: a brief built on three-month-old signals rendered identically to one built today.
The confidence layer already said how *much* evidence a brief had; it said nothing about how
*old* that evidence was. So a "high confidence" score could be describing the vendor now or
last quarter, and the reader had no way to tell. The throughline I wanted the viewer to keep
isn't about vendor intel at all: how much evidence ≠ how current, so surface the age, fail
soft, and don't let "visible" pretend to be "fixed."

**What I tried, and what I expected.**
* I expected the audio to run long — these changelogs are dense and the Shorts cap is 3:00 —
  so I budgeted the body beats tighter in the draft than the auth reel.

**Where it resisted, and what I did next.**
* The budget wasn't enough: first pass came in at **3:09** (189.5s), with B04 (the
  "why not frontend-only" beat) at nearly 33s on its own and the verdict at 30s. The
  frontend-only trap is genuinely hard to say briefly — it needs the setup (evidence has
  dates → take the max), the reversal (but evidence is the top-6 by importance, not
  recency), and the consequence (so it understates staleness, the one thing the banner
  exists to prevent). I trimmed in two rounds (five beats, then B00 and B04 again) and landed
  at **2:56**, no beat cut. Lesson logged: a beat that carries a *setup → reversal →
  consequence* argument wants ~30s; if two beats need that shape in one reel, budget it up
  front or split one into two.
* Everything else ran clean first time: cards legible, all the math symbols (`≤`, `>`, `→`,
  `≠`) present in the fonts (no repeat of the FlashAttention `N²` tofu bug — I avoided
  superscripts here), and the Short pipeline correct with `--out short/media` from the reel
  root and the stale `-916.mp4` stubs cleared.

**What Claude contributed, and what I did with it.**
* Mine: the topic, the scope decision (one ticket — follow-ups excluded), the throughline
  (how much ≠ how old; visible ≠ fixed), GATE P sign-off.
* Claude's: drafted the eight beats under DOUBLE-CHECK (every figure verbatim from my PR —
  95 days, 175 days / 4 signals, five tiers with exact boundaries, the aggregate-query
  reason, the fail-soft behaviour, "visible not fixed"), trimmed twice to fit the cap without
  cutting a beat, built both cuts, and ran PROOF (8/12, gate PASS) — flagging the
  importance-≠-recency reveal (B04) as the strongest 15 seconds and the honest-limit line
  (B05) as the integrity move.

**What I understand now, and what I still do not.**
* Understood: the sharp part of this ticket was never the banner — it was realizing the
  "obvious" frontend implementation (take the max date off the evidence already in the
  response) would have quietly understated staleness, because that evidence is the six most
  *important* signals per dimension, not the most recent. A freshness indicator that
  understates freshness is worse than none. That's why the age needs its own aggregate query.
* Still open: this reel makes staleness visible; it doesn't fix it. The data is old because
  collection hasn't run since September. The follow-ups (install the collector cron, run a
  full collection pass) are the actual fix — and "run a collection pass" would make a
  satisfying before/after update once the 95-day number goes green. Also honestly unverified:
  the banner's rendered styling (macOS blocked the preview tooling under Documents), so it
  should be eyeballed once in the real app before this is called done.
