# FACTCHECK — When the Judge Hallucinated (Donor-Assistant Ep. 12)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| One JSON log line per request to CloudWatch | DECISIONS.md D43; D45 | "one JSON log line per request ... to CloudWatch Logs" |
| Langfuse Cloud trace per request, a span per stage (guard, parse, embed, search, fetch, generate) | DECISIONS.md D45 | "one trace with a span per stage (guard, parse, embed, search, fetch, generate)" |
| Live checks attached to each trace as scores (citations, number lock, leak, injection, status) | DECISIONS.md D45 | "The live checks are attached to each trace as scores at request time (citations, number lock, leak, injection, status)" |
| On-demand re-judge of recent traffic with the same Llama judge + prompt as the gate | DECISIONS.md D45 | "An on-demand job ... judges the last 15 answered traces for groundedness with the same Llama judge and prompt as the gate" |
| Same judge online and offline | DECISIONS.md D45 | "Same judge online and offline, so the numbers mean the same thing" |
| First review flagged 4 low answers; 3 of 4 were judge errors | DECISIONS.md D45 | "the 4 low scores are mostly judge errors ... In 3 of the 4" |
| Judge invented "there is a Charity Navigator alert for X"; context said "alert: none" | DECISIONS.md D45; D46 | "the Llama judge added the claim 'There is a Charity Navigator alert for X' ... the context line says 'alert: none'" |
| Fix = prompt v2 (claims only from answer) + drop "alert: none" from judge context; generator unchanged | DECISIONS.md D46 | "Prompt v2: 'Take claims ONLY from the ANSWER text ...'"; "leaves out 'Charity Navigator alert: none' ... the generator's context is unchanged" |
| Same judge model kept (fix the input, not the model) | DECISIONS.md D46 | "keep Llama 3.3 70B as the judge and fix what it is given" |
| 19 gate answers: mean groundedness 0.879 -> 0.903 | DECISIONS.md D46 | "the same 19 gate answers ... mean groundedness v1 0.879, v2 0.903" |
| Invented "alert" claims 4 -> 0 | DECISIONS.md D46 | "Invented 'alert' claims: 4 to 0" |
| Production re-judge 0.920 -> 0.959 | DECISIONS.md D46 | "Production, the same 15 live answers re-judged: mean 0.920 to 0.959" |
| Remaining low scores are real generator stretching ("can reach rural areas", "likely uses mobile distribution") | DECISIONS.md D46 | "the remaining low scores are real generator stretching ... 'can reach rural areas', 'likely uses mobile distribution'" |
| Langfuse chosen over LangSmith / MLflow tracing / DeepEval | DECISIONS.md D45 | "Rejected: LangSmith ...; MLflow 3 tracing ...; DeepEval + Confident AI ..." |

## Honesty guards applied
- No "trained model" claim (shipped path has none; this is an observability episode).
- The central finding is stated: the low scores were the JUDGE's error, not the model's (D45/D46).
- The remaining REAL generator issue is kept on screen, not hidden (D46).

## Could NOT confirm / notes
- D45 says the re-judge job defaults to "the last 15 answered traces" (`--last 15`); narration says "recent traffic," which is accurate and avoids over-specifying. No number was unconfirmed.
- "Three of the four" (D45) vs "3 of 4 low scores" (narration) match. All figures (0.879/0.903, 4->0, 0.920->0.959, 19 answers) are quoted verbatim from D46.
