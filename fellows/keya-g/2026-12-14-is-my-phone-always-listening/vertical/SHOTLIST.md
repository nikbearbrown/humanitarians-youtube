# SHOTLIST — Is My Phone Always Listening?

Typed work order. Twelve beats. Narration is `SCRIPT.md` verbatim. B01–B09 are script sections 1–9; BVDT, BHTF and BOUT
are sections 10–12.

**Status: beat sheet written and audio generated, waiting for your listen. No scenes, renders or review cut yet; no vertical scenes.**

## Rules for every visual

- Simple illustrative shapes only: phone, microphone, sound wave, a strip of sound passing the listener, a score meter with two lines,
  speech bubble, cloud.
- No company logos and no screenshots of real apps or ads. Company names (Siri, Alexa, Google, Amazon) are plain text.
  This follows your instruction over the toolkit's logo rule. The Humanitarians AI mark on the outro and the
  Claude-styled bookends are the same as your earlier films.
- No person icons. The owner's voice is drawn as a wave-shaped stamp.
- No figures on screen. No numbers, no dates.
- Typed on-screen text is short and has no commas. The one exception is the composer greeting "Hi, Keya", which always
  has the form "cue, name" and is kept as in your earlier films.
- Palette `humanitarians`: ink `#2F2A26`, terracotta `#E4572E` (one accent per beat), teal `#1F4E5F`, ground `#F3EBDD`.
- 9:16 gets native layouts; all text above 86% of frame height.
- The strip of sound is shown passing the listener and is not shown being erased, as SCRIPT.md says.

## Library check

`./art scenes` was searched first, with your reel folder named so a miss would be logged against it. `./art scenes --check`
confirmed the four bookend compositions as renderable. Candidates were judged from search names and descriptions; no
candidate file was opened.

| Need | Result |
|---|---|
| Cold open, Your Turn | Hit: `ClaudeComposerAsk` |
| Typed and corrected overview | Hit: `BrutalistHesitantWriter` |
| Verdict page | Hit: `ClaudeVerdictArtifact` |
| Outro | Hit: `LogoOutro` |
| Phone with a microphone, sound wave, strip of sound | No fitting candidate (only a mascot grid and a musician waveform card). Custom Manim. |
| Score meter with two threshold lines | No fitting candidate (type specimens and a contrast meter). Custom Manim. |
| Speech bubble, cloud and phone, wake-word detector | No fitting candidate. Custom Manim. |

The searches left `TEMPLATE-MISSES.md` unchanged and wrote to no other toolkit file, so there was no line to undo.

## Audio (the master clock)

Kokoro `af_bella`, pronounce `Keya` and `Insta`. Total 139.36 s.
B03 meets your 9 s minimum at normal speed (9.34 s), so no slow-down is set. Every beat is at speed 1.0.

| Beat | Seconds |
|---|---|
| B01 | 8.79 |
| B02 | 16.73 |
| B03 | 9.34 |
| B04 | 12.03 |
| B05 | 11.61 |
| B06 | 11.22 |
| B07 | 19.90 |
| B08 | 15.87 |
| B09 | 8.58 |
| BVDT | 8.09 |
| BHTF | 12.61 |
| BOUT | 4.59 |

## Beats

Event times are approximate shares of the beat; the scenes will follow measured word timings.

### B01 · INTRO · 8.79 s · Remotion `ClaudeComposerAsk`
| At | Event |
|---|---|
| 10% | the short ask types in under 'Hi, Keya' |
| 55% | three result lines land: a tiny listener waits for one phrase, a score decides, a wrong wake can still happen |
| 80% | the AI-voice disclosure is spoken while the answered composer holds |

### B02 · HOOK · 16.73 s · Manim `B02_Hook`
A plain drawn phone on the left. Two plain speech bubbles rise beside it from a drawn sound wave: 'a trip' and 'something to buy'. On the right a plain rounded panel labelled 'my feed' fills with three blank grey cards each marked 'ad'. A large question mark: 'is my phone listening?'. Then the panel dims and a plain microphone shape appears on the phone: 'what the voice assistant does'. 'my experience' stays at the bottom. Nothing says why the ads appear. 'not every ad' is the only caveat. No app logos, no screenshots, no real ads, no person icons.

