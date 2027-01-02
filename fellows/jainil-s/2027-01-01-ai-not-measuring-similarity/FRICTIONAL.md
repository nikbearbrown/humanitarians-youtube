# FRICTIONAL — Not Measuring Similarity

A dated record of the process behind this piece of work. Append; never
rewrite an earlier entry.

---

## 2027-01-01 — the first run made the reel look better than it was

**What I built.** A corpus where document *direction* carries the topic and
document *length* is an artifact, then scored it two ways.

**What came back.** Cosine precision@10 of **7.17%** against a random
baseline of 2.5%. The dot product got 4.52%.

The gap was there, and I could have shipped it. But a retrieval system at
7.17% precision is not a retrieval system — with 40 topics in 256 dimensions
my noise level was so high that the topics were barely separated, and
"cosine is better than dot" measured on a corpus nobody could search is not
an argument about anything.

**What I changed.** Reduced the document and query noise so cosine reaches
**92.88%**, which is what a working system looks like. The dot product then
sits at 35.50%.

**Why this needed writing down.** I tuned a parameter and my headline gap got
wider — 57 points instead of 2.65. That is exactly the shape of a result that
should not be trusted on the author's word. The justification is that the
tuning fixed the *baseline*, not the *contrast*: an unusable cosine baseline
made the whole comparison meaningless. But the reader should get to judge
that, so it is in `FACTCHECK.md`, in `README.md`, and in the registry row.

---

## 2027-01-01 — the strongest-case construction, and saying so

Length is given **zero** relevance value in this corpus. That is the most
favourable possible setup for the argument: every document the dot product
promotes for being long is promoted for nothing.

Real corpora are not like that. A longer document may genuinely be more
likely to contain an answer, in which case some of what the bug promotes is
legitimately promoted, and the measured 57-point drop is an upper bound.

The arithmetic is unaffected — an unnormalised score *is* direction times
length — but the magnitude is mine. Stated in `FACTCHECK.md` rather than left
for someone to notice.

---

## 2027-01-01 — the same layout failure, predicted wrongly a second time

B04 was `PairedBars` at two rows. The second reel of this week had already
been refused at that count, and I had written in this reel's `PROMPTS.md`
that longer labels and wider-ranging values would carry enough ink to clear
the floor.

**Identical result: 42%.** The geometry is fixed and content does not enter
into it. Logged as X20 and rebuilt as a four-bar `ClaudeBarChart`.

Two wrong layout predictions in one week, from the same root cause: reasoning
about a component from its props instead of rendering it.

---

## 2027-01-01 — a portrait failure that improved the reel

The Short's B02 underfilled at 48% — two bars in a tall frame leave too much
empty space, even though the same two bars pass in landscape.

The fix was to add a third bar: **"picking at random", 2.50%**, which is
1 topic in 40. It fills the frame, and it is a genuinely useful number — it
puts the dot product's 35.50% in context as "well above chance, and nowhere
near a working system". The narration gained one sentence.

**Worth noting because it cuts against the pattern in this file.** Three
times this week a gate forced a rebuild and the rebuild was merely
equivalent. This time the constraint produced a better reel than the one I
had authored. That is not an argument for working to constraints blindly, but
it is a reason not to treat every refusal as an obstacle.
