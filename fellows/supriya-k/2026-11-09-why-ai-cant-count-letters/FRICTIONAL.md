# FRICTIONAL.md -- Week 15: Why AI Can't Count Letters

**Date:** 2026-11-09
*(Written retrospectively on 2026-12-05.)*

**What I worked on:** Why AI models miscount the letters in a word -- the
famous "how many r's in strawberry" failure -- and what the model actually
sees instead. Same brief as last week: no unexplained jargon, no
dumbed-down ideas. The demos had to be real: a real local model failing,
its real tokenizer, and a test of whether changing how the word is cut up
changes the answer.

**What I tried, and what I expected:** Expected that once the model was
handed the letters directly -- the word spelled out with spaces, so every
letter becomes its own token -- it would count them correctly. That was
the obvious fix and the story I expected the video to tell.

**Where it resisted:** The failure was real and stubborn: llama3.2 (run
locally, temperature 0) said strawberry has two r's on every phrasing
tried, while spelling the word perfectly. Dropping the quote marks
changed the tokens (three chunks became one) but not the answer. The big
surprise came from a 38-word test asked three ways: the plain question got
14 right, but spacing the letters out made it worse, not better -- only
5 right. It over-counted; spaced-out strawberry became four. Only making
it write each letter on its own line with a running count helped (31 of
38), and even then 7 were still wrong. So the video was rebuilt around
that twist instead of the "spell it out" fix I expected, and the
narration says "often miscounts" rather than "can't". Getting the real
tokenizer was harder than expected too: it had to be read out of the
model's own file, and its token counts were checked against the model
runner's own count (19 = 19) to prove it was the same one. In the build,
a few on-screen things failed the automated checks -- the end title ran
off the top of the frame, pale token boxes failed the contrast check, and
the prompt showed stray backslashes -- and each was fixed.

**What Claude contributed:** Ran the demos before proposing anything and
reported the spaced-letters result straight away, rather than smoothing it
into the expected story. Loaded the tokenizer from the model file and
cross-checked it. Read the papers at their source and quoted them word for
word. Changed one line of its own draft that interpreted the results ("most
hits were a guess landing") to the plain measured count (13 of its 14
correct answers were a "2"). Pointed out that the token-merging animation
shows the method, not this model's actual merge order. I made the calls:
keep all three methods including the twist, keep the title but make the
narration precise, add two on-screen lines (the 38 words are the hard case,
with repeated letters; the merge animation is an illustration), and accept
the other flags with no change.

**What I understand now, and what I still don't:** I understand now that
the model never sees letters at all -- only numbers standing for chunks --
so it can recall how a word is spelled without ever looking at it, and that
the most obvious fix can make things worse. Writing each letter out helps
because the model reads back everything it has written, so each letter
becomes something it can see. I still don't understand why spacing the
letters out made it over-count instead of just staying as wrong as before.
