# PEDAGOGY — "How Green Screens Work"

How the reel is built to teach someone who has seen a green screen but never looked inside a keyer.

## The register

*No assumed knowledge* and *the viewer has to learn something*: one made-up studio shot carried through the whole
video, where the right answer is known for every pixel; every number measured on that shot and introduced as mine;
each idea fixing the problem the last one left (alpha, then a better key, then spill, then why green, then light);
and an ending on three things to do.

## The shape

| Beat | Job | What the viewer can do after it |
|---|---|---|
| B00 ASK | how does software decide which pixels to throw away? | expect a pretend shot where the answer is known |
| B01 ALPHA | every pixel gets a number from 1 (subject) to 0 (screen); hair and a veil sit in between | explain why keying isn't on or off |
| B02 YES OR NO | a hard key, at its best threshold, loses every hair strand and the whole veil | say why a two-answer key fails at edges |
| B03 HOW MUCH GREENER | colour difference, G − max(R, B): the veil comes back at 41% against a true 40%; hair error drops by more than two thirds | explain what a real keyer measures |
| B04 SPILL | screen light tints the shirt edges 24 levels green; "green never above the brighter of red and blue" takes it to zero | recognise and name green fringing |
| B05 WHY GREEN | sensors have twice as many green filters, so green is about 30% less noisy; but a green scarf vanishes 99% on green, 0% on blue | pick the screen colour for a shot |
| B06 LIGHT | a darker corner and a fold leave 31.7% of the background behind; even light, 0.5% | see why lighting matters more than software |
| B07 WHAT TO DO | light the screen evenly, stand well back, don't wear its colour | shoot their own |
| B08 OUTRO | alpha, colour difference, and an evenly lit screen | — |

## Choices worth defending

- **A shot where the answer is known.** Real footage has no ground truth: nobody knows the right alpha of a hair
  strand. Building the shot gives every keyer a score against the truth, so "lost every strand" and "41% against a
  true 40%" are measurements, not impressions.
- **Each keyer at its best.** Both keyers were tuned on the truth by sweep (threshold 0.33; clip levels 0.16/0.78).
  That's the best case for each, so the hard key's failure is the method's, not a bad setting.
- **"Why green" says only what the test showed.** The green channel was 29% less noisy, as the sensor layout
  predicts, but the key itself was not cleaner on green in this test (FACTCHECK, honest limits). So B05 claims the
  channel noise, then moves to the scarf, which is the clear result and the practical one.
- **The metric that would have told the wrong story is named in the docs.** Averaged over the whole image, the hard
  key's composite error is lower, because sensor noise in the soft key spreads tiny errors everywhere. The film only
  speaks about hair and veil, where the soft key halves the error, and FACTCHECK says why.
- **History left out.** The colour-difference patent and its film are in SOURCES but not narrated: award years
  differ between sources, and the fellows-repo rule keeps people's names out.
- **Nobody filmed.** The figure is a drawn silhouette with a hair cap, strands and a veil; no person or footage.
