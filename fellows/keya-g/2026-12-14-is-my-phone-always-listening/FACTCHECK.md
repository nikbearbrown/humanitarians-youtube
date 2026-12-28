# FACTCHECK — Is My Phone Always Listening?

Narration is `SCRIPT.md` verbatim. This check changed nothing in the script and added no claim or source. Suggested
wordings below are for you to decide on.

## Sources, and what was read

Only the five sources listed in `SCRIPT.md` count as evidence.

| Source | Status | Used for |
|---|---|---|
| Apple, "Hey Siri: An On-device DNN-powered Voice Trigger" | Loaded and read at the relevant passages | Beats 3 to 6 |
| Apple, "Personalized Hey Siri" | Loaded and read at the relevant passages | Beat 8 |
| Google Assistant Help, "How Google Assistant is designed for your privacy" | Loaded and read in full | Beats 3, 7, 8, 11 |
| Amazon Help, "Alexa, Echo Devices, and Your Privacy" | **Blocks automated fetching** (errors and a "Page Not Found" body). You read it in your browser and quoted it in your notes. I did not read it myself. | Beats 3, 7, 9 |
| About Amazon, "Busting the 5 biggest myths about Amazon's Alexa" | Loaded and read in full | Beats 3, 7 (Follow Up Mode is not on it) |

**CONFIRMED BY KEYA** below means: the claim rests on Amazon's help page, which you confirmed in your browser and quoted
in `SCRIPT.md`'s notes. It is your confirmation, not mine. Where the aboutamazon.com page also bears on the claim, the
row says so. Pages can change, and text that loads only in a live browser would be missed.

**Verdicts:** SUPPORTED · SIMPLIFIED (true in outline, detail dropped) · PARTLY (source is weaker than or differs from the
sentence) · CONFIRMED BY KEYA (see above) · NOT STATED (no listed source says it) · EXEMPT (your experience, advice or the
assumption being corrected) · PROCESS (about this video).

**Tally (34 rows):** 9 SUPPORTED · 13 SIMPLIFIED · 0 PARTLY · 3 CONFIRMED BY KEYA · 0 NOT STATED · 5 EXEMPT · 4 PROCESS

## Claims by beat

