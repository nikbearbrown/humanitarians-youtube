# Is My Phone Always Listening? — Script

**Fellow:** Keya G. · **Week 10** · **Voice:** Kokoro `af_bella` · **Pronounce:** Keya = kˈeɪjɛə ("Kay-yeah"); Insta = "IN-stuh"; check "Siri", "Alexa" by ear

Story plan, topic, research and decisions: Keya. Example script drafted with Claude from Keya's story plan and reading notes; Keya approved and edited it.
Visuals: simple illustrative graphics only (a phone, a microphone, a sound wave, a strip of sound passing the listener (not shown being erased), a score meter with two lines, a speech bubble, a cloud). No company logos, no screenshots of real apps or ads.

## 1. Intro
Hi, I am Keya, and this video is about whether my phone is always listening. The voice you're hearing is an AI voice reading my script.

## 2. Hook
Whenever I talk about a trip or something I want to buy, I start seeing it on my Insta feed, or in ads everywhere. And I wonder: is my phone listening to me? This video won't explain every ad. But it does explain what my phone's voice assistant is really doing.
`[Keya's experience]`

## 3. Overview
On screen, typed then corrected: "My phone is always listening." → "It only listens for its name."

My phone's assistant isn't sending everything I say to the cloud. It only listens for one thing: its name. Let's see how it works, step by step.

## 4. A tiny listener
When you turn on "Hey Siri", a very small speech recognizer runs all the time. It listens for just those two words. When it hears them, the rest of Siri wakes up and listens to your request.
`[Apple: Hey Siri]`

## 5. A confidence score
The detector uses a neural network. It turns the sound of your voice into guesses about speech sounds, and adds them up into a confidence score. If the score is high enough, Siri wakes up.
`[Apple: Hey Siri]` — SIMPLIFIED

## 6. A second chance
And if the score is close, but not quite there, the phone becomes a little more sensitive for a few seconds. So if you say "Hey Siri" again, it wakes up, even without trying harder.
`[Apple: Hey Siri]`

## 7. What isn't sent
Google and Amazon describe something similar. Google Assistant waits in standby mode until it hears "Hey Google". In standby, it doesn't send what you're saying to Google's servers. And Amazon says no audio is stored or sent to the cloud unless an Echo device detects its wake word, or you press a button.
`[Google Assistant privacy help; Amazon Alexa privacy help]`

## 8. When it gets it wrong
It isn't perfect. A noise that sounds like "Hey Google" can wake it up by mistake, and then your request is sent. Apple lists phrases like "are you serious" that could wake Siri by mistake. So Siri learns its owner's voice, to wake up mostly for you.
`[Google Assistant privacy help; Apple: Personalized Hey Siri]`

## 9. Not always the wake word
And some features skip the wake word on purpose. Alexa's Follow Up Mode lets you ask another question without saying "Alexa" again.
`[Amazon Alexa privacy help]`

## 10. Verdict
So, is my phone always listening? Yes, but only for its name. It's always checking, and it doesn't send what I say until I call it.

## 11. Your turn
Your turn. Paste this into Claude: Explain how a wake word works on my phone, and what gets sent to the cloud, in simple steps. And check your settings: see if "Hey Siri" or "Hey Google" is on.

Prompt shown on screen: "Explain how a wake word works on my phone and what gets sent to the cloud, in simple steps."

## 12. Outro
Is My Phone Always Listening? Built with Claude, for Humanitarians AI.

## Notes for the fact check
- Keya's rule: nothing goes in that isn't checked against these sources. Flag anything unsupported, and don't add claims or sources without asking.
- Beat 2 is Keya's own experience. "Voice assistant", not "microphone": the sources cover voice assistants only. The video must not claim why she sees those ads, either way: no listed source covers ads, so it only says this video won't explain every ad.
- Beat 4: Apple, "Hey Siri": "A very small speech recognizer runs all the time and listens for just those two words. When it detects 'Hey Siri', the rest of Siri parses the following speech as a command or query." "When you turn on" refers to the "Hey Siri" setting.
- Beat 5 is SIMPLIFIED: Apple says the DNN converts the acoustic pattern of your voice at each instant into a probability distribution over speech sounds, then a temporal integration process computes a confidence score, compared with a threshold.
- Beat 6: Apple's "second-chance mechanism": a lower threshold; if the score is between the lower and the normal threshold, the system enters a more sensitive state for a few seconds, so a repeat triggers Siri "even without making more effort".
- Beat 7: "describe something similar" means each company describes its own product; no source compares them. Google ("designed to wait in standby mode until it detects an activation"; "When in standby mode, it won't send what you're saying to Google servers or anyone else"); Amazon ("No audio is stored or sent to the cloud unless the device detects the wake word (or Alexa is activated by pressing a button)"). These are the companies' own statements of design. Amazon's help page blocks automated fetching: Keya read it in her browser and quoted it in her notes; the aboutamazon.com myths page also says Echo devices are "designed to record audio only after the device detects your chosen wake word".
- Beat 8: Google ("This can also happen if there is a noise that sounds like 'Hey Google' or an unintended manual activation"); Apple, Personalized Hey Siri (false accepts such as "are you serious" or "in Syria today"; personalization so the device "(for the most part) only wakes up when the primary user says 'Hey Siri'"). Keep "mostly".
- Beat 9: Amazon help page (Follow Up Mode allows follow-up requests without repeating the wake word), confirmed by Keya in her browser.
- Beat 10 is Keya's framing, worded to match the sources ("doesn't send", Google and Amazon); Beats 8 and 9 give the exceptions.
- Beat 11: Claude's answer to the prompt is not checked here.

## Sources
- Apple Machine Learning Research, "Hey Siri: An On-device DNN-powered Voice Trigger for Apple's Personal Assistant" — https://machinelearning.apple.com/research/hey-siri
- About Amazon, "Busting the 5 biggest myths about Amazon's Alexa" — https://www.aboutamazon.com/news/devices/busting-the-5-biggest-myths-about-amazons-alexa
- Apple Machine Learning Research, "Personalized Hey Siri" — https://machinelearning.apple.com/research/personalized-hey-siri
- Google Assistant Help, "How Google Assistant is designed for your privacy" — https://support.google.com/assistant/answer/11091714
- Amazon Help, "Alexa, Echo Devices, and Your Privacy" — https://www.amazon.com/gp/help/customer/display.html?nodeId=GVP69FUJ48X9DK8V
