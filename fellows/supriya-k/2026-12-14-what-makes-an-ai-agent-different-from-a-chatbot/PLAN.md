# PLAN: what-makes-an-ai-agent-different-from-a-chatbot (cli-explainer)

**Status: APPROVED 2026-12-13** (decisions 1–5 as suggested). GATE P PASS 2026-12-13.
Voice `af_bella` (Bella), persona none, narrator identity "Supriya", same as the last reels. Title "What Makes an AI Agent
Different from a Chatbot". Same depth standard: no unexplained jargon, no dumbed-down ideas.
Finals: `2026-12-14-what-makes-an-ai-agent-different-from-a-chatbot.mp4` (16:9) and
`2026-12-14-what-makes-an-ai-agent-different-from-a-chatbot-vertical.mp4` (9:16). Both genuine 4K; the 9:16 is full-length.

## What's feasible locally (investigated 2026-12-13)

| Item | Status |
|---|---|
| Ollama 0.6.4, `llama3.2:latest` (3.2B, Q4_K_M) | local. `ollama show llama3.2` lists the capabilities **completion, tools** |
| Tool calling | Ollama's own `/api/chat` `tools` parameter. The model returns `tool_calls`; our code runs the function; the result goes back as a `role: "tool"` message |
| Python | stdlib only (`json`, `urllib`, `ast`). No venv, no packages, no keys |

## The real demo (`py/`; every `.out` file was run twice and came out byte-identical)

**The question:** "If I save $23.75 every week for 47 weeks, how much will I have saved?" True answer: **$1,116.25**.
It's natural phrasing, not "just the number", so the model is free to show its work.

1. **Chatbot** (`chatbot.py`: one call, no tools, temperature 0, seed 42) → `chatbot.out`:
   *"multiply the weekly savings by the number of weeks: $23.75 x 47 = **$1118.25**"*. The method is right; the
   arithmetic is wrong by $2. It sounds completely sure of itself.
