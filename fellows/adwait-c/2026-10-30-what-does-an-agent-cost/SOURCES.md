# SOURCES — "What Does an Agent Cost?"

## The run every number comes from

```
cd fellows/adwait-c/2026-10-30-what-does-an-agent-cost
python3 cost.py
```

```
One task. Same model. Same price list.

what the price list implies           1,020 in      90 out   $0.0044

a 3 step agent loop                   4,680 in     270 out   $0.0181     4.1x
a 6 step agent loop                  14,220 in     540 out   $0.0508    11.5x
a 12 step agent loop                 47,880 in   1,080 out   $0.1598    36.2x

6 steps, one retry at step 4         18,480 in     630 out   $0.0649    14.7x

that single retry cost $0.0141, 3.2x the whole one-shot estimate

Nothing here is the model getting more expensive.
It is the same price list, paid once per step, on a context that keeps growing.
```

## Code shown on screen

`cost.py` in this folder, function `agent_run`, verbatim. The language badge reads python
because the file is Python.

## Assumptions, stated in the file and on screen

| Constant | Value | Meaning |
|---|---|---|
| `PRICE_IN` | $3.00 / 1M | input token price, illustrative |
| `PRICE_OUT` | $15.00 / 1M | output token price, illustrative |
| `SYSTEM` | 900 | system prompt and tool definitions, re-sent every step |
| `TASK` | 120 | the user's request |
| `THOUGHT` | 90 | tokens the model emits per step |
| `OBSERVATION` | 450 | tokens a tool returns per step |

B08 states on screen that every figure depends on these and that the viewer should replace
them. No vendor or model is named anywhere in the video.