*Note:* Keya's own experience (tagged in SCRIPT.md). The video does not claim why the ads appear.

| At | Event |
|---|---|
| 3% | phone and sound wave draw in |
| 14% | speech bubbles: 'a trip' and 'something to buy' |
| 32% | a plain panel 'my feed' fills with blank cards marked 'ad' |
| 50% | a question mark: 'is my phone listening?' |
| 70% | 'not every ad' stamps onto the panel and it dims |
| 84% | a plain microphone shape on the phone: 'what the voice assistant does' |

### B03 · OVERVIEW · 9.34 s · Remotion `BrutalistHesitantWriter`
*Note:* On screen only, not narrated: the typed and corrected lines of SCRIPT.md. One swap of the whole sentence. Beat must run at least 9 s.

| At | Event |
|---|---|
| 0% | the writer types 'My phone is always listening.' in ink |
| 12% | the whole sentence turns terracotta, pauses and is deleted |
| 34% | 'It only listens for its name.' types in ink and is finished before the half-way frame |
| 90% | the corrected sentence holds while the voice says 'Let's see how it works, step by step' |

### B04 · A TINY LISTENER · 12.03 s · Manim `B04_TinyListener`
A plain phone with a small box inside it labelled 'tiny listener'. A short strip of sound slides past the box, ordinary sound that does nothing. A speech bubble 'Hey Siri' arrives and the tiny listener lights once: 'just those two words'. Then a larger box on the phone labelled 'rest of Siri' wakes and a second bubble 'your request' is heard by it. A small 'Hey Siri setting: on' switch sits above the phone. Siri is plain text only. No logos. The strip does not fade or erase: nothing in the sources says what happens to the sound after it passes.

*Note:* See FACTCHECK.md: the strip of sound is shown passing the listener and is not shown being erased, as the visuals note in SCRIPT.md says.

| At | Event |
|---|---|
| 3% | phone with the tiny listener box; setting switch 'on' |
| 20% | a short strip of sound slides past the listener |
| 42% | a bubble 'Hey Siri' arrives; the tiny listener lights: 'just those two words' |
| 66% | 'rest of Siri' wakes |
| 84% | a second bubble 'your request' reaches it |

### B05 · A CONFIDENCE SCORE · 11.61 s · Manim `B05_ConfidenceScore`
The sound of 'Hey Siri' becomes a row of small plain bars: guesses about speech sounds. The bars pour into a vertical score meter that rises. A single line across the meter is labelled 'high enough'. The level reaches the line and the phone lights: 'wakes up'. Simplified: the bars are shapes, not real probabilities, and no number is shown.

*Note:* SIMPLIFIED, see FACTCHECK.md: bars and meter are shapes, not real values.

| At | Event |
|---|---|
| 3% | a wave shape and the phrase 'Hey Siri' |
| 22% | it turns into a row of small bars: 'guesses about speech sounds' |
| 45% | the bars add up into a rising meter: 'confidence score' |
| 70% | a line across the meter: 'high enough' |
| 86% | the level reaches the line and the phone lights: 'wakes up' |

### B06 · A SECOND CHANCE · 11.22 s · Manim `B06_SecondChance`
The same score meter now has two lines: a higher 'wakes up' line and a lower 'close' line. The first try lands between them and the phone does not wake. A small ring appears on the phone: 'a little more sensitive' for 'a few seconds'. The second 'Hey Siri' lands and crosses the line: 'wakes up'. The ring is a plain circle with no number.

*Note:* SIMPLIFIED, see FACTCHECK.md: no numbers on screen.

| At | Event |
|---|---|
| 3% | the meter with two lines |
| 22% | the first try rises between the lines; the phone stays asleep |
| 42% | a ring on the phone: 'a little more sensitive'; 'a few seconds' |
| 66% | the second 'Hey Siri' |
| 86% | it crosses the line: 'wakes up' |

