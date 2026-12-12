# SHOTLIST — "Mind the 100% Line." (resource over-allocation)

| Beat | Act | Pattern | What's on screen |
|---|---|---|---|
| B00 | INTRO | ClaudeComposerAsk | Sanjana greeting; @HumanitariansAI; the capacity ask |
| B01 | PROBLEM + FRAMEWORK | ResourceBoard (rubric) | Sum each person × all projects; >100% = OVER |
| B02 | ASK | ClaudeComposerAsk | Pass 1 — "do we have capacity? check the team total" |
| B03 | CODE | ClaudeCodeBeat | resources.py aggregate() — total demand vs head-count |
| B04 | OUTPUT v1 | ResourceBoard (aggregate) | 96% team utilization — "looks fine" (the trap) |
| B05 | CHANGE | ClaudeComposerAsk | Pass 2 — sum per person, flag >100% |
| B06 | CODE | ClaudeCodeBeat | resources.py by_person() — load per person |
| B07 | OUTPUT v2 | ResourceBoard (people) | 3 over 100% (125/125/110), Raj slack 35% |
| B08 | SUMMARY | ResourceBoard (people) | The method + limits (planned not actual; 100% is a ceiling) |
| B09 | NEXT STEPS | ClaudeComposerAsk | Handoff prompt for Sanjana (rebalance to slack) |
| B10 | OUTRO | HaiOutro | "Mind the 100% Line." + Humanitarians AI + @HumanitariansAI |
