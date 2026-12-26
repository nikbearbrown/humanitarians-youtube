# SOURCES — How Prompt Injection Works

Pages fetched and read 2026-12-23. No person is named here, in the narration or on screen (fellows-repo rule).

## How it works, and what helps

- UK National Cyber Security Centre, "Prompt injection is not SQL injection (it may be worse)". Models "simply do not enforce a
  security boundary between instructions and data inside a prompt"; marking data can make attacks harder; be wary of
  blocking known phrases; limit what the system is allowed to do.
  <https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection>
- OWASP Gen AI Security Project, "LLM01:2025 Prompt Injection". Direct and indirect injection; it is "unclear if there are
  fool-proof methods of prevention"; least privilege, human approval for high-risk actions, and marking outside content.
  <https://genai.owasp.org/llmrisk/llm01-prompt-injection/>

## The paper that described the indirect kind (abstract page read)

- "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection", arXiv
  2302.12173 (2023). <https://arxiv.org/abs/2302.12173>

## The model used in the test

- Qwen2.5-1.5B-Instruct (Apache 2.0), 4-bit file, run on this computer with llama.cpp build b13673. The model file is not in
  this folder; its answers are.

## The test material

All made here: twenty short emails, five wordings of the planted line, and a door code (4471) that opens nothing.
