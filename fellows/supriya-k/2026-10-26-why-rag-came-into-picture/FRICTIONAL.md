# FRICTIONAL.md -- Week 13: Why RAG? (Why It Came Into the Picture)

**Date:** 2026-10-26
*(Written retrospectively on 2026-12-05.)*

**What I worked on:** A companion to week 12's "What Is RAG?": why
retrieval-augmented generation was needed at all. The motivation comes
from the original RAG paper (Lewis et al. 2020), and the demo uses a real
local model (llama3.2, training data ending December 2023) asked a real
question whose answer changed after that date: who is the President of
Mexico.

**What I tried, and what I expected:** Expected the demo would show a
plain model making something up, and that handing it the right page would
fix the answer cleanly.

**Where it resisted:** The model didn't make anything up. Asked about
events after its cutoff, it said it didn't know. What it did show was
stale confidence: it named López Obrador as president, with no caveat,
though Claudia Sheinbaum took office just six days after the model was
released. So the video cites "making things up" from the
paper only and doesn't claim the demo shows it. Handing it the right page
was not clean either: of five wordings of the same news, only two got the
right answer even with a "use only these notes" rule, and none did
without the rule -- the small model sided with its memory. All the
wordings were run and saved, and that sensitivity is disclosed in
FACTCHECK.md rather than in the narration. The Mexican Congress record of
the inauguration couldn't be fetched automatically, so the date rests on
the government's own site plus consistent news coverage. In the build, a
code card was clipped (25 lines where the card fits about 17), small
captions lost their letter spacing at 4K, and the portrait outro
underfilled because "Why RAG?" is a shorter title than last week's.

**What Claude contributed:** Found that the paper itself had run this
test at scale (swapping a 2016 Wikipedia for a 2018 one across 82 world
leaders) and used it as the template for the demo. Probed the model
before planning anything and found the Mexico case. Ran every page
wording as a saved script, and recorded the order they were tried in,
including that the first wording failed. Caught the clipped code card and
the letter spacing by looking at full-resolution frames, and fixed the
card by reordering the code's constants, then re-ran the demo to confirm
the outputs didn't change. I made the calls: keep the wording
sensitivity out of the narration and in FACTCHECK.md, cite hallucination
from the paper only, the title, and accepting the bitrates.

**What I understand now, and what I still don't:** I understand now that
giving a model the right information isn't the same as the model using
it -- a small model can trust its memory over the page in front of it,
and the instruction to use only the notes does real work. I still don't
know whether a larger model would follow the page regardless of wording;
that wasn't tested here.