### B07 · WHAT ISN'T SENT · 19.90 s · Manim `B07_WhatIsntSent`
A plain phone on the left and a plain cloud on the right with a closed gate between them. Sound slides toward the phone and stops at the gate: 'standby'. Two plain-text cards under it: 'Google says' and 'Amazon says'. A wake word arrives and the gate opens: only then does a small speech bubble travel to the cloud. Names are plain text; no logos. The gate is a drawn bar, not a padlock brand.

*Note:* See FACTCHECK.md: Amazon's help page blocks fetching; Keya read it in her browser and quoted it in her notes. aboutamazon.com was also checked.

| At | Event |
|---|---|
| 3% | phone, gate and cloud; 'something similar' |
| 20% | sound reaches the gate and stops: 'standby' |
| 40% | card: 'Google says' nothing is sent in standby |
| 62% | card: 'Amazon says' nothing is stored or sent without the wake word or a button |
| 84% | a wake word arrives and the gate opens |

### B08 · WHEN IT GETS IT WRONG · 15.87 s · Manim `B08_WhenItGetsItWrong`
A jagged noise shape that looks a little like the phrase 'Hey Google' arrives at the phone and the gate opens by mistake: a bubble goes to the cloud. A plain card shows the phrase 'are you serious' with a small 'wakes Siri' tag. Then a wave-shaped stamp, the owner's voice pattern, sits on the phone and a second voice pattern is turned away with 'mostly for you'. No person icons. No logos.

*Note:* See FACTCHECK.md: 'are you serious' is Apple's example of a false accept.

| At | Event |
|---|---|
| 3% | phone, gate and cloud as before |
| 15% | a noise shape that sounds like 'Hey Google' arrives |
| 30% | the gate opens by mistake; a bubble goes to the cloud |
| 50% | a card: 'are you serious' and a tag 'wakes Siri' |
| 72% | a voice-pattern stamp on the phone: 'learns its owner's voice' |
| 88% | 'mostly for you' |

### B09 · NOT ALWAYS THE WAKE WORD · 8.58 s · Manim `B09_FollowUp`
Two plain speech bubbles in a row. The first reads 'Alexa' plus a question mark shape and the device answers. The second bubble has no name in it, only another question mark shape, and the device answers anyway: 'Follow Up Mode'. A small tag: 'on purpose'. Names are plain text. No logos.

*Note:* See FACTCHECK.md: Amazon's help page blocks fetching; confirmed by Keya in her browser. The aboutamazon.com page does not mention Follow Up Mode.

| At | Event |
|---|---|
| 3% | a bubble starts with 'Alexa' |
| 30% | the device answers |
| 50% | a second bubble with no name in it |
| 70% | the device answers anyway: 'Follow Up Mode' |
| 88% | 'on purpose' |

### BVDT · VERDICT · 8.09 s · Remotion `ClaudeVerdictArtifact`
| At | Event |
|---|---|
| 10% | the artifact page opens on the title |
| 40% | the heading lands: Only for its name |
| 80% | the closing line lands: It doesn't send what I say until I call it |

### BHTF · YOUR TURN · 12.61 s · Remotion `ClaudeComposerAsk`
*Note:* On-screen prompt is the SCRIPT.md prompt with its one comma removed; the words are unchanged. Narration keeps the script text.

| At | Event |
|---|---|
| 15% | the suggested prompt types into the composer |
| 75% | the prompt holds while the voice says to check your settings |

### BOUT · OUTRO · 4.59 s · Remotion `LogoOutro`
| At | Event |
|---|---|
| 15% | the Humanitarians AI mark springs in |
| 60% | the @HumanitariansAI handle settles beneath it |

## Review cut checks

Not run yet. Scenes and renders come after you have listened to the audio.

## Vertical layout

Planned: same words and narration as landscape, with native 9:16 layouts, not a crop. Diagrams stack top to bottom; the
typed overview breaks into more lines; the verdict heading and lines break differently.

## Not yet done

- Listen to the audio and approve or ask for fixes (see PROMPTS.md for the words to check).
- Scenes, renders and checks.
- Drive upload and links in README.md.
