# FACTCHECK — Every Step Worked

Week ending 2026-12-11 · `ai-` track.

Every figure comes from `reliability_evidence.py`, shipped here. Seed
`20261211`, numpy only.

**Everything is computed twice.** Each headline number is derived in closed
form *and* independently confirmed by Monte Carlo simulation. That is not
decoration: the entire argument of this reel is arithmetic, so an algebra slip
would produce a confident, well-charted, completely wrong video with nothing
to catch it. Worst disagreement between the two across every figure:
**0.0048**.

---

## Verified — on screen or spoken

| # | Claim | Verdict | Source |
|---|---|---|---|
| 1 | 99% per step: 5 steps → **95.1%**, 20 → **81.8%**, 50 → **60.5%**, 100 → **36.6%** | ✅ | `collapse_at_99`; simulated 95.1 / 81.6 / 60.4 / 36.6 |
| 2 | Spoken "ninety-five", "eighty-two", "sixty", "thirty-seven" | ✅ | Rounded in speech; exact figures on screen |
| 3 | To finish 95% of runs over **20 steps**, each step needs **99.74%** | ✅ | `required`; 0.95^(1/20) |
| 4 | To finish 95% over **100 steps**, each step needs **99.95%** | ✅ | `required`; 0.95^(1/100) |
| 5 | "About 1 failure in 400" / "about 1 in 2,000" | ✅ | Exactly 1-in-390 and 1-in-1,950. **Both stated as approximations** on screen and in narration — see the correction note |
| 6 | 100 steps, 3 retries, no permanent failures → **effectively 100%** | ✅ | `retries[0].with_retries` = 0.999999. **Narration says "effectively a hundred", never "a hundred"** |
| 7 | Half of failures permanent → **60.6%** | ✅ | `retries[2]`; simulated 60.4% |
| 8 | All failures permanent → **36.6%**, identical to no retries | ✅ | `retries[4]`; retries buy exactly nothing |
| 9 | The no-retry bar is the same on every row of B04 | ✅ | By construction — the permanent share only affects what a retry can recover |

## A rounding tightened before render

The first draft stated the required reliabilities as flat ratios: *"one
failure in four hundred"* and *"one in two thousand"*. The exact figures are
**1 in 390** and **1 in 1,950** — the second is a 2.5% overstatement in the
direction that makes the argument sound stronger.

Both are now prefixed with "about", on the cards and in the narration. A
rounding that flatters the point is still a rounding that flatters the point,
and the fix costs one word.

## The model behind the retry figures

Stated plainly, because the result depends entirely on it. A step attempt
fails with probability `q = 1 − p`. Of that failure:

- a share is **permanent for that input** — a malformed record, an unsupported
  case, a prompt the model will not handle. No number of retries recovers it.
- the rest is **transient** — each attempt is an independent roll.

So one step, with `k` retries allowed:

```
P(step eventually succeeds) = (1 − q·f) · (1 − (q·(1−f))^(k+1))
```

where `f` is the permanent share. At `f = 0` this is the familiar
retries-fix-everything result; at `f = 1` it collapses to `p`, which is why
the last row of B04 shows retries achieving nothing at all.

## Claims considered and cut

- **Correlated failures across steps.** Real agent chains are worse than this
  model: a bad step corrupts its successors, so failures are not independent.
  That makes the true numbers *worse* than shown, which is precisely why it
  was not included — a reel cannot claim a bound it has not measured, even a
  conservative one.
- **Any figure for real LLM step reliability.** No source. The reel uses 99%
  as a stated assumption, never as a measurement of any model.
- **A recommended pipeline length or retry count.** Depends entirely on the
  permanent share, which is the thing the reel tells you to go and measure.
- **Latency or cost of retries.** Real and relevant; out of scope and
  unmeasured here.

## Scope

Independent steps, a stated two-part failure model, and arithmetic. No
model is called and no real pipeline is instrumented. The mechanism is
general; every number is a consequence of the assumptions on screen.