| # | Beat | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | 1 | "The voice you're hearing is an AI voice reading my script." | PROCESS | True: Kokoro `af_bella`. |
| 2 | 1 | "…this video is about whether my phone is always listening." | EXEMPT | The question the video asks. |
| 3 | 2 | You see what you talk about on your feed and in ads. | EXEMPT | Your experience. No listed source covers ads. |
| 4 | 2 | "…is my phone listening to me?" | EXEMPT | Your question. |
| 5 | 2 | "This video won't explain every ad." | PROCESS | True, and it keeps the video from claiming why you see those ads. No listed source covers ads. |
| 6 | 2 | "But it does explain what my phone's voice assistant is really doing." | SIMPLIFIED | The sources cover Siri, Google Assistant and Alexa on Echo devices, and the video explains how each waits for its wake word. "Voice assistant", not "microphone", is the right scope: none covers other apps. Which assistant is on your phone is not said. |
| 7 | 3 | On screen: "My phone is always listening." | EXEMPT | The assumption being corrected; it is deleted on screen. |
| 8 | 3 | "My phone's assistant isn't sending everything I say to the cloud." | SIMPLIFIED | Google: in standby "it won't send what you're saying to Google servers". Amazon (help page, CONFIRMED BY KEYA): no audio "stored or sent to the cloud unless the device detects the wake word". Apple: the waveform arrives at the Siri server "if the various stages on the iPhone pass it on". These are the companies' statements about their own assistants, and Alexa's are about Echo devices. Beat 8 covers wake-ups by mistake. |
| 9 | 3 | "It only listens for one thing: its name." | SIMPLIFIED | Apple: "listens for just those two words". Google: "an activation, like when it hears 'Hey Google'", which can also be manual. Amazon lets you choose among wake words (aboutamazon.com lists "Alexa", "Amazon", "Echo", "Ziggy", "Computer"). "Its name" is a simplification; beats 8 and 9 give the exceptions. |
| 10 | 3 | On screen: "It only listens for its name." | SIMPLIFIED | Same as row 9. |
| 11 | 4 | "When you turn on 'Hey Siri'…" | SIMPLIFIED | Apple: the detector runs "on a recent iPhone with the 'Hey Siri' feature enabled". It does not use the words "turn on". |
| 12 | 4 | "…a very small speech recognizer runs all the time. It listens for just those two words." | SUPPORTED | Apple: "A very small speech recognizer runs all the time and listens for just those two words." |
| 13 | 4 | "When it hears them, the rest of Siri wakes up and listens to your request." | SIMPLIFIED | Apple: "the rest of Siri parses the following speech as a command or query"; "If the score is high enough, Siri wakes up." |
| 14 | 5 | "The detector uses a neural network." | SUPPORTED | Apple: the detector "uses a Deep Neural Network (DNN)". |
| 15 | 5 | "It turns the sound of your voice into guesses about speech sounds…" | SIMPLIFIED | Apple: the DNN converts "the acoustic pattern of your voice at each instant into a probability distribution over speech sounds". |
| 16 | 5 | "…and adds them up into a confidence score." | SIMPLIFIED | Apple: "a temporal integration process to compute a confidence score". "Adds them up" is a plain-language stand-in. |
| 17 | 5 | "If the score is high enough, Siri wakes up." | SUPPORTED | Apple, same sentence. |
| 18 | 6 | "…if the score is close, but not quite there, the phone becomes a little more sensitive for a few seconds." | SIMPLIFIED | Apple: if the score is between a lower and the normal threshold, "the system enters a more sensitive state for a few seconds". Apple does not say "a little". |
| 19 | 6 | "So if you say 'Hey Siri' again, it wakes up, even without trying harder." | SUPPORTED | Apple: "if the user repeats the phrase, even without making more effort, then Siri triggers". |
| 20 | 7 | "Google and Amazon describe something similar." | SUPPORTED | Each company describes its own product waiting for a wake word. No listed source compares them, and "describe" keeps it as their own statements. |
| 21 | 7 | "Google Assistant waits in standby mode until it hears 'Hey Google'." | SIMPLIFIED | Google: "designed to wait in standby mode until it detects an activation, like when it hears 'Hey Google.'" An activation can also be manual. |
| 22 | 7 | "In standby, it doesn't send what you're saying to Google's servers." | SUPPORTED | Google: "When in standby mode, it won't send what you're saying to Google servers or anyone else." |
| 23 | 7 | "Amazon says no audio is stored or sent to the cloud unless an Echo device detects its wake word, or you press a button." | CONFIRMED BY KEYA | Help page, quoted in your notes. aboutamazon.com adds that "Echo devices are designed to record audio only after the device detects your chosen wake word (or if the action button is pushed)" and that until then "Alexa does not record or store" what is said. That covers "stored" and the button. The "sent to the cloud" part rests on your quote of the help page. |
| 24 | 8 | "It isn't perfect." | SUPPORTED | Google and Apple both describe wake-ups that were not intended (rows 25 and 26). |
| 25 | 8 | "A noise that sounds like 'Hey Google' can wake it up by mistake, and then your request is sent." | SUPPORTED | Google: after an activation it "exits standby mode and sends your request to Google servers. This can also happen if there is a noise that sounds like 'Hey Google'". |
| 26 | 8 | "Apple lists phrases like 'are you serious' that could wake Siri by mistake." | SUPPORTED | Apple's Personalized page names "are you serious" and "in Syria today" as examples of a false accept: the device waking to a phrase that is not "Hey Siri". |
| 27 | 8 | "So Siri learns its owner's voice, to wake up mostly for you." | SIMPLIFIED | Apple: personalize each device so it "(for the most part) only wakes up when the primary user says 'Hey Siri'", using a few enrollment phrases. This is a research article on the design, and the product may differ now. |
| 28 | 9 | "And some features skip the wake word on purpose." | CONFIRMED BY KEYA | Help page (Follow Up Mode). The aboutamazon.com page does not mention it. |
| 29 | 9 | "Alexa's Follow Up Mode lets you ask another question without saying 'Alexa' again." | CONFIRMED BY KEYA | Help page, per your notes. Not on the aboutamazon.com page. |
| 30 | 10 | "…Yes, but only for its name." | SIMPLIFIED | Your framing, as in row 9. Beats 8 and 9 are the exceptions (a false wake, Follow Up Mode). |
| 31 | 10 | "It's always checking, and it doesn't send what I say until I call it." | SIMPLIFIED | Apple "runs all the time"; Google and Amazon say nothing is sent in standby or before the wake word (rows 8, 22, 23). This now says "doesn't send", which is what the sources say, not "not recording". Beats 8 and 9 are the exceptions. |
| 32 | 11 | The prompt to paste into Claude. | PROCESS | An instruction. Claude's answer is not checked here. |
| 33 | 11 | "…check your settings: see if 'Hey Siri' or 'Hey Google' is on." | EXEMPT | Your advice. The sources do show these settings exist: Google lets you "turn off 'Hey Google'"; Apple refers to "the 'Hey Siri' feature enabled". |
| 34 | 12 | "Built with Claude, for Humanitarians AI." | PROCESS | True of the process described at the top of `SCRIPT.md`. |

