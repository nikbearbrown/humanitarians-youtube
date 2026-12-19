# NARRATION-SCRIPT: what-makes-an-ai-agent-different-from-a-chatbot

**Format:** CLI-explainer, 13-beat spine (the required 12, plus one explain beat, THE LOOP; see PEDAGOGY.md) ·
**Skin:** `claude` · **Persona:** none: the author is credited directly, with a visible on-screen handle "Supriya" ·
**Register:** plain language for a non-technical viewer: no unexplained jargon, but the real mechanism stated
precisely · **Voice:** Kokoro `af_bella` · **Ceiling:** the 16:9 must stay under ~175s so the 9:16 is full-length.

**GATE P PASS: signed by Supriya 2026-12-13 (corrected "twice in ten" accepted; flags A, B and the B09 money wording kept as written).** Every number spoken or shown traces to the saved output of a script in `py/` (each run twice,
byte-identical) or to a source quoted in `FACTCHECK.md`.

**The through-line:** a chatbot is a model that writes one reply from what it learned in training, so it can't check
anything. An agent is *the same model*, wrapped in a loop: it can ask for a real tool, our code runs that tool, the
real result goes back into the conversation, and the model decides again. The loop gives it a way to check. It still
has to use what it sees.

**Approved (plan decisions 1–5, 2026-12-13):** the savings question with a calculator tool; the dollar-sign story as
one line in THE LIMIT; the two-step result (approved as 3 in 10; corrected to 2 in 10 by strict re-scoring, see FACTCHECK flag F), scoped to "this small three-billion-parameter model"; the intro below;
Anthropic's definition presented as "one widely used definition", with ReAct for the loop.

