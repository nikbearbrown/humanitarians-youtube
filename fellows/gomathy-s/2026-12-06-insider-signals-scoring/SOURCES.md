# SOURCES — From 50,000 Insider Buys to 518 Strong Signals

Every study number comes from **committed** files in Gomathy S.'s Mycroft
insider-signals module, repository `GomathySelvamuthiah/mycroft`
(branch `feature/insider-trading-signals`), read with `git show <commit>:insider-signals/<file>`
from the local clone `~/Brutalist/mycroft-work`. The four commits:

| Commit | Date | What it adds |
|---|---|---|
| `9a21a37` | 2026-12-05 | fund-issuer lookup (`fund_lookup_summary.json`); Rules 12–14 registered |
| `838dde3` | 2026-12-06 | SIGNALS stage, Rule 13 clarifications, G4 cleared (RUN_LOG) |
| `78872e5` | 2026-12-06 | AGENT stage run `isa-20261206T070023Z` to the attestation gate |
| `2c52d54` | 2026-12-06 | G5 cleared: 25 of 25 sampled filing links resolve (RUN_LOG, status.md) |

Line numbers are at `2c52d54` unless stated. The working tree's uncommitted
changes (`.claude/hooks/*`) are not used. `clusters.json` and every other
gitignored data file are **not** used and were not opened.

**No return, price-move, outperformance or "signal works" result is stated or
implied anywhere in the reel.** None exists: `RUN_LOG.md` (SIGNALS entry, at
838dde3 l.91) "Rule 14 not run"; G4 "no returns read" (l.115); `status.md` l.55
"Next: G6 attestation …, Rule 14 backtest". B09 says plainly: "The backtest
hasn't been run."

## Study numbers

| On screen / spoken | Value | Source file (commit) | How |
|---|---|---|---|
| B02 "Verified buys" | **78,495** | `logs/RUN_LOG.md` l.193 funnel (838dde3 SIGNALS entry); `status.md` l.17 | — |
| B02 "Earlier filters (Rules 1–4, 10)" | **−15,449** | `RUN_LOG.md` l.193–194: Rule 2 699, Rule 1 3,032, Rule 3 4,028, Rule 4 5,630, Rule 10 2,060 | **DERIVED**: sum of the five, asserted in `scenes.py` |
| B02 "In scope" | **63,046** | `PRE_REGISTRATION.md` l.274 (Rule 12 counts: "In-scope eligible buys 63,046"); `RUN_LOG.md` (9a21a37 l.78) | 78,495 − 15,449 = 63,046 (asserted) |
| B02 "Fund issuers (Rule 12)" | **−12,600** | `PRE_REGISTRATION.md` l.274–275; `RUN_LOG.md` l.194 | — |
| B02, B00 command | **50,446** eligible buys | `PRE_REGISTRATION.md` l.275 ("50,446 remain"); `RUN_LOG.md` l.185, l.194; `status.md` l.17, l.50 | 63,046 − 12,600 = 50,446 (asserted) |
| B02 note; B02 narration "five hundred eight" | **508 of 4,005** issuers are funds | `data/verified/fund_lookup_summary.json` (`is_fund_true` 508, `issuers` 4005, `is_fund_unknown` 0; unchanged 9a21a37 → 2c52d54); `PRE_REGISTRATION.md` l.273 | 508 + 3,497 + 0 = 4,005 (asserted) |
| B02 footer | fund criteria: name, fund filings (N-CSR/N-CSRS/N-CEN/N-PORT), BDC election (N-54A), Schedule 12 | `PRE_REGISTRATION.md` Rule 12 criteria (a)–(d), l.244–257 | plain-English labels (INFERENCE below) |
| B03 | window d₀ → d₀ + 30 calendar days (inclusive); ≥ 2 distinct insiders = cluster; signal date = filing that brings the window to 2 insiders | `PRE_REGISTRATION.md` Rule 13, l.288–296 | the timeline itself is an **illustration** (labelled on screen) |
| B03 "Joint filers count as one insider" | overlapping owner-CIK sets merged into one insider | `PRE_REGISTRATION.md` Rule 13 l.283–286; Rule 5 l.63 | — |
| B04 role weights | CEO 3, CFO 3, Director 2, Other officer 1.5, 10% owner 1, Other 0.5 | `PRE_REGISTRATION.md` Rule 13 role table l.303–308 | CEO and CFO share a row on screen |
| B04 size factors | < $25,000 → 0; $25,000 to < $100,000 → 1; $100,000 to < $1,000,000 → 2; ≥ $1,000,000 → 3 | `PRE_REGISTRATION.md` Rule 13 size table l.318–323 | shown as "$25k", "$1M" |
| B04 formula | Score = Σ over distinct insiders (role weight × size factor) | `PRE_REGISTRATION.md` l.327 | — |
| B04 example | 3 × 2 + 2 × 1 = 8 | **ILLUSTRATION** (not a real cluster; labelled on screen) | CEO $250k → size 2; director $50k → size 1 (asserted) |
| B05 | T_strong = **12**; 90th percentile, nearest-rank, of all 4,341 cluster scores; from scores only | `PRE_REGISTRATION.md` l.329–332; `RUN_LOG.md` l.192; `status.md` l.17 | — |
| B05 rank **3,907** | ⌈0.9 × 4,341⌉ = ⌈3,906.9⌉ = 3,907 | Rule 13 definition ("take the ⌈0.9 n⌉-th") | **DERIVED** (asserted). The score distribution is not drawn: it is not in the four files |
| B05 limitation | threshold uses scores from the whole period | `PRE_REGISTRATION.md` l.331–332 ("Limitation, stated with every result") | — |
| B06 card | STRONG needs score ≥ T_strong; score > 0; ≥ 3 insiders, or ≥ 2 including a CEO or CFO; no member with `is_10b5_1 = plan` or `unknown` | `PRE_REGISTRATION.md` l.336–337; Rule 6 l.99 | "score > 0" is implied by ≥ 12 and not shown |
| B07, B09, B00 | **4,341** clusters; **518** STRONG; **3,823** WATCH | `RUN_LOG.md` l.186–188 (combined column); G4 l.115; G5 run l.12; `status.md` l.17 | 518 + 3,823 = 4,341 (asserted, typeset on screen) |
| B07 | SKIP **23,303** buys (**46.19%** of eligible) | `RUN_LOG.md` l.189–190, l.115 | 23,303 / 50,446 = 46.19% (asserted) |
| B07 | STRONG by period: 160 (2023 Q2 – 2024 Q2), 358 (2024 Q3 – 2026 Q3) | `RUN_LOG.md` l.187 | 160 + 358 = 518 (asserted) |
| B08 "28 of 28 values match" (G4) | `signals.py --check-prereg` 28 of 28 PASS: registered values compared with the code | `RUN_LOG.md` l.115, l.121, l.167 (838dde3); `status.md` l.17 | — |
| B08 "25 of 25 links resolve" (G5) | 25 sampled filing links, all HTTP 200, all resolve on sec.gov | `RUN_LOG.md` l.10, l.20–29 (2c52d54); `status.md` l.17, l.54 | — |
| B08 "No returns read" | SIGNALS read no return column; G4 "no returns read" | `RUN_LOG.md` l.115, l.150, l.162 | — |
| B09 "Backtest: not run" / "Rule 14 is next" | Rule 14 not run; next step | `RUN_LOG.md` (838dde3 l.91); `status.md` l.55 | — |

