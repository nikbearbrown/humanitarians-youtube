"""You cannot debug what you never recorded.

An agent that fails in production leaves you whatever its trace happens to
contain. Not what you wish it contained. This file runs a small agent loop
twice, once with the trace most people write and once with the trace that
answers questions, and then asks the same five questions of both.

The fifth question is the point: it is unanswerable from either trace,
because neither recorded the field it needs. Adding a field later does not
recover yesterday's incident.

Run it:  python3 trace.py
"""
from __future__ import annotations
import json
import random

random.seed(7)  # deterministic, so the printed numbers reproduce exactly

TOOLS = ["search_docs", "query_db", "send_email"]


def run_agent(thin: bool) -> list[dict]:
    """One agent run. `thin` writes the log people actually write."""
    trace, history = [], 0
    for step in range(1, 7):
        tool = TOOLS[step % len(TOOLS)]
        latency_ms = random.randint(40, 900)
        failed = step == 4
        history += 540
        if thin:
            # the log almost everyone ships: it says something happened
            trace.append({"step": step, "msg": f"called {tool}"})
        else:
            # the log that answers questions later
            trace.append({
                "step": step,
                "tool": tool,
                "ok": not failed,
                "latency_ms": latency_ms,
                "retry_of": step if failed else None,
                "ctx_tokens": history,
                "decided_because": f"needed {tool} to progress",
            })
    return trace


QUESTIONS = [
    ("Which tool was slowest?",            lambda t: "latency_ms" in t[0]),
    ("Did anything fail and get retried?", lambda t: "ok" in t[0]),
    ("How big was context at the end?",    lambda t: "ctx_tokens" in t[0]),
    ("Why did it choose that tool?",       lambda t: "decided_because" in t[0]),
    ("Did the user get a useful answer?",  lambda t: "user_rating" in t[0]),
]


def interrogate(label: str, trace: list[dict]) -> None:
    print(f"\n{label}")
    print(f"  one record: {json.dumps(trace[0])}")
    for q, can_answer in QUESTIONS:
        mark = "yes" if can_answer(trace) else "NO "
        print(f"  {mark}  {q}")


if __name__ == "__main__":
    thin, rich = run_agent(thin=True), run_agent(thin=False)
    interrogate("the trace most people write", thin)
    interrogate("the trace that answers questions", rich)

    slowest = max(rich, key=lambda r: r["latency_ms"])
    print(f"\nfrom the second trace only:")
    print(f"  slowest step      {slowest['step']} ({slowest['tool']}, {slowest['latency_ms']}ms)")
    print(f"  failed step       {[r['step'] for r in rich if not r['ok']]}")
    print(f"  final context     {rich[-1]['ctx_tokens']} tokens")
    print(f"\nNeither trace answers the last question.")
    print("No field was recorded for it, and no amount of querying invents one.")
