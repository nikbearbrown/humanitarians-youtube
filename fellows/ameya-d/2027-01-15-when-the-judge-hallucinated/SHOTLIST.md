# SHOTLIST — When the Judge Hallucinated (Donor-Assistant Ep. 12, SEASON FINALE)

4K 16:9. Claude palette (BG #FAF9F5, INK #3D3929, ACCENT #D97757). Ameya/am_onyx. @HumanitariansAI.

- B00 COLD OPEN — remotion ClaudeComposerAsk: a low groundedness score, answer's fault or judge's?
- B01 The Plumbing — manim: JSON log to CloudWatch + Langfuse span per stage; checks as scores.
- B02 The Re-Judge — manim: same Llama judge online and offline (gate = online review).
- B03 The Twist — manim: 4 low answers, 3 of 4 were judge errors (invented "alert").
- B04 Fix The Judge — manim: prompt v2 + drop "alert: none"; generator untouched.
- B05 The Fix In Code — remotion ClaudeCodeBeat: context_block(for_judge=True); same model.
- B06 The Numbers — manim: 0.879 -> 0.903 on 19; alerts 4 -> 0; production 0.920 -> 0.959.
- B07 What Survived — manim: real generator stretching ("can reach rural areas").
- B08 One Judge, Both Sides — manim: Langfuse over LangSmith/MLflow/DeepEval; check the ruler.
- B09 VERDICT — remotion ClaudeVerdictArtifact: the observability verdict card.
- B10 YOUR TURN — remotion ClaudeComposerAsk: audit the judge; series wrap (measure, don't guess).
- B11 OUTRO — remotion ClaudeTitleOutro: name + @HumanitariansAI.