## Roundings and labels (INFERENCE, labelled)

- **"fifty thousand" / "50,000"** (title, B00, B11): rounding of 50,446 eligible buys. **INFERENCE (rounding).** The exact figure is on screen in B00's command and B02.
- **"about fifty thousand buys remain"** (B02): rounding of 50,446. **INFERENCE (rounding).**
- **"about forty-three hundred clusters"** (B07): rounding of 4,341. **INFERENCE (rounding).** Exact on screen.
- **"Strong signals"** (title, B00, B11) means clusters **labelled STRONG** under Rule 13. It is a label, not evidence of anything about prices or returns; B09 says so on screen and in the voice. **INFERENCE (terminology).**
- **"I drop five hundred eight fund issuers"** (B02): Rule 12 excludes their buys from clustering, scoring and the backtest; the buys stay in `data/verified/`. **INFERENCE (simplification).**
- **"Earlier filters (Rules 1–4, 10)"**: Rule 2 collapses repeated amendments (counted once) rather than dropping data; Rule 10 is instrument type. **INFERENCE (simplification).**
- **Fund criteria labels**: "fund filings" = N-CSR / N-CSRS / N-CEN / N-PORT on or after 2023-04-01; "BDC election" = N-54A in force during the study. **INFERENCE (plain-English label).**
- **"two or more insiders buying one stock within thirty days"** (B03): the window is anchored on the first unassigned eligible filing and is inclusive at d₀ + 30 *calendar* days, by filing date. **INFERENCE (simplification).**
- **"CEOs and CFOs weigh most"** (B04): weight 3, the highest role weight. **PASS (Rule 13 table).**
- **"no planned trades"** (B06): no member up to the signal date with a 10b5-1 plan flag or unknown status. **INFERENCE (simplification).**
- **"Both gates passed"** (B08): G4 and G5 were cleared by Gomathy S. (RUN_LOG l.10, l.115). G6 (attestation) is still pending and is not claimed.
- **"I" / "Hi, I am Gomathy"**: the script speaks in Gomathy's first person; the voice is Kokoro `af_bella`, an AI voice, disclosed on screen in B00 ("Narration: AI voice (Kokoro)").

## Underlying data

SEC, *Insider Transactions Data Sets*, 2023 Q2 – 2026 Q3,
https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets
(via the Mycroft pipeline; not re-read for this reel). Fund lookups: SEC EDGAR
submissions API (per `fund_lookup_summary.json`).
