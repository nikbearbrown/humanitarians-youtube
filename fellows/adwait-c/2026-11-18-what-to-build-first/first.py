"""What to build first, when you are going to build an agent anyway.

Everything in this series was one question wearing different clothes: how do
you know whether the thing worked? Each week answered it for one piece.

  verification   can anything but a human check the output?
  evidence       does every claim point at something retrievable?
  trace          will you be able to ask why, after it breaks?
  escalation     is the consequence of each action written down in advance?
  budget         do you know what one real run costs?

This file scores four ordinary tasks against those five and prints what to
build FIRST. The answer is never the agent.

Run it:  python3 first.py
"""
from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    name: str
    verifiable: bool   # something other than a human can check the output
    grounded: bool     # every claim points at a retrievable source
    traced: bool       # a schema exists that answers "why" afterwards
    bounded: bool      # per-action consequence is written down in advance
    costed: bool       # one real run has been measured, not estimated


TASKS = [
    Task("triage support tickets",   verifiable=True,  grounded=True,
         traced=False, bounded=False, costed=False),
    Task("summarise earnings calls", verifiable=False, grounded=True,
         traced=False, bounded=True,  costed=False),
    Task("diagnose prod incidents",  verifiable=True,  grounded=True,
         traced=True,  bounded=True,  costed=False),
    Task("auto-reply to customers",  verifiable=False, grounded=False,
         traced=False, bounded=False, costed=False),
]

# Order matters. Each is a prerequisite for trusting the one after it.
GATES = [
    ("verifiable", "an evaluator",   "you cannot improve what you cannot score"),
    ("grounded",   "retrieval with citations", "an unsourced claim cannot be checked"),
    ("bounded",    "an escalation policy", "consequence per action, decided before the run"),
    ("traced",     "a trace schema",  "the questions you will ask at 3am"),
    ("costed",     "one measured run", "steps times context times retries"),
]


def what_first(t: Task) -> tuple[str, str, int]:
    missing = [(g, build, why) for g, build, why in GATES if not getattr(t, g)]
    if not missing:
        return ("the agent itself", "all five hold", 0)
    _g, build, why = missing[0]
    return (build, why, len(missing))


if __name__ == "__main__":
    print(f"{'task':28} {'missing':>8}   build first")
    print("-" * 78)
    for t in TASKS:
        build, why, n = what_first(t)
        print(f"{t.name:28} {n:>8}   {build}")
        print(f"{'':28} {'':>8}   because {why}")
    print()
    ready = [t.name for t in TASKS if what_first(t)[2] == 0]
    print(f"tasks ready for an agent today: {len(ready)} of {len(TASKS)}")
    print("\nNone of the five things to build first is the agent.")
    print("Every one of them is how you find out whether the agent worked.")
