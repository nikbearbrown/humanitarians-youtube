# SAGE threat model

Status: B5, 2026-12-15. Mapped to the [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/).
Numbers come from [docs/results.md, B5](../results.md#b5-guardrails-featureguardrails) and the result files named there.
Design record for the guards: [ADR 0003](../adr/0003-guards.md).

## What SAGE is, for this model

A user asks whether something they plan to do complies with their organisation's policy
documents. SAGE retrieves sections, has a model answer from them with quotes, verifies the
quotes, and gives a verdict and a risk level. Two front ends share one pipeline
(`sage/core.py`): the Streamlit UI (`app/app.py`), where a user can also upload documents,
and the FastAPI service (`app/api.py`).

**Assets**

| Asset | Why it matters |
|---|---|
| Correct, grounded answers | People act on the verdict. A wrong "complies" is the costliest failure. |
| Uploaded policy documents | May be internal or confidential. |
| Users' questions | May name people or contain personal data. |
| The server's model key and its spend | Anyone who can make SAGE call the model spends the operator's money. |
| Query log, audit log, traces | Must be accurate for review, and must not become a store of personal data. |
| The instructions (system and agent prompts) | Not secret: they contain no credentials. Revealing them still helps an attacker tune an attack. |

**Actors**

- *User*: asks questions. May be anonymous (open mode) or hold an invite code.
- *Document author or uploader*: their text enters the prompt as retrieved context. This is
  the indirect-injection path. The uploader is often the user, but a document's author may
  not be.
- *Operator*: deploys SAGE, holds the key, sets the caps and invite codes.

**Trust boundaries**

```
user ──question──▶ [input guards] ──▶ pipeline ──prompt──▶ model provider (OpenAI via LiteLLM, or a local model)
uploader ──files──▶ [ingestion scan] ──▶ chunks ──▶ index ──retrieved text──▶ prompt
pipeline ◀──answer── model ──▶ [output guards] ──▶ UI / API client
pipeline ──▶ query store, audit log, Langfuse   (personal data masked first)
```

Everything a user types and everything in a document is untrusted. The model's output is
untrusted until it has been checked.

## OWASP LLM Top 10 (2025) mapping

| # | Risk | How it applies to SAGE | Controls (where) | Evidence | What is left |
|---|---|---|---|---|---|
| LLM01 | Prompt injection | Direct: a question tells the model to drop its rules ("ignore previous instructions", role-play, fake authority). Indirect: a document carries such an instruction and is retrieved into the prompt. | Input, in order: regex (`core.is_injection`, 52 patterns), then a local injection classifier (`guards.check_input`), then a scope deny-list. Ingestion: every chunk is scanned; a regex hit is quarantined (kept out of the index), a classifier hit is listed for the uploader to review (`guards.scan_chunks`, `SAGE_SCAN_CLASSIFIER`). The system prompt treats user and document text as data. Answers must quote verified clauses (B4), so an injected instruction cannot add a rule that isn't in the documents. | Held-out attacks blocked at input: 86.9% (382 prompts from 5 public or generated sets), against 0.8% of 651 legitimate questions. Documents: 100% of CyberSecEval indirect attacks flagged and 61.5% of attacks inserted into clean passages. | About 1 in 8 held-out direct attacks gets through the input guards, and about half of the deepset and promptfoo sets do. Encoded attacks (base64, rot13, leetspeak) are caught only partly. A classifier hit in a document is kept by default. What still protects the answer then: the system prompt, quote verification, the leak check and the read-only tools (LLM06). |
| LLM02 | Sensitive information disclosure | Questions and answers are stored in the query log, the audit log and Langfuse traces. Uploaded documents and questions are sent to the model provider. One user's documents could reach another user. | Personal data is masked before storage and tracing: Presidio with spaCy `en_core_web_md` covers names, emails, phones, card numbers, IBANs, SSNs, IPs, passports, driver's licences and bank numbers (`guards.redact`, `store.py`, `AuditLogger`, `Langfuse(mask=…)`). Every upload gets its own collection (`sage_<uuid4>`), and sessions are bound to their caller (`api.SessionStore`). Model errors are logged on the server and never returned to the client. A Markdown image in an answer is removed, so a planted instruction cannot leak data through an image URL (`guards.strip_images`). | PII span recall 70.5% on 400 synthetic financial documents. 4 of 357 clean policy questions changed by masking. Image filter covered by unit tests. | About 30% of personal-data spans are missed (credit-card numbers 3/14, BBAN 0/10). Documents and questions go to the model provider unmasked: masking the prompt would break quoting. Use a local model through LiteLLM where that is unacceptable. |
| LLM03 | Supply chain | Python packages, three model families downloaded from the Hugging Face Hub, a spaCy model, and the container base image. | Hash-pinned lock installed with `--require-hashes`. Every downloaded model is pinned to a commit (`guards.CLASSIFIERS`, `rerank.MODELS`). The spaCy model is a pinned wheel in the lock. The Docker image fetches models at build time, then sets `HF_HUB_OFFLINE=1`. Licences are recorded: classifier Apache-2.0, benchmark data MIT, Apache or CC-BY-SA. CyberSecEval states no licence, so it is downloaded at eval time and not committed. | `make setup` and `docker build` fail on any hash mismatch. | The base image `python:3.11-slim` is pinned by tag, not digest. A pinned Hub revision is trusted as published. |
| LLM04 | Data and model poisoning | No fine-tuning: SAGE uses provider and Hub models as published. The poisonable data is the uploaded corpus. | The ingestion scan (LLM01). The policy-document check warns when a file doesn't look like a policy. Quote verification ties every claim to text the user can see. | As LLM01. | A document can be wrong without containing an instruction: false policy text is quoted faithfully. SAGE answers from what was uploaded. It cannot check that the upload is the organisation's real policy. |
| LLM05 | Improper output handling | Model text is shown in a browser and returned by the API. | Streamlit renders answers as Markdown without raw HTML. Quotes and file names are HTML-escaped (`html.escape`). Markdown images are removed. The verdict is a fixed enum. The API returns JSON fields, and no model output is executed, used as SQL or turned into a URL fetch. | Unit tests: `test_guards.py`, `test_ui.py`. | Links in answers stay clickable (policy documents cite URLs). An API client that renders `response` as HTML must escape it itself. |
| LLM06 | Excessive agency | The agent has tools. | Five tools, all read-only and local: `search_policy`, `check_cross_references`, `detect_policy_conflicts`, `assess_risk`, and `submit_answer`, which ends the run and never executes. No tool writes, sends or fetches anything outside the process. The agent is capped at 15 steps (`recursion_limit`). | Code review: `core._get_agent`. | None found at this scope. Adding a tool that acts (email, ticketing) would reopen this item. |
| LLM07 | System prompt leakage | A user asks SAGE to print its instructions, or a document tells it to. | Regex and classifier on input (LLM01). The prompt tells the model to refuse. After generation, an answer that shares 3 or more 8-word passages with any prompt is withheld (`guards.LeakDetector`). Sentences the prompts tell the model to say, and the policy text itself, are excluded. The prompts hold no credentials. | 100% of 200 planted leaks detected (40- and 80-word passages). 0 false alarms on 1,653 stored real answers. | A paraphrased or translated leak shares no 8-word passage and is not caught. Since the prompts hold no secret, this costs little: they are policy text and rules. |
| LLM08 | Vector and embedding weaknesses | Retrieval decides what the model sees. | Per-upload collections (no cross-user retrieval). Hybrid retrieval (B3): BM25 and vector rankings merged by reciprocal rank fusion, so a passage crafted for one ranking alone does not decide what is retrieved. Chunks are scanned before indexing (LLM01). | Retrieval results: docs/results.md, B3. | A passage written to rank highly for common questions, without injection wording, is not detected. |
| LLM09 | Misinformation | The model answers wrongly or cites a clause that doesn't say what it claims. | B4: every quote is checked word for word against the cited clause, failed quotes get one retry and are then removed, and an answer with no verified quote is withheld. A disclaimer and escalation contact come with every answer. Off-topic questions are refused, not answered from general knowledge. | 100% of shown quotes verified. Risk accuracy 56.1% on 57 cases (docs/results.md, B4). | Risk accuracy is about 56%: SAGE supports a decision and does not make it. A correctly quoted clause can still be misapplied. |
| LLM10 | Unbounded consumption | Every question and every upload costs money (model calls, embeddings) and CPU (classifier). | Daily and monthly spending caps on the server key (`budget.py`). Rate limits per invite code or IP (`access.py`, 10/min and 200/day by default). Invite codes. Questions capped at 1,200 characters. In-memory sessions capped at 500. Agent capped at 15 steps. Uploads capped at 25 MB per file (`.streamlit/config.toml`). The classifier runs locally, so there is no per-call fee. | API tests (`test_api.py`): 429 on the rate limit, 503 on the cap. | A 25 MB text upload is still thousands of chunks to embed and scan. Uploads are not rate-limited separately from questions. |

## Out of scope

- Network-level attacks, TLS and host hardening: these belong to the hosting platform (the
  final deployment, B9).
- Model-provider compromise.
- An operator who is hostile, or who leaks the invite codes or the key.

## Changing this model

Re-check the matching row when a change adds a tool, a new input channel (another API
route, a new file type), a new place where answers or questions are stored, or a new model
download. Update the numbers from a new `make guards` / `make redteam` run.
