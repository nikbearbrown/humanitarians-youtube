# FRICTIONAL.md -- Week 21: Why Two AI Chats Never Give the Same Answer Twice

**Date:** 2026-12-28
*(Written retrospectively on 2027-01-02.)*

**What I worked on:** Why asking an AI the same question twice gets you
two different answers, for a non-technical audience. Same brief as the
last seven weeks: no unexplained jargon, no dumbed-down ideas. The
claim to test was that the model scores every possible next word and
then samples from those odds, and that "temperature" reshapes the odds
before the roll. The demo had to be real: a local llama3.2 run showing
variation at the default setting, determinism at temperature 0, and the
model's own next-word probabilities, with a factual question compared
against an open-ended one.

**What I tried, and what I expected:** Expected temperature 0 to give
identical answers and the default to vary. Claude's working assumption,
which it set out to test rather than something I told it to expect, was
that Ollama's reported odds would change with the temperature setting,
so the reshaping could be shown directly from the model.

**Where it resisted:** Determinism and variation both held: the ocean
question gave ten different sentences at the default and one sentence
ten times at temperature 0, and the temperature-0 outputs were
byte-identical when rerun. The odds did not behave as expected. Ollama
reports the same probabilities at temperatures 0, 0.5, 0.8, 1.0 and
1.5 -- they are the raw odds before temperature is applied, which its
docs don't say. So the reshaped bars in the video are computed from the
raw odds with the textbook formula and labelled as computed, and a
300-run tally checks them against reality: the hot dog question
answered Yes 35 times in 300 (11.7%) against a computed 12.5%. The
tally itself resisted at first: batches of 100 gave 7, 12 and 20 Yes
answers, so a single batch couldn't be trusted and the count went to
300. Numbers from the planning runs were superseded by the final saved
outputs, and the script uses only those. In the build, the automated
checks caught a question card wider than its window, labels past the
safe area and a pointer crossing a label; a die that fades and spins
in the same step never appeared on screen; and looking at the vertical
frames caught a 100% label touching the question and the end card
bleeding off the edge. Each was fixed and re-checked.

**What Claude contributed:** Checked Ollama's defaults (temperature
0.8, top_k 40, top_p 0.9, a random seed per request) in its docs and in
`ollama show`, wrote the run, peek, tally and reshape scripts on
Ollama's own API, and ran every demo before planning. Found by testing
that the reported odds are pre-temperature, proposed computing the
reshaped bars and labelling them, and raised the tally to 300 runs
after the batches disagreed. Read Jurafsky & Martin, Holtzman et al.
and Thinking Machines' write-up on nondeterminism at the source. I made
the calls: approve the ocean / Canberra / hot dog question set, keep
three cycles, show computed bars labelled as computed, keep the
hosted-chatbot-drift caveat, accept the final numbers over the
plan-stage ones, put "the dice only matter where the model is unsure"
before the summary, describe temperature as "a mathematical shorthand"
with an on-screen chip, phrase the drift cause as "because of how their
servers juggle many requests", accept the bitrates, and sign off the
pronunciation after listening.

**What I understand now, and what I still don't:** I understand now
that the variation isn't the model changing its mind: its odds are
essentially the same every time, and the randomness is a deliberate
dice roll on top of them, which temperature sharpens or flattens. Where
the model is sure, as with Canberra, the dice barely matter; where it's
torn, as with the word after "The ocean", they decide everything that
follows. I still don't fully understand the hosted case -- why batching
many users' requests together can change a temperature-0 answer --
beyond the fact that it does, or how providers choose default settings
for a chatbot.