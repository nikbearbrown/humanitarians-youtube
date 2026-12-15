# SOURCES — SAGE: The AI Compliance Assistant That Shows Its Evidence

Saved copies are in `evidence/` (repo files as of the pinned commit, local run output, and web pages with text extracted for the checks).

| Source | URL | Saved as | Used in |
|---|---|---|---|
| SAGE repo, branch feature/agent-mcp at 5927166: README, docs/results.md, ADRs 0001–0004, threat model, docs/design/01-problem.md (draft), code excerpts | https://github.com/YeshwanthBalaji0412/SAGE-SecureAIGovernanceEngine (public repo, branch feature/agent-mcp) | evidence/repo/ | B00–B13 |
| SAGE stored eval run, gpt-4o, eval set v1.2 (`answers_20261215T163333Z`, commit 3678802) | local | evidence/repo/answers_20261215T163333Z_3678802.excerpt.json | B04, B11 |
| Local run, 15 Dec 2026, commit 5927166: `pytest -q` and `python evals/run_eval.py security` (offline, no API key) | local | evidence/runs/ | B10 |
| Under30CEO, "Compliance Software Goes Agentic: Norm Ai Raises $120M", 9 July 2026 | https://www.under30ceo.com/compliance-software-norm-ai-series-c/ | evidence/web/normai-series-c-under30ceo.html/.txt | B03 |
| FinTech Global, "Norm Ai launches compliance agent for Microsoft 365", 22 May 2026 | https://fintech.global/2026/05/22/norm-ai-launches-compliance-agent-for-microsoft-365/ | evidence/web/normai-m365-fintechglobal.html/.txt | B03 |
| FINRA, Regulatory Notice 26-14, "FINRA Requests Comment on Proposed Changes to Modernize Rule 2210", 9 July 2026 | https://www.finra.org/sites/default/files/2026-07/Regulatory-Notice-26-14.pdf | evidence/web/finra-rn-26-14.pdf/.txt | B03, B12 |
| Kiteworks, "AI Compliance Challenges: Teams Struggle with Trust & Data" | https://www.kiteworks.com/regulatory-compliance/ai-compliance-challenges-data-trust/ | evidence/web/kiteworks-ai-trust.html/.txt | B03 |
| OWASP, LLM01:2025 Prompt Injection | https://genai.owasp.org/llmrisk/llm01-prompt-injection/ | evidence/web/owasp-llm01.html/.txt | B09 |
| Model Context Protocol, introduction | https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro | evidence/web/mcp-intro.html/.txt | B12 |
| Microsoft Learn, Copilot Studio and MCP | https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-mcp | evidence/web/copilot-studio-mcp.html/.txt | B12 |
| RegNLP, ObliQA dataset (Apache-2.0) | https://huggingface.co/datasets/RegNLP/ObliQA | evidence/web/obliqa-hf.html/.txt | B07 |

**Logos:** toolkit `icons/logos/` — Norm Ai, FINRA, Chroma, Langfuse, LiteLLM and MCP were added for this film from each project's own published mark; Hugging Face, OpenAI, LangChain, PostgreSQL, FastAPI, Streamlit, Docker, Claude, ChatGPT and Microsoft were already there.
