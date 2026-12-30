# FACTCHECK — How Does My Phone Authenticator Make a New Code Every 30 Seconds?

Narration is `SCRIPT.md` verbatim, as updated after the first fact check. This check changed nothing in the script and
added no claim or source. The first-pass flags that you fixed are marked in the open items below.

## Sources, and what was read

Only the five sources listed in `SCRIPT.md` count as evidence. Nothing else was used to support a claim.

| Source | Status | Used for |
|---|---|---|
| GitHub Docs, "Configuring two-factor authentication" | Loaded; the passages below were found in the page text | Beats 2, 4, 6, 12 |
| IETF, RFC 6238 | Loaded; read sections 3, 4.1, 4.2, 5.2 and 6 | Beats 3 to 6, 8, 9 |
| Google Account Help, "Get verification codes with Google Authenticator" | Loaded; the passages below were found in the page text | Beat 7 |
| Google Account Help, "About Time sync for Google Authenticator on Android" | Loaded; the passages below were found in the page text | Beat 9 |
| Microsoft Support, "Microsoft Authenticator FAQs" | Loaded; the passages below were found in the page text | Beats 7, 10 |

All five were fetched as raw page text, not viewed in a browser, so anything that loads only in a live browser would be
missed. Pages can change. Nothing needed your confirmation, because no source blocked fetching.

**Verdicts:** SUPPORTED · SIMPLIFIED (true in outline, detail dropped) · PARTLY (the source is weaker than, narrower than
or different from the sentence) · NOT STATED (no listed source says it) · EXEMPT (your experience, advice or the
assumption being corrected) · PROCESS (about this video).

**Tally (44 rows):** 21 SUPPORTED · 14 SIMPLIFIED · 0 PARTLY · 0 NOT STATED · 5 EXEMPT · 4 PROCESS

## Claims by beat

