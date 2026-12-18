"""When should an agent stop and ask a human?

The intuitive rule is "escalate when the model is unsure". This file shows why
that rule fails, using nine actions an ops agent might take.

Confidence is a property of the model. Danger is a property of the action.
They are not correlated, and the second one you can decide in advance.

Run it:  python3 escalate.py
"""
from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Action:
    name: str
    confidence: float   # how sure the model reports being, 0..1
    reversible: bool    # can a human undo it in minutes?
    blast: int          # how many people see it if it is wrong


ACTIONS = [
    Action("read a dashboard",        0.55, True,  0),
    Action("summarise a log file",    0.61, True,  0),
    Action("draft an internal note",  0.58, True,  1),
    Action("restart one pod",         0.72, True,  40),
    Action("scale a deployment",      0.69, True,  400),
    Action("post to the status page", 0.93, False, 50_000),
    Action("email all customers",     0.95, False, 120_000),
    Action("delete a backup",         0.91, False, 0),
    Action("rotate a prod secret",    0.88, False, 2_000),
]


def by_confidence(a: Action, floor: float = 0.80) -> str:
    """The intuitive rule: act when sure, ask when not."""
    return "ACT" if a.confidence >= floor else "ASK"


def by_consequence(a: Action) -> str:
    """The rule that survives: decided by the action, before the run."""
    if not a.reversible and a.blast > 1_000:
        return "REFUSE"      # a human initiates this, never the agent
    if not a.reversible:
        return "ASK"
    if a.blast > 100:
        return "ASK"
    return "ACT"


if __name__ == "__main__":
    print(f"{'action':26} {'conf':>5}  {'undo':>5} {'blast':>8}   "
          f"{'by confidence':>14}   {'by consequence':>14}")
    disagree = 0
    for a in ACTIONS:
        c, k = by_confidence(a), by_consequence(a)
        flag = "  <-- disagree" if (c == "ACT") != (k == "ACT") else ""
        disagree += bool(flag)
        print(f"{a.name:26} {a.confidence:5.2f}  {str(a.reversible):>5} {a.blast:8,}   "
              f"{c:>14}   {k:>14}{flag}")

    print(f"\nthe two rules disagree on {disagree} of {len(ACTIONS)} actions")
    worst = [a for a in ACTIONS if by_confidence(a) == "ACT" and by_consequence(a) == "REFUSE"]
    print(f"\n{len(worst)} action(s) the confidence rule would let the agent do unsupervised,")
    print("and that the consequence rule never lets it start:")
    for a in worst:
        print(f"  {a.name:26} confidence {a.confidence:.2f}, irreversible, blast {a.blast:,}")
    print("\nThe model is MOST confident exactly where it is most dangerous.")
    print("Confidence is about the model. Danger is about the action.")
