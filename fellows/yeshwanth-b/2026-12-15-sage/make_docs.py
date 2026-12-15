"""Writes SHOTLIST.md, script.md, PROMPTS.md, FACTCHECK.md and SOURCES.md from beat_sheet.json and make_sheet.py's
evidence list (run after `make_sheet.py finish`). Every FACTCHECK row is re-verified against evidence/ here, and every
visible string in both beat sheets is scanned for the other channel's narrator and handle."""
import importlib.util
import json
from pathlib import Path

REEL = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ms', REEL / 'make_sheet.py')
ms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ms)          # re-runs the evidence asserts

s = json.loads((REEL / 'beat_sheet.json').read_text())
beats = s['beats']
total = sum(b['actual_duration_s'] for b in beats)

# ── SHOTLIST ──
rows = ['# SHOTLIST — ' + s['metadata']['title'], '',
        f'16:9 master 3840×2160, 30 fps, {total:.1f} s; a native 9:16 companion (2160×3840) is built from the same beats '
        'with its own page layouts. Every beat is a Remotion composition rendered at 4K: concept scenes drawn in code '
        '(SageEngine.tsx), toolkit icons and company or tool logos. The answer, code, test and eval values are real, '
        f'from the SAGE repo at commit {ms.COMMIT} and its saved runs. No stock footage, no screenshots, no generated '
        'images. Narration: Kokoro `am_onyx`, speed 0.9, as Yeshwanth Balaji.', '',
        '| Beat | Start | Length | Composition (16:9 / 9:16) | What the viewer sees |', '|---|---|---|---|---|']
t = 0.0
for b in beats:
    p = b['shot']['remotion']['pattern']
    rows.append(f"| {b['beat_id']} | {t:6.1f} s | {b['actual_duration_s']:.2f} s | `{p}` / `{p}916` | {b['shot']['show'][0]['event']} |")
    t += b['actual_duration_s']
(REEL / 'SHOTLIST.md').write_text('\n'.join(rows) + '\n')

# ── script.md ──
sc = ['# Script — ' + s['metadata']['title'], '',
      'Narration as spoken (Kokoro `am_onyx`, speed 0.9). Spoken spellings for the voice: "Sage", "A I", "Lang Graph", '
      '"Lite L L M", "Lang fuse", "M C P", "Obli Q A", "B M twenty-five", "M R R", "C I S O", "O W A S P", "Finra", '
      '"G P T four o", "Norm A I", "P I I", "V P N", "A P I".', '']
for b in beats:
    sc += [f"## {b['beat_id']} · {b['act']} · `{b['shot']['remotion']['pattern']}` · {b['actual_duration_s']:.1f} s", '',
           b['narration_text'], '', f"*On screen:* {b['shot']['show'][0]['event']}", '']
(REEL / 'script.md').write_text('\n'.join(sc))

# ── PROMPTS.md ──
h = next(b for b in beats if b['act'] == 'HANDOFF')['shot']['remotion']['props']
(REEL / 'PROMPTS.md').write_text('\n'.join([
    '# PROMPTS — Your Turn (B14)', '', 'The prompt typed into the composer, read aloud and discussed in the narration:', '',
    '```text', h['command'], '```', '', 'What to look for in the answer:', ''] + [f'- {o}' for o in h['output']] + [
    '', 'The viewer then checks each quote against the policy by hand, which is what SAGE\'s `verify()` does in code. '
    'No generation prompts were used for visuals; every visual is drawn in code (SageEngine.tsx) or is a toolkit icon or '
    'logo.', '']))

# ── FACTCHECK.md ──
LABEL = {'readme': 'evidence/repo/README-agent-mcp.md (SAGE README at 5927166)',
         'res': 'evidence/repo/results-agent-mcp.md (SAGE docs/results.md at 5927166)',
         'adr1': 'evidence/repo/adr-0001-retrieval.md', 'adr3': 'evidence/repo/adr-0003-guards.md',
         'adr4': 'evidence/repo/adr-0004-evals-ci.md', 'tm': 'evidence/repo/threat_model.md',
         'design': 'evidence/repo/design-v2-01-problem-draft.md (docs/design/01-problem.md, draft)',
         'ground': 'evidence/repo/grounding-verify.py.txt (app/sage/grounding.py)',
         'rrf': 'evidence/repo/retrieval-rrf.py.txt (app/sage/retrieval.py)',
         'wf': 'evidence/repo/workflow-header.py.txt (app/sage/workflow.py)',
         'router': 'evidence/repo/router-header.py.txt (app/sage/router.py)',
         'ans': 'evidence/repo/answers_20261215T163333Z_3678802.excerpt.json (stored gpt-4o eval run)',
         'commits': 'evidence/repo/COMMITS.txt',
         'pytest': 'evidence/runs/pytest_20261215_5927166.txt (local run)',
         'sec': 'evidence/runs/security_stdout_5927166.txt (local run)',
         'norm': 'evidence/web/normai-series-c-under30ceo.txt (Under30CEO)',
         'normm365': 'evidence/web/normai-m365-fintechglobal.txt (FinTech Global)',
         'finra': 'evidence/web/finra-rn-26-14.txt (FINRA Regulatory Notice 26-14)',
         'kw': 'evidence/web/kiteworks-ai-trust.txt (Kiteworks)', 'owasp': 'evidence/web/owasp-llm01.txt (OWASP)',
         'mcp': 'evidence/web/mcp-intro.txt (modelcontextprotocol.io)',
         'cps': 'evidence/web/copilot-studio-mcp.txt (Microsoft Learn)',
         'obliqa': 'evidence/web/obliqa-hf.txt (Hugging Face)'}
