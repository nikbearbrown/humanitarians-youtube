# FRICTIONAL.md -- Week 16: Why AI Confidently Lies

**Date:** 2026-11-16
*(Written retrospectively on 2026-12-05.)*

**What I worked on:** Why AI models state false things with total
confidence -- "hallucination" -- explained by the actual mechanism, not
just named. Same brief as the last two weeks: no unexplained jargon, no
dumbed-down ideas. The demo had to be a real hallucination from a real
local model, found by testing rather than assumed, and if possible a way
to show why it happens rather than just asserting it.

**What I tried, and what I expected:** Expected that a true answer and an
invented one would be indistinguishable all the way down -- that nothing
in the way the model produces text would tell them apart. That was how I
framed the brief. I also expected a genuine hallucination might take a
lot of searching to find.

**Where it resisted:** The hallucination came quickly: asked for the arXiv
ID of "Attention Is All You Need", llama3.2 got it right; asked for the
same paper's DOI, it gave one confidently, and the DOI registry says that
DOI does not exist. The surprise was what happened when we measured the
model's own odds for each chunk of both answers. The wording was nearly
certain in both, but the real ID was about 91% likely and the invented DOI
about 4.4%. So my brief was wrong in an important way: inside, the model's
confidence genuinely did differ -- it just never showed up in the words.
The narration was changed to say exactly that: nothing checks the facts,
nothing in the words shows the difference, and the only trace is in odds
the model never shows you. Other things resisted too. Asking ten times
with randomness on, even the "known" arXiv ID was right only 6 times out
of 10 (the wrong ones were real IDs of unrelated papers), while the DOI
came back as 9 different made-up DOIs. The model sometimes refused to
answer things it might well know, yet invented the DOI without hesitation,
so hedging didn't track truth either. Right before the DOI, saying "not"
was 30% likely -- but "not" doesn't guarantee honesty: in one draw the
model said the DOI was "not publicly available" and then invented one
anyway, so the video claims only that doubt was nearly as likely as going
ahead. The odds came from a second program running the same model file,
and it disagreed with the first on one word, so we scored the first
program's exact answer and said so on screen. We also couldn't say what
"the" correct DOI is, because other copies of the paper were registered in
2025, so the video only claims the model's DOIs don't exist. In the build,
the first audio ran slightly long and was trimmed, and the three-line end
title had to be resized several times to fit the frame.

**What Claude contributed:** Tested the model before planning and found the
DOI case on the first pass; looked up every ID the model produced in the
registry that issues it. Found a way to measure the model's odds when the
usual tool couldn't show them, and checked that the numbers referred to the
exact answer on screen. Pointed out that the measurement contradicted the
wording of my brief and proposed the more precise line. Caught two of its
own overstatements before I saw the script: "the DOI's chunks were 44 to
78%" (only six of them were) and a line implying "not" would have meant an
honest answer. Read the papers at their source and quoted them word for
word. I made the calls: use the more precise line instead of my original
framing, keep the title but add "it isn't lying on purpose; it has no step
that checks", keep the one DOI-versus-arXiv example without adding a
second, and accept all the flags with the suggested handling.

**What I understand now, and what I still don't:** I understand now that
the model's internal confidence and its tone are two different things: the
odds inside can be low while the sentence sounds exactly as sure, because
the sure-sounding wording is itself the most likely text. Asking the same
question again exposes guessing, because guesses scatter. I still don't
understand why tuning a model to be a helpful assistant makes its
confidence a worse match for its accuracy, as OpenAI reported for GPT-4,
or whether a model could be made to show its odds in a way people would
actually use.
