# SHOTLIST — Can a Tool Really Tell If AI Wrote Something?

Typed work order. Twelve beats. Narration is `SCRIPT.md` verbatim.

**Status: audio approved. `scenes.py` written and landscape review cut built; waiting for Keya to watch it. No final, no vertical.**

## Rules for every visual

- Simple illustrative shapes only: text box, gauge with a percentage, next-word guessing, two essay cards, a "no longer available" note.
- No company logos (your instruction overrides the toolkit's logo rule). Company and product names are plain text.
- No screenshots of real detector websites. The website you used is not named and its accuracy claims are not used.
- No real student essays: essay cards hold grey bars only. No person icons. No dates.
- Palette `humanitarians`: ink `#2F2A26`, terracotta `#E4572E` (one accent per beat), teal `#1F4E5F`, ground `#F3EBDD`.
- 9:16 gets native layouts; all text above 86% of frame height.

## Library check

`./art scenes` was searched first; hits were judged from names and descriptions, no candidate file was opened.

| Need | Result |
|---|---|
| Cold open, Your Turn | Hit: `ClaudeComposerAsk` (renderable) |
| Typed and corrected overview | Hit: `BrutalistHesitantWriter` (renderable) |
| Verdict page | Hit: `ClaudeVerdictArtifact` (renderable) |
| Outro | Hit: `LogoOutro` (renderable) |
| Text box into a detector gauge; gauge with a percentage | No fitting candidate (a branding score gauge, unrelated figures). Custom Manim. |
| Next word being guessed | No fitting candidate (terms rows, predict cards, timelines). Custom Manim. |
| Two essay cards | No fitting candidate (film-specific figures). Custom Manim. |
| "No longer available" note | No match. Logged to `TEMPLATE-MISSES.md`. Custom Manim. |

## Audio (the master clock)

Kokoro `af_bella`, speed 1.0, pronounce `Keya`. Total 169.75 s.

B03 is 9.83 s, above the 9 s the hesitant-writer beat needs. No added silence.

| Beat | Script section | Seconds |
|---|---|---|
| B01 | 1 | 9.73 |
| B02 | 2 | 22.02 |
| B03 | 3 | 9.83 |
| B04 | 4 | 16.45 |
| B05 | 5 | 18.39 |
| B06 | 6 | 7.27 |
| B07 | 7 | 9.94 |
| B08 | 8 | 16.96 |
| B09 | 9 | 16.79 |
| BVDT | 10 | 14.72 |
| BHTF | 11 | 21.95 |
| BOUT | 12 | 5.70 |

## Beats

Event times are approximate shares of the beat; scenes will follow measured word timings.

### B01 · INTRO · 9.73 s · Remotion `ClaudeComposerAsk`
| At | Event |
|---|---|
| 10% | the short ask types in under 'Hi, Keya' |
| 55% | three result lines land |
| 80% | the answered composer holds while the AI voice is disclosed |

### B02 · HOOK · 22.02 s · Manim `B02_Hook`
A plain text box holds Keya's own spring sentence. It drops into a plain 'AI detector' gauge that reads '85% AI'. A second plain card 'a paragraph written by AI' (grey bars, no real text) drops in and the gauge reads '85.6% AI'. The two readings sit side by side: 'almost the same'. Ends on 'can a tool really tell?'. A small tag 'my test'. No website name, no screenshot, no logo.

*Note:* Keya's own test on one free online detector. The website is not named and its claims are not used.

| At | Event |
|---|---|
| 5% | the spring sentence appears in a text box |
| 40% | gauge needle to 85% |
| 65% | AI paragraph card: needle to 85.6% |
| 85% | 'can a tool really tell?' |

### B03 · OVERVIEW · 9.83 s · Remotion `BrutalistHesitantWriter`
*Note:* The typed and corrected lines are on screen only. Must run at least 9 s; correction must finish before the half-way frame (to be checked on rendered frames).

| At | Event |
|---|---|
| 0% | the writer types 'A detector can tell who wrote it.' |
| 15% | the sentence turns terracotta and is deleted |
| 25% | 'A detector guesses from the words.' types in ink |
| 85% | the corrected sentence holds |

### B04 · HOW DETECTORS GUESS · 16.45 s · Manim `B04_NextWord`
A sentence on a card is guessed one word at a time: each next slot shows a likely word, then the real word lands. A small meter runs from 'surprising' to 'easy to predict'; as the guesses match, it moves toward 'easy to predict' and a tag reads 'looks more like AI'. The word 'perplexity' is defined as 'how surprising the word choices are'. A tag 'many detectors'. Small source tag 'Stanford study'. The worked example is Keya's own sentence: 'Spring is a beautiful' with the next slot empty, then 'season' lands as the easy guess. No probability figures.

*Note:* SIMPLIFIED, see FACTCHECK.md.

| At | Event |
|---|---|
| 5% | 'many detectors' and 'perplexity' |
| 35% | 'how surprising the word choices are' |
| 55% | 'Spring is a beautiful', then 'season' lands as the easy guess |
| 85% | meter at 'easy to predict': 'looks more like AI' |

### B05 · OPENAI'S OWN DETECTOR · 18.39 s · Manim `B05_OpenAI`
Plain-text title 'OpenAI's own detector', tag 'its own tests: a challenge set of English texts'. Two rows of ten plain boxes. Row one 'AI-written text': the bar fills to 26% labelled 'flagged as likely AI'. Row two 'human writing': the bar fills to 9% labelled 'wrongly labelled AI'. No logos.

| At | Event |
|---|---|
| 5% | 'OpenAI' in plain text |
| 45% | '26%' correctly flagged |
| 75% | '9%' human writing labelled AI |

### B06 · THEN IT WAS GONE · 7.27 s · Manim `B06_Gone`
A plain detector box greys out. A plain note card lands on it: 'no longer available' and under it 'due to its low rate of accuracy', with 'OpenAI's note says'. A drawn card, not a screenshot of the page.

| At | Event |
|---|---|
| 5% | the detector box |
| 30% | it greys out |
| 55% | note: 'no longer available' |
| 80% | 'due to its low rate of accuracy' |

### B07 · SHORT TEXT IS HARDER · 9.94 s · Manim `B07_Short`
A long plain bar marked '1,000 characters'. Below it a very short bar holding the spring sentence: 'my sentence: 11 words'. The zone under the mark reads 'very unreliable (OpenAI's detector)'. No claim about the website Keya used.

