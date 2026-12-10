# Teaching an Agent When to Stop — Sprint 2

**Series:** Agentic Runway-Risk Intelligence Pipeline — Sprint 2  
**Channel:** @HumanitariansAI  
**Date:** 2026-09-25  

## Description

Sprint 2 of the Agentic Runway-Risk Intelligence Pipeline: building a LangGraph research agent that decides what to search, when it has enough, and when to stop. The teach: a real agent isn't one that loops forever — it's one that knows when to quit.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | Foundation is built — this week: the agent that actually gathers signals. |
| B01 | Problem | An agent that just loops is dangerous; without a stopping rule it spins forever or hallucinates completion. |
| B02 | Ask | Build the agent as a state machine: plan, search, decide — with three explicit ways to stop. |
| B03 | Code | The decide step: enough signals, max rounds reached, or no new results — all three checked every loop. |
| B04 | Output | Agent running on real news: narrow search → one signal → widens → finds more → stops when satisfied. |
| B05 | Change | Every gathered signal still marked UNVALIDATED — the agent collects, humans decide what counts. |
| BVDT | Verdict | The impressive part of an agent isn't acting — it's stopping on principle, not exhaustion. |
| BHTF | Your Turn | When building or using an agent, ask: when does it stop, and what does it report when it can't finish? |
| BOUT | Outro | Next week: a language model reads the headlines and turns them into structured signals. |

## Key Takeaway

> "A real agent isn't one that loops forever — it's one that knows when to quit."