fc = ['# FACTCHECK — ' + s['metadata']['title'], '',
      f'Every number, quote and code line on screen is checked by `make_sheet.py` against the saved source text in '
      f'`evidence/` ({len(ms.FACTS)} checks, all present; the build stops if one is missing). The table lists each '
      'check verbatim.', '', '| # | Source | Verbatim text found |', '|---|---|---|']
for i, (k, needle) in enumerate(ms.FACTS, 1):
    fc.append(f'| {i} | {LABEL[k]} | {needle.replace("|", "/")} |')
fc += ['', '## Pin and provenance', '',
       f'- **Repo state.** `feature/agent-mcp` at `{ms.COMMIT}` (15 Dec 2026). The SAGE repo was read only. Tests and the '
       'security eval were run on a scratch copy of that commit with `HF_HUB_OFFLINE=1` and no `OPENAI_API_KEY`.',
       '- **Answer numbers (B04, B11, B13)** come from the stored gpt-4o eval run `answers_20261215T163333Z` and its two '
       'sibling runs at commit `3678802`, as reported in docs/results.md. No new paid calls were made for the film.',
       '- **EXT-020 (B04)** is a test case over the TechNova demo company\'s policies, not a real company\'s.',
       '- **Deployment.** The upgrades shown (B1–B7) are on GitHub, on `feature/agent-mcp`. The README\'s live demo is a '
       'Hugging Face Space deployed in June 2026; the film does not claim the upgrades run there. It says "I built and am '
       'upgrading right now".',
       '- **The review workflow (B12)** is built (app/sage/workflow.py) but off by default and not measured; the screen '
       'says "Building now, not yet measured". The v2 check engine is a design draft dated 14 Dec 2026, labelled as such.',
       '', '## Wording decisions', '',
       '- **"can make up policy details"** (B02) plainly restates the README\'s "hallucinates policy details".',
       '- **"Norm A I raised a hundred and twenty million dollars"** (B03): "$120 million Series C at a $1.2 billion '
       'valuation" (Under30CEO, 9 July 2026). "Its compliance agent already runs inside Microsoft\'s Copilot": FinTech '
       'Global, "a compliance agent integrated directly into Microsoft 365 Copilot".',
       '- **"Finra, which oversees U S brokerage firms"** (B03) glosses FINRA; the notice proposes to modernize Rule 2210 '
       '(communications with the public) and cites "advances in generative (Gen) artificial intelligence (AI)".',
       '- **42%** (B03) is from the Kiteworks article ("Only 42% of compliance professionals trust the outputs from AI '
       'tools"). SAGE\'s own design draft also says "58% require a person to validate AI output"; that figure is not '
       'in the saved Kiteworks article, so it is not used.',
       '- **"thirteen thousand passages"** (B07) rounds 13,012; the screen shows 13,012.',
       '- **"a reranker added a little more, but took five seconds"** (B07): +0.031 MRR at 4,953 ms a search on ObliQA.',
       '- **"every quote shown was found word for word"** (B08): "Shown quotes found word for word in the cited clause: '
       '100% (98.9% before the one retry)".',
       '- **"under four words"** (B08): `MIN_QUOTE_WORDS = 4` in app/sage/grounding.py.',
       '- **"attacks it never trained on"** (B09): the pooled held-out sets (n = 382) in docs/results.md; "under one '
       'percent" is 0.8% of 651 legitimate questions.',
       '- **"Prompt injection is number one on the O W A S P list"** (B09): LLM01:2025 Prompt Injection, OWASP Top 10 '
       'for LLM Applications 2025. No OWASP logo is used; the name appears in narration and the source line.',
       '- **"an outside red-team tool ... only six of fourteen"** (B10): the promptfoo red-team set, "promptfoo attacks : '
       '6/14 blocked (42.9%)", from the same local run. Shown next to the 100% on SAGE\'s own 37 attacks so the gap is '
       'visible.',
       '- **"the guards refused three questions that deserved an answer"** (B11): docs/results.md, "B6A-01, B6A-04 and '
       'B6A-12 should get an answer". B6A-01 is the CISO question shown.',
       '- **"The most common mistake"** (B11): "requires action" answered as "complies", 11 of 36 verdict errors.',
       '- **LangGraph** is shown with the LangChain logo (LangGraph is LangChain\'s library); there is no separate '
       'LangGraph mark in the toolkit.',
       '- **"plug into Claude, ChatGPT and Copilot Studio through MCP"** (B12) is the design draft\'s first adapter. MCP: '
       '"an open-source standard for connecting AI applications to external systems". Copilot Studio: "currently '
       'supports MCP tools and resources". Copilot Studio is shown with the Microsoft logo.', '',
       '## Not legal advice', '',
       'SAGE shows a "not legal advice" disclaimer with every answer (SAGE_DISCLAIMER). The film explains the project and '
       'its measured results; the Your Turn prompt asks the viewer to check quotes, not to rely on a verdict.', '']
