# Week 36 work video FACTCHECK: "The Day Moves the Line" (final, 2026-12-24)

Every claim below is either measured by running the merged Python port from Mycroft pull request 123 (`33b7d1cfe`) as shown under "How to reproduce", or read from the merged files. All data is invented sample data; nothing here is advice. Status: **all 15 claims measured, derived or read from the code; none unverified.**

## Fixed case (clean sample set, AMD row)
60 shares, average cost 120.00, portfolio value 65,098.13, price 102.0000. Only the "09. change" field (today's move) is varied. (base value in the set: -2.25.)

## Claims
| # | Claim (as the film may say it) | Basis | Status |
|---|---|---|---|
| 1 | The workflow's "volatility" is the absolute day's change over the price, times the square root of 252, times 100. | Read in the workflow's own code node, `const volatility = Math.abs(dailyChange / currentPrice) * Math.sqrt(252) * 100;` (`data/mycroft-main/n8n-workflows/originals/n8n_Workflows/Risk_Management_Agent/Json_code.json`, node "Calculate Advanced Risk"), and in the Python version | VERIFIED (source) |
| 2 | The stop-loss is the average cost times (1 minus 8% widened by (1 plus volatility over 100)). | Same node: `baseStopLoss = 8`, `volatilityAdjustedStopLoss = baseStopLoss * (1 + volatility / 100)`, `stopLossPrice = avgCost * (1 - volatilityAdjustedStopLoss / 100)`; SELL is `currentPrice < stopLossPrice` | VERIFIED (source) |
| 3 | At a move of 0 the stop-loss line is 110.40; at 2.25 it is 107.04; at 5, 102.93; at 10, 95.46; at 20, 80.52. | the run under "How to reproduce" | MEASURED |
| 4 | The price stays 102 throughout; only the move changes. | the run sets one field | VERIFIED |
| 5 | The verdict is SELL at moves 0, 2.25, 5 and 5.62; TRIM 25% at 5.63, 10 and 20. | the run under "How to reproduce" | MEASURED |
| 6 | The flip is at an absolute move of 5.6222 (exact algebra 5.622221536..., the port agrees to the 1e-4 grid: first non-SELL at 5.6223). | the run under "How to reproduce", closed form | MEASURED + DERIVED |
| 7 | Same answer for a positive and a negative move of the same size (the code takes the absolute value). | the run, -5.62 SELL / -5.63 TRIM 25% | MEASURED |
| 8 | Reason: SELL needs price below the line, line = 120 times (1 minus 0.08 times (1 plus v/100)); with price 102 that needs v below 87.5, i.e. a move below 5.62. | algebra, checked against port | DERIVED + MEASURED |
| 9 | The risk score is 105 at 0, 125 at 5 and at 5.62, 100 at 5.63, 75 at 10 and 20. | the run under "How to reproduce" | MEASURED |
| 10 | So going from 5.62 to 5.63, a bigger day, the score falls from 125 to 100 and the action from SELL to TRIM 25%. | the run under "How to reproduce" | MEASURED |
| 11 | At 5.63 the line is 101.99, one cent under the price; at 5.62 it is 102.00. | the run (rounded to cents by the node's own toFixed) | MEASURED |
| 12 | The move is a whole-day change in dollars, divided by the price; the line is built from the cost, not from the price. | code | VERIFIED |
| 13 | Position stays "severely oversized" (9.4 percent of portfolio against 7.5) at every move, so TRIM 25% is the action once SELL stops. | code path; factor list in the run | MEASURED (factors at 0, 5.62, 5.63 all include "Position severely oversized"; 60x102/65098.13 = 9.40 percent) |
| 14 | The rule's prediction of the flip holds at another price: at price 108 it predicts a flip at a move of 1.701; the port (steps of 0.01) first stops saying SELL at 1.71. | the run under "How to reproduce" with the price field changed | MEASURED |
| 15 | Same at price 96: predicts 9.071; the port first stops saying SELL at 9.08. | same | MEASURED |

## Claims the film must NOT make
- That the design is wrong or bad: a volatility-scaled stop is a familiar idea; the film says what the code does at a stated input.
- That real markets look like this: the move is swept as an input, one at a time, on invented data. A move of 20 on a 102 price is a test input, not a forecast.
- Any statement about another person's work, or any advice. "Not investment advice" on screen.
- Adding the 150 / 100 finding, or the gate or parity findings, as arguments (other films' ground). They may appear only as one sentence of "what else is in the pull request".

## How to reproduce (from a clone of nikbearbrown/mycroft at `33b7d1cfe`, Python 3)
```python
import importlib.util, json
spec = importlib.util.spec_from_file_location("port", "scripts/tools/n8n-risk-management-agent-run-approved-tools.py")
port = importlib.util.module_from_spec(spec); spec.loader.exec_module(port)
doc = json.load(open("data/raw/n8n-risk-management-agent/sample/clean/inputs.json"))
row = next(r for r in doc["portfolio_rows"] if r["Ticker"] == "AMD")
quote = next(q for q in doc["quotes"] if q["Global Quote"]["01. symbol"] == "AMD")
def at(move, price=None):
    q = json.loads(json.dumps(quote)); q["Global Quote"]["09. change"] = repr(move)
    if price is not None: q["Global Quote"]["05. price"] = repr(price)
    r = port.calculate_advanced_risk(q, [row], "2026-12-24T00:00:00Z")
    return r["risk"]["stop_loss_price"], r["risk"]["risk_score"], r["recommendation"]["action"]
for m in (0, 2.25, 5, 5.62, 5.63, 10, 20): print(m, at(m))
```
Claims 14 and 15 use `at(move, 108)` and `at(move, 96)` in steps of 0.01 and report the first move whose action is not SELL. The flip for a price p is ((1 - p/120)/0.08 - 1) x 100 x p / (100 x sqrt(252)).

## Provenance of the film's other statements
"136 new files, none changed", "12 sample sets", "6 steps", "824 runs" are the pull request's own figures (`logs/n8n-risk-management-agent/README-steps-1-to-6-and-gate-check.md`, the parity check, the merged PR). The film does not repeat the PR's other findings.
