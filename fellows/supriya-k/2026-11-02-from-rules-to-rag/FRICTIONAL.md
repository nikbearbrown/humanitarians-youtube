# FRICTIONAL.md -- Week 14: From Rules to RAG: A Short History

**Date:** 2026-11-02
*(Written retrospectively on 2026-12-05.)*

**What I worked on:** A short history of how AI language systems choose
the next word, across six eras from hand-written rules to RAG. Earlier
reels had felt shallow, so the brief for this one was no unexplained
jargon but no dumbed-down ideas either: each era had to state how it
actually worked and exactly why it broke.

**What I tried, and what I expected:** Expected that giving each era its
real mechanism, rather than just a name and a date, would make the video
harder to fit under the time limit.

**Where it resisted:** It did run long: the first audio came in at 178
seconds, over the limit, so the wording was tightened in six places while
keeping all six eras. The attention demo resisted more. In a real
Transformer (BERT), "it" did draw most on "animal" when averaged over all
layers, but the famous textbook contrast ("too wide", where "it" should
switch to "street") didn't reproduce. So the video shows what attention
computes, and says on screen that it's not proof the model understands. A
single layer looked better, but the all-layer average was used instead so
the number wasn't picked for looking good. The word-vector analogy (king -
man + woman = queen) wasn't clean in the vectors available, so only
similarity is shown, and the vectors are labelled as GloVe, not word2vec.
Two smaller accuracy catches: the "94,000 words" count included
punctuation, and a year in the data label couldn't be verified, so both
were removed. The 1990 IBM paper only exists as a scanned image, so it had
to be read page by page.

**What Claude contributed:** Tested which demos could actually run on my
machine before proposing them, and found the attention counter-example
before it went into the script rather than after. Read every paper at its
source, including rendering the scanned IBM pages to read them, and
quoted them word for word. Caught the punctuation count and the
unverified year. Tightened the wording when the audio ran long. I made the
calls: the four demos, keeping all six eras at full depth, adding two
on-screen lines (attention predates 2017; the attention demo is not proof
of understanding), and keeping the Treebank sample, since this is a
non-monetized educational reel.

**What I understand now, and what I still don't:** I understand now that
a demo can show a mechanism honestly without proving the claim people
usually attach to it -- attention weights show what a model mixes
together, not that it understood the sentence. I still don't understand
why BERT puts so much of its attention on its own start and end markers
rather than on the words.
