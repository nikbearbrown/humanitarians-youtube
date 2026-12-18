# Week 15 Summary: How Uber Evals 1 Million Agent Skill Invocations a Month

Uber Engineering scaled its internal agent skills marketplace from **1 skill to 5,000+ skills in one year** and crossed **1M+ monthly invocations** across Claude Code, Codex, OpenCode, and Cursor.

## Video Links

- [16:9 video](https://drive.google.com/file/d/1bSGDrRV0xyjw7VBPtXfjI5NVFxBf1vWv/view?usp=drive_link)
- [9:16 video](https://drive.google.com/file/d/1ZXoSygRJIZ5uKt_JZ5fCTwTraCIV-Cd0/view?usp=drive_link)

---

## Key Engineering Lessons

- **Progressive Loading**: ~100 tokens always loaded → <500-line body on trigger → scripts on demand.
- **Blind Ablation (Warehouse Query)**: **87%** blind win rate with skill; without it: **6× more tool errors**, **+31% slower**, **+13% more tool calls**.
- **Code Mode & Cost Levers**: **1.4M → 900 tokens** (Fig. 14 est. for a 50-row query), **−46%** tracing cost via cheaper worker subagent, **−32%** search cost via load-time script.
- **Self-Reporting Agents (`log-papercut`)**: Thousands of bugs filed by agents in 3 months, hundreds fixed.

---

## Source

- [Optimizing Uber's Agent Skills](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/) (Uber Engineering, Nov 23, 2026)

---

*Created by Hrishikesh for RamanEffect.*  
*Tags: #Shorts #UberEngineering #AgentSkills #AIAgents #ClaudeCode #LLMEvals #CodeMode #MCP #AIEngineering #RamanEffect*