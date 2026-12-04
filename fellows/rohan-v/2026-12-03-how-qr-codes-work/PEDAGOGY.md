# PEDAGOGY — "How QR Codes Work"

How the reel is built to teach someone who scans QR codes all the time but has never been told what the squares do.

## The register

*No assumed knowledge* and *the viewer has to learn something*: one code, for one real link (the channel's URL),
built by my own encoder and carried through the middle of the video; every number measured on that code and
introduced as mine; damage shown as it happened in the run, not as a promise; Denso Wave credited only with what it
has published; and an ending on three things to do and one thing to check.

## The shape

| Beat | Job | What the viewer can do after it |
|---|---|---|
| B00 ASK | the question: how a square of dots holds a link, and why a scratched one still scans | expect a small encoder, built and tested |
| B01 PARTS | modules; mine is 29 × 29; three corner squares find the code and its way up; their 1 : 1 : 3 : 1 : 1 stripes are rare in print | point at the corner squares and say what they are for |
| B02 DATA | almost everything else is data; the link's bytes snake through the grid two columns at a time from the bottom right; 28 bytes plus a short header | say where the link actually lives in the code |
| B03 MASK | data can look like a fake corner; eight masks are tried and scored; mine 509, no mask 867 | explain why two codes for the same link can look different |
| B04 REPAIR | spare bytes, Reed-Solomon; at the highest level about two thirds are spares and repair up to about 30% if the damage is spread out; the decoder matched the maths in over 99% of trials | explain why a scratched code still scans, and why too much damage still breaks it |
| B05 LOGO | a logo is damage the code repairs; 13 modules wide at the highest level, 4 at the lowest | choose a higher level before putting a logo on a code |
| B06 ORIGIN | Denso Wave, 1994, car parts; patented but not enforced; a link in disguise, so check before you tap | place the QR code in time, and know to check its link |
| B07 WHAT TO DO | a blank border, a higher level for logos or dirt, a short link | make a code that scans reliably |
| B08 OUTRO | sign-off | — |

## Choices worth defending

- **One code for the middle of the video.** B01, B02, B03 and B06 draw the same level-M grid, and the colours never
  change (corner squares amber, timing cyan, alignment violet, format pink, data white), so each new idea lands on a
  picture the viewer already knows. B04 and B05 switch to the level-H code because that is the code the narration
  is talking about ("the highest of four levels", "my highest-level code"); the HUD says "LEVEL H" so the switch is
  named, not hidden.
- **The real code, not a drawing of one.** Every grid on screen is `qr.py`'s output, and OpenCV decoded all four
  chosen codes; OpenCV's own encoder built the identical grid. A viewer who freezes B01 is looking at a working code
  for the channel's URL.
- **Damage shown honestly.** B04 says "up to about thirty percent of the bytes, if the damage is spread out", not
  "a third of the code": the run shows the limit is in codewords, not area, and that unlucky random damage fails far
  sooner (level H always decoded up to 13 destroyed codewords of 100, and half the time up to 26). The 13 codewords
  that lift away in B04 are a damage pattern the run actually destroyed, and the code still decoded.
- **The maths is tested, not just stated.** "The decoder failed exactly where the maths said it would, in over
  ninety-nine percent of trials" compares an independent decoder with the per-block Reed-Solomon limit over 4,980
  trials; the 8 disagreements were all the decoder failing where the maths said it could repair, never the reverse
  (FACTCHECK row 20).
- **A logo explained as damage.** B05 reuses B04's idea instead of adding a new one, and gives the size gap that
  makes the advice in B07 ("higher level for logos") concrete: 13 × 13 against 4 × 4 (by area, 15.5% against 2.6%;
  the L code is also smaller).
- **Mine and theirs are kept apart.** "Mine", "my link", "my highest-level code" and "when I destroyed" introduce
  every measured number; the film never says the run's percentages hold for printed, photographed codes.
- **A safety line, not a scare.** The only claim about scams is the FTC's advice in plain words, at the end of B06.
- **No names beyond the company.** The designer is not named; B06 says who made the code and what for, which is the
  part that teaches.
