# PROMPTS — Your Turn (B14)

The prompt typed into the composer, read aloud and discussed in the narration:

```text
Here is a short policy and a question about it. Answer with a verdict: complies, violates or needs review. Quote the exact sentence behind each claim. Then list any claim you could not quote. Policy: [paste policy] Question: [your question]
```

What to look for in the answer:

- Look for: quotes you can find, word for word, in the policy.
- Look for: the claims it admits it could not quote.

The viewer then checks each quote against the policy by hand, which is what SAGE's `verify()` does in code. No generation prompts were used for visuals; every visual is drawn in code (SageEngine.tsx) or is a toolkit icon or logo.
