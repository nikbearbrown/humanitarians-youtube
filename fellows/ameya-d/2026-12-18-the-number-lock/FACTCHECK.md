# FACTCHECK - The Number Lock (Donor-Assistant Ep. 8)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Number lock: every number in the answer must appear in a cited field or in the question, else text withheld | DECISIONS.md D37, D41 | "number lock 100% (every number in the answer appears in a cited charity's fields or the question)"; "if the number lock ... fails, the generated text is withheld" |
| Plus citation-validity and prompt-leak checks | DECISIONS.md D37, D41; ARCHITECTURE.md | "citation validity 100% ... "; "Output: if the number lock, citation check or leak check fails"; "checks (code): number lock, citations, prompt leak" |
| Both candidate models 'fixed' a source typo 'AGES OF 1218' into '12 to 18'; the number lock caught it | DECISIONS.md D39, D37 | "both models 'fixed' a source typo ('AGES OF 1218') into '12 to 18'; the number lock caught it (the source does not contain 12 or 18)" |
| Fail-closed: a failed check withholds the generated text, shows only DB facts | DECISIONS.md D41 | "if the number lock, citation check or leak check fails, the generated text is withheld and only database facts are shown" |
| Bedrock/DB errors -> 503, never an invented answer | DECISIONS.md D41 | "Bedrock or database errors return 503, never an invented answer" |
| Question capped at 300 chars | DECISIONS.md D41 | "Question length capped at 300 characters" (301-char question rejected, 422) |
| Input guard: regex + an LLM injection judge (Nova Micro), fail-closed | app/guard.py; DECISIONS.md D41; ARCHITECTURE.md | GUARD_MODEL = "us.amazon.nova-micro-v1:0"; regex_injection + judge_injection "fail closed"; ARCHITECTURE: "guard (regex + Nova Micro judge)" |

## Honesty guards applied
- No "trained model" claim (the shipped path has none).
- Served/final figures only (D32/D33/D39/D37/D41, ARCHITECTURE.md), not superseded runs.
- No em dashes in narration.