| # | Beat | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | 1 | "…how my phone's authenticator makes a new code every 30 seconds." | SUPPORTED | GitHub Docs, manual setup parameters: "Period: The default of 30 (seconds) is used". RFC 6238 §4.1: "default value X = 30 seconds". It is a default, and a site could set another. |
| 2 | 1 | "The voice you're hearing is an AI voice reading my script." | PROCESS | True: Kokoro `af_bella`. |
| 3 | 2 | "When I log in to GitHub, I usually just type my password. But sometimes, like on a new browser, it asks for one more thing…" | EXEMPT | Your experience. The video does not claim why GitHub asks, and no listed source says when. |
| 4 | 2 | "…a 6-digit code from my phone." | SUPPORTED | GitHub Docs: "the app displays a six-digit code that you can enter on GitHub"; "Digits: The default of 6 is used". |
| 5 | 2 | "The code changes every 30 seconds." | SUPPORTED | Same as row 1. Your own observation also. GitHub's page says "every few seconds" in one sentence; the 30 comes from the Period line, not from that sentence. |
| 6 | 2 | "I even turned on airplane mode, and the codes kept changing." | EXEMPT | Your own test. It is consistent with rows 26 and 27. |
| 7 | 2 | "So where do they come from?" | EXEMPT | Your question. |
| 8 | 3 | On screen: "The website sends my phone the code." | EXEMPT | The assumption being corrected; it is deleted on screen. For the text-message option, GitHub Docs does describe GitHub sending a code ("Configuring two-factor authentication using text messages"), so the assumption is true there. The narration now opens "With an authenticator app" for that reason (row 9). |
| 9 | 3 | "With an authenticator app, the website doesn't send my phone the code." | SUPPORTED | Scoped to an app, as the GitHub text-message option requires. GitHub Docs: the app "generates" the code. RFC 6238 §4.2: the code is computed from the shared secret and the time-step count, with no step in which the verifier sends it. |
| 10 | 3 | "My phone makes it, and the website makes the same one." | SIMPLIFIED | "My phone makes it": GitHub Docs and RFC 6238 §4.2. "The website makes the same one": RFC 6238 describes a verifier that checks the code against its own calculation (§5.2, §6), and GitHub Docs lists "Type: TOTP", the RFC's scheme. GitHub Docs does not describe its server side or name the RFC, so that link rests on your note. See open item 1. |
| 11 | 3 | On screen: "My phone makes the code itself." | SIMPLIFIED | Same as row 9. |
| 12 | 3 | "Let's see how, step by step." | PROCESS | An invitation. |
| 13 | 4 | "When I set it up, GitHub showed me a QR code." | SUPPORTED | GitHub Docs: "Under 'Scan the QR code'… Scan the QR code with your mobile device's app." Also your experience. |
| 14 | 4 | "That QR code holds a secret key…" | SUPPORTED | GitHub Docs: the parameters "encoded in the QR code" include "Secret: This is the encoded setup key". The page also calls the setup key "the TOTP secret". |
| 15 | 4 | "…and my authenticator app saves it." | SIMPLIFIED | GitHub Docs: "The TOTP application saves your account on GitHub.com". It says the app saves the account, not the word "key". RFC 6238 requires the prover to hold the secret (R2). |
| 16 | 4 | "The website keeps the same secret." | SIMPLIFIED | RFC 6238 R2: "The prover and verifier MUST either share the same secret or the knowledge of a secret transformation to generate a shared secret." GitHub Docs lists "Type: TOTP" but does not say what its server stores. As in row 10, the step from RFC to GitHub rests on your note. See open item 1. |
| 17 | 4 | "That one scan is the moment they share it." | SIMPLIFIED | The sequence fits GitHub Docs: scan, then the app makes codes. The page also offers "setup key" to enter by hand if you can't scan, so scanning is the usual route, not the only one. |
| 18 | 5 | "These codes follow a standard called TOTP, a time-based one-time password." | SUPPORTED | RFC 6238's title; GitHub Docs: "A time-based one-time password (TOTP) application", and "Type: TOTP". |
| 19 | 5 | "It cuts time into steps, 30 seconds by default." | SUPPORTED | RFC 6238 §4.1: "X represents the time step in seconds (default value X = 30 seconds)"; §4.2: with X = 30, T = 1 at 59 seconds and T = 2 at 60 seconds. |
| 20 | 5 | "Every new step gives a new code." | SIMPLIFIED | RFC 6238 §5.2: "An OTP generated within the same time step will be the same." That gives "same step, same code". It does not say in words that a new step always gives a different one. |
| 21 | 6 | "…the app mixes the secret with the current time step…" | SIMPLIFIED | RFC 6238 §4.2: "TOTP = HOTP(K, T)", where T is the number of time steps; HOTP uses HMAC-SHA-1. "Mixes" stands in for HMAC. |
| 22 | 6 | "…and turns the result into 6 digits." | SIMPLIFIED | RFC 6238 §1.2: the HMAC output "is truncated to obtain user-friendly values"; GitHub Docs: "Digits: The default of 6". |
| 23 | 6 | "The website does the same calculation on its side." | SIMPLIFIED | Same basis as row 10: RFC 6238's verifier. See open item 1. |
| 24 | 6 | "Same secret, same time step, same code." | SUPPORTED | RFC 6238 R2 (same secret), R4 ("MUST use the same time-step value X"), §5.2 (same step, same OTP). |
| 25 | 7 | "That's why my phone doesn't need the internet." | SIMPLIFIED | The "why" is your reasoning from beats 4 to 6: the calculation in RFC 6238 §4 uses a secret and a time, and describes no network step. No listed source says "because". |
| 26 | 7 | "Google says its Authenticator app can still make codes without an internet connection or mobile service." | SUPPORTED | Google help: "You can still generate codes without an internet connection or mobile service." The sentence is under "If you set up 2-Step Verification". |
| 27 | 7 | "And Microsoft says its codes don't need the internet either." | SUPPORTED | Microsoft FAQs, verification codes: "No. The codes don't require you to be on the internet or connected to data, so you don't need phone service to sign in." |
| 28 | 8 | "But what if the 30 seconds run out while my code is on its way to the site?" | SUPPORTED | RFC 6238 §5.2: "the gap… between the time that the OTP was generated and the time that the OTP arrives at the receiving system may be large", and "When an OTP is generated at the end of a time-step window, the receiving time most likely falls into the next time-step window." |
| 29 | 8 | "The standard recommends allowing at most one time step of network delay…" | SUPPORTED | RFC 6238 §5.2: "We RECOMMEND that at most one time step is allowed as the network delay." "At most" is the ceiling, and the line now uses the RFC's own reason. |
| 30 | 8 | "…so a site may still accept a code from just before." | SUPPORTED | RFC 6238 §5.2: a validation system "SHOULD typically set a policy" and "should compare OTPs not only with the receiving timestamp but also the past timestamps" within the delay. "May" fits that it depends on each site's policy; no listed source says what GitHub's is. |
| 31 | 9 | "So the phone's clock matters." | SUPPORTED | Google Time sync page: the codes "depend on the correct time"; RFC 6238 §6 treats clock drift between client and validator, and lets the validator tolerate a limited number of steps. "Matters" does not say "only works if they agree". |
| 32 | 9 | "Google says its codes depend on the correct time on an Android phone." | SUPPORTED | Google Time sync page: "The codes that Google Authenticator generates depend on the correct time on your Android device." The page is about Android, and the narration now says so. |
| 33 | 9 | "If that time is wrong, the codes might not work." | SUPPORTED | Same page: "it might be because the time on your Android device is incorrect". |
| 34 | 10 | "Microsoft's app can also send a sign-in notification that you respond to." | SUPPORTED | Microsoft FAQs: "sign in notifications" and "send your response". "Respond to" matches; there is no "tap" in the text and none is drawn. The line names only Microsoft's app, the one listed source for this. |
| 35 | 10 | "That's different." | EXEMPT | Your framing. |
| 36 | 10 | "Microsoft says those notifications need the internet." | SUPPORTED | Microsoft FAQs, sign-in responses: "Yes. To get sign in notifications and to send your response your device needs to be connected to the internet." |
| 37 | 10 | "The 6-digit codes don't." | SUPPORTED | Same page: the verification codes "don't require you to be on the internet". The "6-digit" comes from GitHub Docs (row 4). |
| 38 | 11 | "It isn't sent to my phone. It's calculated." | SIMPLIFIED | Your framing from beats 4 to 6; see rows 9, 10 and 21 to 24. It holds for an authenticator app, as in row 9. |
| 39 | 11 | "My phone and GitHub never send each other the code ahead of time." | SIMPLIFIED | Your framing; no listed source says it. It is consistent with RFC 6238 §4.2, where each side computes the code, and with GitHub Docs: you "type the code into the field", so the code reaches GitHub only when you log in. "Ahead of time" keeps that true. |
| 40 | 11 | "They share a secret from that QR code and the same 30-second clock…" | SIMPLIFIED | Secret: rows 14 and 16. "Same 30-second clock" is the same time-step length (RFC 6238 R4) and the same current time. |
| 41 | 11 | "…so both sides get the same 6 digits." | SUPPORTED | Same as row 24. |
| 42 | 12 | The prompt to paste into Claude. | PROCESS | An instruction. Claude's answer is not checked here. |
| 43 | 12 | "…if you use an authenticator app, save your recovery codes somewhere safe, in case you lose your phone." | SIMPLIFIED | Your advice. GitHub Docs: "Save them to a secure location because your recovery codes can help you get back into your account if you lose access", and setup asks you to save them before enabling 2FA. That is GitHub's page, so "if you use an authenticator app" generalizes it, and "lose your phone" is narrower than "lose access". |
| 44 | 13 | "Built with Claude, for Humanitarians AI." | PROCESS | True of the process described at the top of `SCRIPT.md`. |

