"""What an agent run actually costs.

The price list says dollars per million tokens, so the obvious estimate is
(tokens in the task) x (price). That estimate is wrong for an agent, and not
by a little, because of two things the price list does not mention.

  1. Every step re-sends the whole conversation. The model is stateless, so
     step 6 pays for steps 1 through 5 again.
  2. A failed step is not free. The tokens were spent; the retry spends them
     again on top of a context that just grew.

Run it:  python3 cost.py
"""
from __future__ import annotations

PRICE_IN = 3.00 / 1_000_000    # dollars per input token
PRICE_OUT = 15.00 / 1_000_000  # dollars per output token

SYSTEM = 900       # tokens of system prompt and tool definitions, re-sent every step
TASK = 120         # the user's actual request
THOUGHT = 90       # tokens the model emits per step
OBSERVATION = 450  # tokens a tool returns per step


def one_shot() -> tuple[int, int]:
    """What the price list makes you expect: ask once, answer once."""
    return SYSTEM + TASK, THOUGHT


def agent_run(steps: int, retries_at: tuple[int, ...] = ()) -> tuple[int, int]:
    """A real loop. History accumulates, so every step pays for all the ones before it."""
    history = 0
    tokens_in = tokens_out = 0
    for step in range(1, steps + 1):
        attempts = 1 + sum(1 for r in retries_at if r == step)
        for _ in range(attempts):
            # the whole conversation goes up the wire again, every single time
            tokens_in += SYSTEM + TASK + history
            tokens_out += THOUGHT
            history += THOUGHT + OBSERVATION
    return tokens_in, tokens_out


def dollars(tokens_in: int, tokens_out: int) -> float:
    return tokens_in * PRICE_IN + tokens_out * PRICE_OUT


def show(label: str, tokens_in: int, tokens_out: int, baseline: float | None = None) -> float:
    cost = dollars(tokens_in, tokens_out)
    line = f"{label:34} {tokens_in:>8,} in {tokens_out:>7,} out   ${cost:.4f}"
    if baseline:
        line += f"   {cost / baseline:>5.1f}x"
    print(line)
    return cost


if __name__ == "__main__":
    print("One task. Same model. Same price list.\n")
    base = show("what the price list implies", *one_shot())
    print()
    for n in (3, 6, 12):
        show(f"a {n} step agent loop", *agent_run(n), baseline=base)
    print()
    clean = dollars(*agent_run(6))
    retried = dollars(*agent_run(6, retries_at=(4,)))
    show("6 steps, one retry at step 4", *agent_run(6, retries_at=(4,)), baseline=base)
    print(f"\nthat single retry cost ${retried - clean:.4f}, "
          f"{(retried - clean) / base:.1f}x the whole one-shot estimate")
    print("\nNothing here is the model getting more expensive.")
    print("It is the same price list, paid once per step, on a context that keeps growing.")