*Note:* The limit is about OpenAI's detector only. The link to Keya's sentence is her own observation.

| At | Event |
|---|---|
| 5% | 'OpenAI also said' |
| 45% | mark at '1,000 characters' |
| 75% | the spring sentence: '11 words' |

### B08 · THE STANFORD STUDY · 16.96 s · Manim `B08_Study`
Seven small plain detector boxes: 'seven detectors'. Two essay cards made of grey bars (no real essay text): '91 TOEFL essays by non-native English writers' and 'essays by US 8th graders'. On the first, 'more than half flagged as AI'. On the second, 'almost all classified correctly'. A small source tag 'Stanford study'.

*Note:* No real student essays: cards hold grey bars only.

| At | Event |
|---|---|
| 5% | seven detector boxes |
| 40% | TOEFL essay card: 'more than half flagged' |
| 80% | 8th grade card: 'almost perfect' |

### B09 · CHANGE THE WORDS · 16.79 s · Manim `B09_WordSwap`
The same two essay cards. A plain 'ChatGPT' tag changes the coloured word blocks. TOEFL card: 'richer words', its flag stack shrinks: 'far fewer flagged'. 8th grade card: 'simpler words', its flag stack grows: 'far more flagged'. Ends on 'only the words changed'. No numbers, no real essay text, no logos.

*Note:* SIMPLIFIED, see FACTCHECK.md.

| At | Event |
|---|---|
| 5% | 'only the words changed' setup |
| 30% | richer words: fewer flags |
| 60% | simpler words: more flags |
| 85% | 'only the words changed' |

### BVDT · VERDICT · 14.72 s · Remotion `ClaudeVerdictArtifact`
| At | Event |
|---|---|
| 10% | the artifact page opens on the title |
| 30% | the heading lands: Not reliably |
| 60% | 'A detector can't see who wrote the words.' |
| 85% | the last two lines land |

### BHTF · YOUR TURN · 21.95 s · Remotion `ClaudeComposerAsk`
*Note:* On-screen prompt is SCRIPT.md's 'Prompt shown on screen' line, unchanged.

| At | Event |
|---|---|
| 15% | the suggested prompt types into the composer |
| 70% | it holds while the voice says what to check and to keep drafts |

### BOUT · OUTRO · 5.70 s · Remotion `LogoOutro`
*Note:* The Humanitarians AI mark is the channel bookend, as in earlier films. durationS is set from the measured audio.

| At | Event |
|---|---|
| 15% | the Humanitarians AI mark springs in |
| 60% | the @HumanitariansAI handle settles beneath it |


## Vertical (9:16)
Native stacked layouts in `scenes.py`, same words and cue times. Approved shorter heading on B01, BVDT and BHTF: "Can a Tool Tell If AI Wrote It?" (narration unchanged). B03 uses more line breaks. In B05 and B08 the earlier setup lines fade out to make room for the result cards.
The large first-beat handle is off in vertical (the composer already shows it). The outro handle stays at about 93% of the height, as Keya chose.

Spacing pass: earlier items fade or fold to make room (B02 sentence text folds to "my sentence" at 13.0 s; B04 explanation fades at 8.4 s; B08 seven detectors and their caption fade at 4.35 s). B09 keeps the heading "only the words changed" throughout.