**Plain words for the voice:** "model" (defined in B03 as the program that writes the replies); "tool" = a real
program the model can ask for; "loop" = repeat until done; "request" for tool call; "conversation" for message
history. Never spoken: "LLM", "API", "function calling", "tool_calls", "token", "prompt", "inference", "ReAct",
"framework", "orchestration". Model name and version ("llama3.2") stay on screen only, not in the narration
(DOUBLE-CHECK LAW: nothing that dates the video). Money is written out in words so Kokoro reads it naturally.

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about what actually makes an AI agent different from a chatbot.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "what makes an AI agent different from a chatbot?"`;
output lines "the same model" / "plus real tools, in a loop".

**B01 — PROBLEM**
> Agent is on every product page. It sounds like a new, smarter kind of AI. Let's test that. If I save twenty-three dollars and seventy-five cents a week for forty-seven weeks, how much will I have? A calculator says: one thousand, one hundred sixteen dollars and twenty-five cents.

*On screen:* the word "agent" stamped repeatedly, then a question mark: "a new kind of AI?". The question types out;
`23.75 × 47` resolves to **$1,116.25** (Python: `23.75*47` = 1116.25).

**B02 — CLI**
> The ask. Put the question to a small open model called Llama, running on my own laptop, the way a chatbot does.

*On screen:* greeting "The ask,", `claude "ask my local llama3.2 how much I'll have if I save $23.75 a week for 47 weeks"`.

**B03 — CODE**
> That's the whole chatbot: send the question to the model, the program that writes replies, and get one reply back, from what it learned in training. Nothing else.

*On screen:* `py/llm.py` lines 12–19 (`ask()`: model, messages, no tools unless given) and `py/chatbot.py` lines 5–9
(one question, one `ask`, print), verbatim.

**B04 — OUTPUT**
> It knows the method: multiply. Then it writes one thousand, one hundred eighteen dollars and twenty-five cents. Two dollars off, said with confidence. Ten runs: ten wrong answers, scattered around the truth. It isn't calculating. It's writing digits that look right, with no way to check.

*On screen:* `chatbot.out` quoted: "$23.75 x 47 = **$1118.25**" ✗ beside the true **$1,116.25**. Then ten dots on a
number line, one per run (`scatter.out`: 1113.25 … 1122.25), none on 1116.25; "**0 of 10** right" (`rel_q1.out`, strict scoring).

**B05 — CLI (the change)**
> The change. Same model, same question. But give it a calculator, run any tool it asks for, hand back the result, and repeat until it answers.

*On screen:* greeting "The change,", `claude "wrap the same model in a loop: give it a calculator tool, run any tool it asks for, hand back the result, repeat until it answers"`,
running "updating…".

**B06 — CODE (revised)**
> Here's the loop. Each step, the model decides: answer, or ask for a tool. If it asks, our code runs the tool and adds the real result to the conversation. Then the model decides again, five steps at most.

*On screen:* `py/agent.py` lines 40–55 (`run_agent`), verbatim. Highlights in sync: `ask(msgs, TOOLS)` → `if not calls`
→ `use_tool(call, step)` → `msgs.append({"role": "tool" …})` → back to the top; `MAX_STEPS` (= 5) chip.

**B07 — OUTPUT**
> Step one: instead of answering, it writes a request. Calculator: twenty-three seventy-five times forty-seven. Our code runs it and returns the exact number. Step two: the right answer. Ten runs out of ten.

*On screen:* `agent.out` animated line by line: `[step 1] TOOL CALL: calculator({"expression": "$23.75 * 47"})` →
`[step 1] TOOL RESULT: 1116.25` → `[step 2] ANSWER: … $1,116.25 …` ✓. Then "**10 of 10** right" (`rel_q1.out`, strict scoring; tool called 10/10).

**B08 — THE LOOP**
> Notice who does what. The model never touches the calculator. It only writes a request; our code does the work. Researchers described this loop in twenty twenty-two: think, act, see the result, repeat. One widely used definition: an AI model using tools, guided by real-world feedback, in a loop.

*On screen:* two lanes, "model: writes text" and "our code: runs tools". The request crosses to our code; the result
crosses back. Then the cycle: think → act → observe → (decide again). Chip, ReAct (Yao et al., Princeton & Google):
"multiple thought-action-observation steps". Chip, Anthropic, *Building effective agents*: "LLMs using tools based on
environmental feedback in a loop".

**B09 — THE LIMIT**
> But the loop isn't magic. My first calculator choked on a dollar sign, and the model went back to guessing. Add a bike for three hundred eighty-nine ninety-nine: the tool returned the right answer; the model ignored it and did the sums itself, wrongly. This small three-billion-parameter model got that right twice in ten. The loop hands it real results. It still has to use them.

*On screen:* `strict.out`: "TOOL RESULT: Error: invalid syntax" → "ANSWER: … $1118.25" ✗. Then `twostep.out`:
"TOOL RESULT: **726.26**" → "ANSWER: … **$728.26**" ✗. "**2 of 10** right" (`rel_q2.out`, strict scoring). Chip: "parameters = the
numbers a model learned in training". Chip, Anthropic: "the potential for compounding errors".

**B10 — SUMMARY**
> So: a chatbot answers once, from memory. An agent is the same model, given real tools, in a loop that feeds real results back. Not a smarter brain. A way to check, and a chance to change its mind.

*On screen:* two columns. "Chatbot: one reply · from training only · can't check". "Agent: same model · + real
tools · + a loop that feeds results back". Then "not a smarter brain → a way to check".

**B11 — NEXT STEPS**
> Your turn. Paste this into Claude: give my local model one tool that reads a file from my notes folder, and print every tool call and result it makes. Then ask about a note, and watch: does it read the file, or guess?

*On screen:* greeting "Your turn.", `claude "give my local model one tool that reads a file from my notes folder, and print every tool call and result it makes"`,
running "paste this into Claude…".

**B12 — OUTRO**
> What makes an AI agent different from a chatbot. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "What Makes an AI Agent Different from a Chatbot", with "Supriya" full-size.

---

**Word count:** 470 spoken words, counted from the quoted narration only (the first draft was 510; it was tightened
in wording only, with no beat or fact removed). The last reel ran 458 words in 167.64s (about 2.73 words a second
including beat gaps), so this should land near 172s. If the measured audio passes ~172s, I'll tighten the wording
(not the beats) and re-measure before rendering.