## Open items for you

None stops the audio. Nothing in the script was changed.

1. **Amazon.** Rows 23, 28 and 29 rest on your confirmation of the help page. aboutamazon.com supports the "stored" and
   button parts of row 23 but says nothing about Follow Up Mode or sending to the cloud, so those two rest on your quotes
   alone.
2. **"My phone's assistant" (rows 8, 31).** Kept as is, as you decided, because it rests on the Apple and Google sources.
   Alexa's statements are about Echo devices, and no listed source says how Alexa works on a phone.

## On-screen labels in the drawn scenes (planned)

Labels restate the narration and add no new figure. No numbers are shown anywhere.

- **B01 (typed ask and result lines):** "A tiny listener waits for one phrase" (row 12), "A score decides when it wakes"
  (row 17), "A wrong wake can still happen" (row 25). The greeting "Hi, Keya" keeps its comma, as in your earlier films;
  the composer's greeting always has the form "cue, name". The typed ask is "Explain what my phone's voice assistant is
  doing."; it adds no claim.
- **B02:** "a trip", "something to buy", "my feed", "ad", "is my phone listening?", "not every ad", "what the voice assistant
  does", "my experience". Nothing says why the ads appear.
- **B03 (typed, then corrected):** "My phone is always listening." then "It only listens for its name." Same verdict as
  rows 9 and 10.
- **B04:** "tiny listener", "Hey Siri", "just those two words", "rest of Siri", "your request", a switch "on". The strip of
  sound passes the listener and is not shown being erased, as your visuals note says.
- **B05:** "guesses about speech sounds", "confidence score", "high enough", "wakes up". Bars and meter are shapes, not
  real values.
- **B06:** "close", "wakes up", "a little more sensitive", "a few seconds". The ring has no number.
- **B07:** "standby", "something similar", "Google says", "Amazon says" (row 23).
- **B08:** "Hey Google", "are you serious", "wakes Siri", "mostly for you".
- **B09:** "Alexa", "Follow Up Mode", "on purpose" (rows 28 and 29).
- **BVDT:** the heading "Only for its name" (words from the script) and the verdict lines, with their commas removed
  (rows 30 and 31).

## Your notes for the fact check, followed

- Nothing was added that is not checked against your sources. Every row above is marked.
- Beat 2 says "voice assistant". The video does not claim why you see those ads, either way. "This video won't explain
  every ad" is the only line about ads.
- Beat 4: your quoted Apple passage matches the page word for word. "When you turn on" is SIMPLIFIED (row 11).
- Beat 5 is marked SIMPLIFIED for the DNN and the temporal integration.
- Beat 6 matches Apple's second-chance mechanism. "A little" is the only addition (row 18).
- Beat 7: "describe something similar" is read as each company describing its own product; no source compares them. Google's
  quotes match the page. Amazon's help page is CONFIRMED BY KEYA, and aboutamazon.com's "designed to record audio only
  after the device detects your chosen wake word" is on the page.
- Beat 8: Google's quote matches. Apple's "are you serious" and "in Syria today" are on the Personalized page. "Mostly" is
  kept.
- Beat 9 rests on Amazon's help page, confirmed by you. aboutamazon.com does not mention Follow Up Mode.
- Beat 10 now says "doesn't send", matching the sources (rows 30 and 31).
- Beat 11: the line about watching for the light was removed from the script, so no light claim is made. Claude's answer
  to the prompt is not checked.
