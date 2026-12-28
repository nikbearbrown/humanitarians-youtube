# How Does My Phone Authenticator Make a New Code Every 30 Seconds? — Script

**Fellow:** Keya G. · **Week 11** · **Voice:** Kokoro `af_bella` · **Pronounce:** Keya = kˈeɪjɛə ("Kay-yeah"); TOTP = letter by letter ("T-O-T-P"); check "GitHub" and "QR" by ear

Story plan, topic, research and decisions: Keya. Example script drafted with Claude from Keya's story plan and reading notes; Keya approved and edited it.
Visuals: simple illustrative graphics only (a phone, a laptop with a login box, a QR code, a key, a clock cut into 30-second slots, two matching 6-digit code boxes, an airplane icon, a notification bubble). No company logos, no screenshots of real apps or websites, and no real codes, secrets or QR codes.

## 1. Intro
Hi, I am Keya, and this video is about how my phone's authenticator makes a new code every 30 seconds. The voice you're hearing is an AI voice reading my script.

## 2. Hook
When I log in to GitHub, I usually just type my password. But sometimes, like on a new browser, it asks for one more thing: a 6-digit code from my phone. The code changes every 30 seconds. I even turned on airplane mode, and the codes kept changing. So where do they come from?
`[Keya's experience]`

## 3. Overview
On screen, typed then corrected: "The website sends my phone the code." → "My phone makes the code itself."

With an authenticator app, the website doesn't send my phone the code. My phone makes it, and the website makes the same one. Let's see how it works, step by step.

## 4. The QR code
When I set it up, GitHub showed me a QR code. That QR code holds a secret key, and my authenticator app saves it. The website keeps the same secret. That one scan is the moment they share it.
`[GitHub Docs; RFC 6238]` — SIMPLIFIED

## 5. The 30-second clock
These codes follow a standard called TOTP, a time-based one-time password. It cuts time into steps, 30 seconds by default. Every new step gives a new code.
`[RFC 6238]`

## 6. Secret plus time
To make a code, the app mixes the secret with the current time step, and turns the result into 6 digits. The website does the same calculation on its side. Same secret, same time step, same code.
`[RFC 6238; GitHub Docs]` — SIMPLIFIED

## 7. No internet needed
That's why my phone doesn't need the internet. Google says its Authenticator app can still make codes without an internet connection or mobile service. And Microsoft says its codes don't need the internet either.
`[Google Authenticator help; Microsoft Authenticator FAQs]`

## 8. A bit of slack
But what if the 30 seconds run out while my code is on its way to the site? The standard recommends allowing at most one time step of network delay, so a site may still accept a code from just before.
`[RFC 6238]`

## 9. When it goes wrong
So the phone's clock matters. Google says its codes depend on the correct time on an Android phone. If that time is wrong, the codes might not work.
`[Google: Time sync help]`

## 10. Codes or a tap
Microsoft's app can also send a sign-in notification that you respond to. That's different. Microsoft says those notifications need the internet. The 6-digit codes don't.
`[Microsoft Authenticator FAQs]`

## 11. Verdict
So where does the code come from? It isn't sent to my phone. It's calculated. My phone and GitHub never send each other the code ahead of time. They share a secret from that QR code and the same 30-second clock, so both sides get the same 6 digits.

## 12. Your turn
Your turn. Paste this into Claude: Explain how my authenticator app makes a new 6-digit code every 30 seconds without internet, in simple steps. And if you use an authenticator app, save your recovery codes somewhere safe, in case you lose your phone.

Prompt shown on screen: "Explain how my authenticator app makes a new 6-digit code every 30 seconds without internet in simple steps."

## 13. Outro
How Does My Phone Authenticator Make a New Code Every 30 Seconds? Built with Claude, for Humanitarians AI.

## Notes for the fact check
- Keya's rule: nothing goes in that isn't checked against these sources. Flag anything unsupported, and don't add claims or sources without asking.
- Beat 2 is Keya's own experience: she usually logs in to GitHub with her password, and only sometimes (for example on a new browser) is asked for a code. The video does not claim why GitHub asks. The airplane mode test is Keya's own: with airplane mode on, the codes in her authenticator app kept changing.
- Beat 3: "With an authenticator app" keeps the line true: GitHub Docs also describe a text-message option, where a code is sent to the phone.
- Beat 4 is SIMPLIFIED. GitHub Docs, manual TOTP setup: the QR code's parameters include "Type: TOTP" and "Secret: This is the encoded setup key"; after scanning, "the app displays a six-digit code that you can enter on GitHub". "The website keeps the same secret" (and Beat 6's "the website does the same calculation") rests on RFC 6238, which GitHub follows ("Type: TOTP"), where the code is made from a shared secret (K) known to both the prover (the app) and the verifier (the server).
- Beat 5: RFC 6238 §4.1, "X represents the time step in seconds (default value X = 30 seconds)"; example: with T0 = 0 and X = 30, T = 1 at Unix time 59 seconds and T = 2 at 60 seconds. "30 seconds by default" matches Keya's observation that the code changes every 30 seconds.
- Beat 6 is SIMPLIFIED. RFC 6238 §4.2: "TOTP = HOTP(K, T), where T is an integer and represents the number of time steps"; HOTP uses HMAC-SHA-1 and truncation (RFC 4226). §3: "The prover and verifier MUST use the same time-step value X." "Mixes" stands in for HMAC; "6 digits" is from GitHub Docs.
- Beat 7: Google Authenticator help, "You can still generate codes without an internet connection or mobile service"; Microsoft Authenticator FAQs, "The codes don't require you to be on the internet or connected to data, so you don't need phone service to sign in." Each company speaks for its own app.
- Beat 8: RFC 6238 §5.2 (and the draft it came from), "We RECOMMEND that at most one time step is allowed as the network delay." The line follows the RFC's own reason, network delay (not slow typing). "At most" is the RFC's ceiling, not a requirement to allow a step; "may" because it depends on each site's policy.
- Beat 9: Google, Time sync help, "The codes that Google Authenticator generates depend on the correct time on your Android device"; "might be because the time ... is incorrect". Narration says "an Android phone" because that page is about Android. "The clock matters", not "only works if the clocks agree": the RFC lets servers tolerate some drift. Do NOT show the Time sync steps: Google's main Authenticator page says "The time correction setting is no longer available in version 7.0. The app now uses the time setting on your operating system."
- Beat 10: Microsoft Authenticator FAQs, sign-in responses: "To get sign in notifications and to send your response your device needs to be connected to the internet." Names Microsoft's app only, since Microsoft is the only source for this. "Respond to" matches Microsoft's wording ("send your response"); no "tap". Keya decided to keep this beat.
- Beat 11 is Keya's framing, built from Beats 4 to 6. "Never send each other the code ahead of time": I do type the code into GitHub to log in, but neither side sends it in advance.
- Beat 12: GitHub Docs, setup asks you to save your two-factor recovery codes before 2FA is enabled. Claude's answer to the prompt is not checked here.

## Sources
- GitHub Docs, "Configuring two-factor authentication" — https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication
- IETF, RFC 6238, "TOTP: Time-Based One-Time Password Algorithm" — https://datatracker.ietf.org/doc/html/rfc6238
- Google Account Help, "Get verification codes with Google Authenticator" — https://support.google.com/accounts/answer/1066447
- Google Account Help, "About Time sync for Google Authenticator on Android" — https://support.google.com/accounts/answer/2653433
- Microsoft Support, "Microsoft Authenticator FAQs" — https://support.microsoft.com/en-us/authenticator/microsoft-authenticator-faqs