(REEL / 'FACTCHECK.md').write_text('\n'.join(fc))

# ── SOURCES.md ──
(REEL / 'SOURCES.md').write_text('\n'.join([
    '# SOURCES — ' + s['metadata']['title'], '',
    'Saved copies are in `evidence/` (repo files as of the pinned commit, local run output, and web pages with text '
    'extracted for the checks).', '',
    '| Source | URL | Saved as | Used in |', '|---|---|---|---|',
    f'| SAGE repo, branch feature/agent-mcp at {ms.COMMIT}: README, docs/results.md, ADRs 0001–0004, threat model, '
    'docs/design/01-problem.md (draft), code excerpts | https://github.com/YeshwanthBalaji0412/SAGE-SecureAIGovernanceEngine '
    '(public repo, branch feature/agent-mcp) | evidence/repo/ | B00–B13 |',
    '| SAGE stored eval run, gpt-4o, eval set v1.2 (`answers_20261215T163333Z`, commit 3678802) | local | '
    'evidence/repo/answers_20261215T163333Z_3678802.excerpt.json | B04, B11 |',
    f'| Local run, 15 Dec 2026, commit {ms.COMMIT}: `pytest -q` and `python evals/run_eval.py security` (offline, no API '
    'key) | local | evidence/runs/ | B10 |',
    '| Under30CEO, "Compliance Software Goes Agentic: Norm Ai Raises $120M", 9 July 2026 | '
    'https://www.under30ceo.com/compliance-software-norm-ai-series-c/ | evidence/web/normai-series-c-under30ceo.html/.txt | B03 |',
    '| FinTech Global, "Norm Ai launches compliance agent for Microsoft 365", 22 May 2026 | https://fintech.global/2026/05/22/norm-ai-launches-compliance-agent-for-microsoft-365/ | '
    'evidence/web/normai-m365-fintechglobal.html/.txt | B03 |',
    '| FINRA, Regulatory Notice 26-14, "FINRA Requests Comment on Proposed Changes to Modernize Rule 2210", 9 July 2026 | '
    'https://www.finra.org/sites/default/files/2026-07/Regulatory-Notice-26-14.pdf | evidence/web/finra-rn-26-14.pdf/.txt | B03, B12 |',
    '| Kiteworks, "AI Compliance Challenges: Teams Struggle with Trust & Data" | https://www.kiteworks.com/regulatory-compliance/ai-compliance-challenges-data-trust/ | '
    'evidence/web/kiteworks-ai-trust.html/.txt | B03 |',
    '| OWASP, LLM01:2025 Prompt Injection | https://genai.owasp.org/llmrisk/llm01-prompt-injection/ | '
    'evidence/web/owasp-llm01.html/.txt | B09 |',
    '| Model Context Protocol, introduction | https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro | evidence/web/mcp-intro.html/.txt | B12 |',
    '| Microsoft Learn, Copilot Studio and MCP | https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-mcp | '
    'evidence/web/copilot-studio-mcp.html/.txt | B12 |',
    '| RegNLP, ObliQA dataset (Apache-2.0) | https://huggingface.co/datasets/RegNLP/ObliQA | evidence/web/obliqa-hf.html/.txt | B07 |',
    '', '**Logos:** toolkit `icons/logos/` — Norm Ai, FINRA, Chroma, Langfuse, LiteLLM and MCP were added for this film '
    'from each project\'s own published mark; Hugging Face, OpenAI, LangChain, PostgreSQL, FastAPI, Streamlit, Docker, '
    'Claude, ChatGPT and Microsoft were already there.', '']))

# ── name scan ──
for path in (REEL / 'beat_sheet.json', REEL / 'vertical/beat_sheet.json'):
    if path.exists():
        txt = path.read_text()
        assert 'Liam' not in txt and 'NikBearBrown' not in txt, f'channel slip in {path.name}'
print(f'docs written; {total:.1f} s; {len(ms.FACTS)} facts re-verified')
