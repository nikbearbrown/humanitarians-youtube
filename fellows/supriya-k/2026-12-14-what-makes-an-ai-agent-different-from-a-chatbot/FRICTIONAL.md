# FRICTIONAL.md -- Week 20: What Makes an AI Agent Different from a Chatbot

**Date:** 2026-12-14
*(Written retrospectively on 2026-12-13.)*

**What I worked on:** What actually makes an AI agent different from a
chatbot, for a non-technical audience. Same brief as the last six weeks:
no unexplained jargon, no dumbed-down ideas. The claim to test was that
an agent isn't a new, smarter kind of AI -- it's the same model wrapped
in a loop: it plans, asks for a real tool, gets the real result back,
and decides again. The demo had to be real: the same local llama3.2
model run both ways on the same question, with the real tool call and
the real tool output on screen.

**What I tried, and what I expected:** Expected the contrast to need
coaxing -- that a small 3-billion-parameter model might get simple
arithmetic right often enough to blur the point, or that the agent
would only do slightly better. I also expected the loop itself, once
working, to just work.

**Where it resisted:** The contrast itself didn't resist; it was
starker than expected. Asked "If I save $23.75 every week for 47 weeks,
how much will I have saved?", the model chose the right method and
wrote $1,118.25 instead of $1,116.25 -- and across ten runs it was right
0 times, with ten wrong answers (seven different values) scattered
between $1,113.25 and $1,122.25. The same model with a calculator tool
and a loop called the calculator every time and was right 10 times out
of 10. The loop is what resisted. My first calculator rejected the "$"
the model put in its expression; the error went back to the model, and
instead of retrying it quietly fell back to guessing $1,118.25 again. A
clearer error message didn't make it retry, so the fix went into the
tool (accept "$" and commas), and the failure became one line of the
video. Asked "What is the capital of France?", it called
calculator("France") before answering Paris -- a small model over-uses
its one tool. On a two-step question (add a $389.99 bike), the tool
returned the right 726.26 and the model ignored it and did the sums
itself. Then the measurement resisted: the plan said the agent got that
question right 3 times in 10, but re-checking every run while writing
the fact-check showed one of the three "right" runs contained 726.26
and still answered $336.27. The scorer had only checked that the right
number appeared somewhere. Scored strictly by the final answer, it was
2 in 10, and an earlier "ten different wrong answers" was really seven
different values. Both were caught and corrected before any audio was
recorded. In the build, the automated checks caught layout problems
(labels on lines, elements past the safe area), and looking at the
vertical frames caught a stamp overlapping the answer line that the
checks had passed; each was fixed and re-checked.

**What Claude contributed:** Checked what could run locally and free,
confirmed from `ollama show` that llama3.2 supports tools (Ollama's
prose docs don't list it), and wrote the chatbot and agent scripts on
Ollama's own tool-calling API with a safe arithmetic calculator rather
than raw Python eval. Ran the direct answer first, before planning
anything, then the agent, then ten-run tallies of both. Found the
dollar-sign fallback, the France over-call and the two-step failure in
the real outputs, re-scored the two-step runs strictly and flagged the
3/10 to 2/10 correction itself. Read the ReAct paper, Anthropic's
"Building effective agents" and Ollama's docs at the source, and
flagged that there is no single official definition of "agent". I made
the calls: approve the savings question and the calculator tool, fold
the dollar-sign story into the limit scene as one line, scope the
two-step result to "this small 3-billion-parameter model", accept the
corrected "twice in ten", present Anthropic's definition as "one widely
used definition" with ReAct for the loop mechanism, keep "it isn't
calculating, it's writing digits that look right" as a description of
behaviour rather than a claim about the mechanism, keep "on every
product page" as deliberate exaggeration, accept the bitrates, and sign
off the pronunciation after listening.

**What I understand now, and what I still don't:** I understand now
that an agent and a chatbot can be literally the same model: the
difference is the code around it. The model can only ever write text --
including text that asks for a tool -- and the loop is what runs the
tool and hands the real result back, which is the only way a model gets
something to check itself against. I also understand that the loop
hands it real results but doesn't make it use them. I still don't
understand how larger models are made reliable at using a result they
were handed instead of redoing the work themselves, or how anyone
measures that beyond counting runs the way I did.