## Open items for you

None stops the audio. Nothing in the script was changed by this check.

Fixed in your script, and rechecked above: the text-message scope (rows 8, 9), "the website" for the server side
(rows 10, 16, 23), "at most" and "may" (rows 29, 30), "the clock matters" and "an Android phone" (rows 31, 32),
network delay as the reason for the slack (rows 28, 29), "Microsoft's app" and "respond to" (row 34) and "ahead of time"
(row 39). Those rows no longer say more than their source.

Still open, not blocking:

1. **The step from the RFC to GitHub (rows 10, 16, 23).** The three "website" lines rest on RFC 6238's general prover and
   verifier model. GitHub Docs lists "Type: TOTP" and describes the app side only; it does not say what GitHub's
   server stores or computes. Your note says GitHub follows RFC 6238. That is a reasonable reading of "Type: TOTP", but it
   is your inference, not a GitHub statement. They stay SIMPLIFIED, as you decided.
2. **Visuals.** No time-sync steps are shown. Google's main page says the time correction setting is no longer available
   in version 7.0, so those steps may not exist in a current app.

## On-screen labels in the drawn scenes (planned)

Labels restate the narration and add no new figure. The only numbers on screen are 30 and 6, both from the script.
Code boxes hold "#" marks, never digits, so no code is shown. The QR-style icon is a drawn shape that cannot be scanned,
and the key has no characters on it.

