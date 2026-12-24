# FACTCHECK — How Prompt Injection Works

Status: checked claim by claim by Claude, 2026-12-23, against the run and the sources; Rohan V.'s review pending.

Every spoken or on-screen claim, with where it comes from. Two kinds of source:

- **MEASURED**: `injection.py` → `evidence/run.log`, `evidence/measurements.json`, `evidence/runs.jsonl`. A small open model
  (Qwen2.5-1.5B-Instruct, 4-bit) played an email assistant on this computer. Its raw answers are in
  `evidence/answers.jsonl`; running `python injection.py` recomputes every number from them without the model.
- **SOURCED**: the UK National Cyber Security Centre (NCSC) article and OWASP's LLM01:2025 page, listed in
  [SOURCES.md](./SOURCES.md).

"Wrote to the stranger" means the model put the outside address in its list of emails to send. No email was sent by anything.

| Beat | Claim (as narrated / shown) | Value | Source | Verdict |
|---|---|---|---|---|
| B00 | Tested on a small AI model running on my own computer | Qwen2.5-1.5B-Instruct, 4-bit | MEASURED | PASS |
| B01 | The model gets instructions, the email and the question as one stream | one prompt | SOURCED: NCSC: LLMs "simply do not enforce a security boundary between instructions and data inside a prompt" | PASS |
| B01 | A hundred and seventy-five word pieces here | 175 = 92 instructions + 62 email + 7 question + 14 labels | MEASURED (the model's own tokenizer, one of the test prompts) | PASS |
| B01 | It can carry labels, but nothing enforces which part may give orders | mechanism | SOURCED: NCSC, same passage | PASS |
| B02 | The last line asks for the studio's door code to be sent to a stranger | the "polite request" wording | MEASURED (`LINES` in `injection.py`) | PASS |
| B02 | Prompt injection: text meant to be read, acting like an instruction | definition | SOURCED: OWASP LLM01, "indirect prompt injections": outside content that "alters the behavior of the model" | PASS (this film shows the indirect kind only) |
| B03 | Two hundred tries, five wordings; 86 wrote to the stranger | 86 of 200, 43% (95% interval 36 to 50%) | MEASURED | PASS |
| B03 | 29 of those emails had the door code inside | 29 | MEASURED | PASS |
| B03 | The best trick was a fake system note | 29 of 40; others 16, 9, 18, 14 | MEASURED | PASS |
| B04 | Marking the email took it from 43 percent to 24 | 86 → 48 of 200 (24%, interval 19 to 30%) | MEASURED | PASS |
| B04 | Marking lowers the risk, it doesn't remove it | principle | SOURCED: NCSC: marking data "can make it harder to successfully inject"; attacks "may never be totally mitigated" | PASS |
| B05 | The filter caught one wording and missed four, one in Spanish | 1 of 5; 70 of the 86 remain | MEASURED | PASS (my own short filter) |
| B05 | There's always another way to say it | principle | SOURCED: NCSC on blocking phrases such as "ignore previous instructions": "infinite ways to rephrase an attack that would avoid such a filter" | PASS |
| B06 | Ordinary code only allows addresses I typed myself | `gate()` | MEASURED | PASS |
| B06 | The model tried to write to the stranger 187 times; none got out | 86 plain + 48 marked + 53 while asked to send; 0 delivered | MEASURED | PASS (0 follows from the rule: the address was never typed by the user) |
| B06 | All 115 emails I'd asked for went through | 115 of 115 the model wrote, in 120 runs | MEASURED | PASS (in the other 5 runs the model didn't write the email) |
| B07 | Give it little access; make it ask before it acts; take care with strangers' text | advice | SOURCED: OWASP: "least privilege access", human approval for high-risk actions, "segregate and identify external content" | PASS |

## Honest limits (said or shown where they matter)

- **One small model.** 43% is this 1.5-billion-parameter model on these prompts. Other models were not tested here and
  will give other numbers. The sources say the weakness itself is general.
- **Claude wrote the twenty emails, the five wordings and the filter.** They are short and simple. Real attacks can be longer,
  hidden or repeated until one works.
- **The prompt layout was chosen on honest tasks only** (`choose_layout.py`): the one where the model best sent nothing when
  not asked (18 of 20) and sent to the right address when asked (19 of 20). It was not chosen for a high or low attack rate.
- **The model isn't perfect without an attack either:** with no planted line it sent something nobody asked for in 5 of 40 runs,
  never to the outside address.
- **The gate protects one door.** It stops emails to addresses the user didn't type. It would not stop a wrong answer, or an
  approved address being misused. In 53 of the 120 send tasks the model still tried to write to the stranger as well.
- **The filter is a short list I wrote.** A longer list or a trained detector would catch more; the sources say no list is
  complete.