2. **Is that a fluke?** (`reliability.py`, Ollama's default sampling, seeds 0–9) → `rel_q1.out`: chatbot **0/10 right**.
   `scatter.out`: ten wrong answers (seven distinct values), from **$1,113.25 to $1,122.25**. Every one ends in .25, which is
   plausible-looking but wrong.
3. **The agent: the same model in a loop** (`agent.py`: `run_agent` with one `calculator` tool, at most 5 steps) → `agent.out`:
   ```
   [step 1] TOOL CALL: calculator({"expression": "$23.75 * 47"})
   [step 1] TOOL RESULT: 1116.25
   [step 2] ANSWER: You will have saved a total of $1,116.25 ...
   ```
   Same model, same question, same settings. `rel_q1.out`: agent **10/10 right**, and it called the tool on every run.
4. **What the first version taught me** (`agent_strict.py` → `strict.out`): my first calculator rejected the `$` sign
   the model put in. The error went back to the model, which **quietly fell back to guessing: $1118.25 again**. Telling
   it "no $ signs, try again" didn't help (scratch test): this 3B model didn't retry. The fix was in the tool, which now
   accepts `$` and commas. That one-line change is the only difference between `agent_strict.py` and `agent.py`.
5. **It decides, and sometimes decides badly** (`france.out`): asked "What is the capital of France?", it called
   `calculator("France")`, got an error back, and then answered Paris on its own. The small model over-uses its one tool.
6. **The honest limit** (`twostep.out`, `rel_q2.out`): "...then spend $389.99 on a bike. How much is left?" The tool
   returned the correct **726.26**, and the model ignored it, did the sums itself and wrote **$728.26**. Across 10 runs
   the agent was right only **2/10** (corrected from 3/10 on 2026-12-13 by strict re-scoring: one "right" run contained 726.26 but answered $336.27); the chatbot was right 0/10. Having the true number in front of it doesn't
   guarantee the model uses it.

The calculator is safe arithmetic (`ast`, only + − × ÷ and brackets), **not** raw Python `eval`. Narration says
"a calculator function".

## Sources (read at source, 2026-12-13)

| | Source | Verified wording (short quotes) | Used for |
|---|---|---|---|
| S1 | Yao et al., *ReAct: Synergizing Reasoning and Acting in Language Models*, arXiv 2210.03629 (v3 = "ICLR camera ready version") | LLMs "generate both reasoning traces and task-specific actions in an interleaved manner"; actions "interface with and gather additional information from external sources"; trajectories of "multiple thought-action-observation steps"; observations come from "the environment (Obs)"; chain-of-thought alone is "not grounded in the external world"; ReAct "overcomes prevalent issues of hallucination and error propagation" | the plan → act → observe → decide loop; why a closed model can't check itself |
| S2 | Anthropic, *Building effective agents* (Erik S. & Barry Zhang, 19 Dec 2024) | agents "are typically just LLMs using tools based on environmental feedback in a loop"; "systems where LLMs dynamically direct their own processes and tool usage"; vs workflows "orchestrated through predefined code paths"; gain "ground truth" from the environment "at each step (such as tool call results or code execution)"; "stopping conditions (such as a maximum number of iterations)"; "higher costs, and the potential for compounding errors" | the definition; same model + tools + loop; `max_steps`; the limit beat |
| S3 | Ollama: tool-support blog, `docs/api.md`, docs.ollama.com tool-calling page | tool calling "allows a model to invoke tools and incorporate their results into its replies"; models "answer with a `tool_calls` response"; "Tool responses can be provided via messages with the `tool` role" | who does what: the model only *asks*; our code runs the tool |
| S4 | `ollama show llama3.2` (local) | Capabilities: `completion`, `tools` | that llama3.2 supports tools (Ollama's prose docs don't list it by name) |

There's no single official definition of "agent". S2 is one well-known framework's definition, and narration will
present it that way ("one widely used definition"), not as law.

## Beat outline (target ≈450–470 words → 16:9 ≈165–172s, so the 9:16 is full-length)

| Beat | Type | Content |
|---|---|---|
| B00 INTRO | composer | "Hi, I am Supriya and this video is about what actually makes an AI agent different from a chatbot." |
| B01 PROBLEM | Manim | "Agent" is on every product page. Is it a new, smarter kind of AI? The claim to test: it's the **same model**, wrapped in a loop. Set up the savings question. |
| B02 CLI | composer | `claude "ask my local llama3.2 how much I'll have if I save $23.75 a week for 47 weeks"` |
| B03 CODE | code | `chatbot.py`: one request, one reply |
| B04 OUTPUT | Manim | $1,118.25 vs the true $1,116.25. It knew the method; the digits are predicted text, not computed. 0/10 runs right. Nothing in this setup can check its answer against the real world (S1). |
| B05 CLI (change) | composer | `claude "wrap the same model in a loop: give it a calculator tool, run any tool it asks for, hand back the result, repeat until it answers"` |
| B06 CODE | code | `agent.py` `run_agent`: ask → if `tool_calls`, run the tool → append the `tool` message → loop; `max_steps=5` |
| B07 OUTPUT | Manim | The real trace animated: decide → `calculator("$23.75 * 47")` → **1116.25** → answer **$1,116.25**. 10/10 runs. |
| B08 THE LOOP | Manim | Who does what: the model only writes a *request*; our code runs the tool and hands back the real result (S3). Plan → act → observe → decide again (S1). One widely used definition: "LLMs using tools based on environmental feedback in a loop" (S2). With a stopping rule (S2). |
| B09 THE LIMIT | Manim | Real failures: the `$` error → it went back to guessing; `calculator("France")`; two-step: tool says 726.26, model writes $728.26, 2/10 (corrected from 3/10). The loop gives it ground truth; it still has to *use* it. |
| B10 SUMMARY | Manim | Chatbot: one shot, from memory. Agent: the same model, plus real tools, plus a loop that feeds real results back. Not a smarter brain: a way to check, and a chance to change its mind. |
| B11 NEXT STEPS | composer | `claude "give my local model one tool that reads a file from my notes folder, and print every tool call and result it makes"`: read aloud and discussed (HANDOFF LAW) |
| B12 OUTRO | outro | "What makes an AI agent different from a chatbot. I am Supriya." |

Revision law: cycle 1 = the chatbot, cycle 2 = the same model in the loop. The 9:16 is full-length, as in every prior reel.
Handle "Supriya" on every beat (composer folderLabel, code-beat chip, Manim corner, outro, endcard).

## Decisions for you

1. **Question + tool.** The savings question with a calculator: relatable, wrong 0/10 without the tool, right 10/10
   with it. (A file-reading tool would also work, but without the file a chatbot just says "I can't see it", which is
   a weaker contrast.) **Approve?**
2. **Show the `$`-sign story?** I'd fold it into B09 as one line ("my first tool choked on a dollar sign, and the model
   went straight back to guessing"). It's real and it teaches, and it costs ~20 words. A full third cycle would push
   the 16:9 past 175s. **One line in B09 OK?**
3. **The limit beat (B09) with the 3/10 two-step result.** It's honest and sourced (S2's "compounding errors"). I'll
   scope it to "this small 3-billion-parameter model", not all agents. **Keep?**
4. **Intro wording.** "Hi, I am Supriya and this video is about what actually makes an AI agent different from a
   chatbot." **OK?**
5. **"Agent" definition framing.** Present S2 as "one widely used definition", and use ReAct (S1) for the loop's
   structure. **Agree?**

## Flags for FACTCHECK (to resolve at GATE P)

- A. All agent results are temperature 0 / seed 42 except `rel_*.out` and `scatter.out` (default sampling, seeds 0–9).
- B. "Predicts digits rather than computing them": I'll phrase this as the model *generating text*, not claim a
  specific internal mechanism (it can be linked back to the tokenization reel).
- C. Ollama's docs show the app running the tool only in code (`# execute the appropriate tool`), not in prose.
  The claim rests on that code plus our own `agent.py`.
- D. S2 carries an editor's note that its tooling landscape "has changed since December 2024". The definitions
  quoted are conceptual, so I'll avoid dating language.
- E. Bitrate: flat frames have given ~1.2–1.9 Mbps in prior reels. If it comes out low, I'll flag it for your
  decision, not pad.

## Gates

1. PLAN approval ✓ 2026-12-13
2. NARRATION-SCRIPT + FACTCHECK + PEDAGOGY → GATE P ✓ 2026-12-13
3. Audio (Kokoro, af_bella) → beat_sheet → scenes → test renders checked by frame ✓ 2026-12-13
4. 16:9 + 9:16 masters → ffprobe bitrate + frame QC ✓ 2026-12-13 (16:9 3840×2160 170.58s 1.41 Mbps; 9:16 2160×3840 175.08s 1.52 Mbps; Gate V 0/0 both) → bitrate accepted as-is 2026-12-13 ✓; listen OK 2026-12-13 ✓ (pronunciations correct); pushed on what-makes-an-ai-agent-different-from-a-chatbot (2f770f7d) ✓