- **B01 (typed ask and result lines):** "My phone and the website share a secret" (rows 14, 16), "Both count the same
  30-second steps" (row 19), "Each side gets the same 6 digits" (row 24). The greeting "Hi, Keya" keeps its comma, as
  in your earlier films. The typed ask, "Explain how my phone's authenticator makes a new code.", adds no claim.
- **B02:** "password", "one more thing", "new browser", "every 30 seconds", "where do they come from?", "my experience".
  Nothing says why GitHub asks. "GitHub" is plain text.
- **B03 (typed, then corrected):** "The website sends my phone the code." then "My phone makes the code itself."
  Rows 8, 9 and 11.
- **B04:** "secret key", "saved", "the same secret", "one scan" (rows 14 to 17). The laptop is labelled "GitHub", and its
  matching key "the website".
- **B05:** "30 seconds", "a new code", "TOTP", "time-based one-time password", "30 seconds by default" (rows 18 to 20).
- **B06:** "mix", "6 digits", "same secret", "same time step", "same code"; the laptop is labelled "the website"
  (rows 21 to 24).
- **B07:** "no internet", "Google says", "Microsoft says" (rows 26 and 27).
- **B08:** "on its way", "at most one step back", the laptop labelled "a site" (rows 28 to 30). The code box travels along a
  line to the site and arrives in the next slot; nothing is drawn about typing. The picture of a code from two steps back
  being turned away illustrates "at most one" and is not a sourced figure.
- **B09:** "the phone's clock matters", "might not work", "Google says ... on an Android phone" (rows 31 to 33).
- **B10:** "Microsoft says" under the left side, "a response needs the internet", "codes don't", "Microsoft says" (rows 34, 36, 37). No tap is drawn.
- **BVDT:** the heading "It's calculated" and the verdict lines, with their commas removed (rows 38 to 41).

## Your notes for the fact check, followed

- Nothing was added that is not checked against your sources. Every row above is marked.
- Beat 2: no claim about why GitHub asks. The airplane-mode line is your test (row 6).
- Beat 3: "With an authenticator app" keeps the line true against the text-message option (rows 8, 9).
- Beat 4: your note says "SIMPLIFIED" and that "the website keeps the same secret" rests on RFC 6238. Confirmed, with the
  GitHub-to-RFC step as open item 1.
- Beat 5: matches RFC 6238 §4.1, including the T = 1 at 59 seconds and T = 2 at 60 seconds example.
- Beat 6: your note says "mixes" stands in for HMAC and "6 digits" is from GitHub Docs. Confirmed (rows 21 and 22).
- Beat 7: both quotes match their pages word for word. Each company speaks for its own app.
- Beat 8: the line follows the RFC's own reason, network delay, not slow typing. "At most" is the ceiling and "may" follows each site's policy. Confirmed (rows 28 to 30).
- Beat 9: both Google quotes match, and "an Android phone" matches the page's scope. The Time sync steps are not shown, as
  you said.
- Beat 10: the Microsoft quote matches, "respond to" matches its wording, and the line names Microsoft's app only. The beat is kept, as you decided.
- Beat 11 is your framing, built from beats 4 to 6 (row 39).
- Beat 12: GitHub Docs does ask you to save recovery codes before 2FA is enabled. Claude's answer to the prompt is not
  checked.
