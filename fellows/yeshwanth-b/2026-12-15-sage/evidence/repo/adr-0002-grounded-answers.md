# ADR 0002: Structured, quote-verified answers (B4)

Status: accepted, 2026-12-15. Numbers: [docs/results.md, B4](../results.md#b4-grounded-answers-featuregrounding).

## Context

v1 asked the model for six labelled text fields and read them back with regular expressions.
Its citation check (`CitationVerifier`) only confirmed that a cited section number exists, so
an answer could cite a real section for a rule that section does not contain, and the user
could not tell. Some answers carried no risk level at all (3 per 57-question run). A user
deciding whether to act on an answer needs to see the policy's own words, and needs to know
they are really there.

## Decisions

1. **One answer schema for both paths.** `grounding.ComplianceAnswer`: answer, verdict
   (`complies`, `violates`, `requires_action`, `not_covered`), risk level, a one-line risk
   justification, reasoning, a 0–100 confidence, and citations of `{policy_id, section, quote}`.
   The verdict is what a user acts on; the risk level follows it (complies → Low,
   requires_action → Medium, violates → High, not_covered → N/A), with High allowed for
   requires_action only when data is already exposed.

2. **Agent path: a `submit_answer` tool whose arguments are the schema.** Calling it ends the
   LangGraph run; the tool never executes. If the agent replies in plain text instead, one
   extra call forces the tool with `tool_choice`. Considered: asking the agent for JSON in
   its last message (no schema enforcement, and the agent loop has no structured-output
   mode); a second "formatter" call after the agent (one more model call on every question).

3. **Direct path: the provider's structured output** (`response_format=ComplianceAnswer`
   through LiteLLM), with the schema's field descriptions as the instructions.

4. **Quotes are checked word for word, against the clause cited.** Case, whitespace, curly
   quotes and dashes are normalised; `...` may join fragments that must appear in order; a
   quote must have at least 4 words. A citation of §4.2 must quote clause 4.2, not any line of
   the §4 chunk. Exact matching was chosen over fuzzy or embedding similarity because the
   claim shown to the user is "these are the policy's words": a near match is a paraphrase,
   and paraphrase is what the check exists to catch. The check runs over the whole corpus,
   not only what was retrieved, and records whether the cited chunk was retrieved for this
   question.

5. **One retry, then remove.** Failed quotes go back to the model once with the reason
   (not found, wrong section, no such section, too short). What still fails is removed from
   the answer and listed in the UI and API as removed. One retry bounds cost and latency; in
   the eval it was needed for 1 answer in 54.

6. **Abstain when nothing is proven.** If the verdict claims the documents cover the
   question but no citation verified, SAGE withholds the verdict: "not enough evidence",
   REQUIRES ACTION, risk N/A, and the escalation contact. A `not_covered` answer needs no
   citation.

7. **Model confidence is recorded, not used.** The plan was to abstain below a confidence
   threshold chosen from a risk-coverage table. The table showed the model rates almost every
   answer 80 or more, right or wrong, so no threshold helps. Abstention rests on evidence
   (decision 6) instead.

8. **The structured answer is rendered back into the v1 labelled text** (plus a `Verdict:`
   line), so the audit log, query log, eval parsers and any client reading `response` keep
   working. The API adds `verdict`, `abstained`, `checked_citations` and `removed_citations`.

9. **`SAGE_ANSWER_FORMAT=text` keeps v1's free-text path**, for the A/B and as a fallback for
   a model without tool calling or structured output.

## Consequences

- Accuracy is unchanged within noise (56.1% vs 57.3% for text, same session); section
  recall rises from 0.685 to 0.732; every shown quote is in the cited clause.
- Each question costs about 35% more ($0.0163 vs $0.0121), because the schema is sent with
  every agent call and quotes are longer than section labels.
- Risk now follows the verdict on the user's situation. Some eval labels rate the subject
  matter instead (a question about breach-reporting deadlines is labelled High); those cases
  moved from right to wrong, and others moved the other way.
- Prompt versions: `system@v2`, `agent@v2`. The schema's field descriptions and the retry
  message count as prompt text in the fingerprints.
