# How Does My Phone Authenticator Make a New Code Every 30 Seconds?

**Creator:** Keya G. · **Project:** Humanitarians AI / Brutalist Videos · **Project manager:** Tanmay S.
**Reporting period:** Week 11

The folder is named for Week 11, the week this work counts toward.

[Script](SCRIPT.md) · [Beat sheet](beat_sheet.json) · [Portrait beat sheet](vertical/beat_sheet.json) · [Manim scenes](scenes.py) · [Portrait scenes](vertical/scenes.py) · [Fact check](FACTCHECK.md) · [Shot list](SHOTLIST.md) · [Prompts](PROMPTS.md) · [Frictional log](FRICTIONAL.md)

## This week's contribution

- **Question:** how does my phone's authenticator make a new 6-digit code every 30 seconds, even in airplane mode?
- **Starting assumption the video corrects:** the website sends my phone the code.
- **What I built:** a 13-beat, 2:43 Brutalist explainer. It covers the QR code that holds a shared secret, the 30-second time steps of the TOTP standard, how the secret and the time make the same 6 digits on both sides, why no internet is needed, the one step of slack for network delay, why the phone's clock matters, and how a sign-in notification is different from a code.
- **Result:** the code isn't sent to my phone, it's calculated. My phone and the website share a secret from the QR code and the same 30-second clock, so both sides get the same 6 digits.
- **Next:** the [Week 11 progress video](../2026-12-21-week-11-progress/README.md).

## Human and AI work

**My decisions:**
- The topic, from my own experience of logging in to GitHub and being asked for a code from my phone.
- Story plan, research, the overview correction, the verdict, the Your Turn prompt and pronunciations.
- The airplane mode test: with airplane mode on, the codes in my authenticator app kept changing. The video does not claim why GitHub asks for a code.
- Keeping Beat 10, the Microsoft sign-in notification, in the video.
- Keeping the "website" lines as simplified, because they rest on RFC 6238's general model and not on a GitHub statement.
- No time-sync steps on screen, because Google's main page says the time correction setting is no longer in version 7.0.
- Asking that no box appear empty before its text, accepting the shorter portrait titles, and asking for the vertical Beat 9 text to match the narration.
- I listened to the audio, reviewed the stills and both review cuts, and asked for visual fixes in both versions.

**AI tools and voices:**
- Claude drafted an example script from my story plan and reading notes, which I approved and edited.
- Claude Code wrote the beat sheets, Manim scenes, fact check, shot list and prompts, drafted this README and the frictional log, and ran the builds and gate fixes with my approval.
- Narration is AI-generated (Kokoro `af_bella`) and says so in its first beat.

**What I rejected or corrected:**
- Beat 3 now says "With an authenticator app", because GitHub also offers a text-message option where a code is sent to the phone.
- Beats 4 and 6 say "the website" and not "GitHub" for the server side, because GitHub's docs describe only the app side.
- Beat 8 says the standard recommends "at most" one time step of network delay and that a site "may" accept an earlier code. The slack is for network delay, not slow typing.
- Beat 9 says "the clock matters" and "an Android phone", because Google's page is about Android and does not say the codes only work if the clocks agree.
- Beat 10 says "Microsoft's app" and "respond to", which is Microsoft's own wording.
- The verdict says my phone and GitHub "never send each other the code ahead of time", because I do type the code into GitHub to log in.
- Beat 6 in the landscape cut: the "the website" panel was an empty outline before its contents arrived. It now appears whole when the narration says "The website does the same calculation".
- Beat 9 in the landscape cut: the "the website" title touched the top of its clock. It now has a gap.
- Vertical: the title is shortened to "How Does My Authenticator Make a New Code?" in Beat 1 and the closing title card, and the verdict card reads "A New Code Every 30 Seconds?". The landscape cut keeps the full title.
- Vertical Beat 9: the Google card now reads "Google says codes depend on correct time on Android", to match the narration and the source.

**What remains unverified or open:**
- See [FACTCHECK.md](FACTCHECK.md): of 44 rows, 21 are supported, 14 simplified, 5 my own experience or advice, and 4 about how the video was made.
- The three "website" lines (Beats 3, 4 and 6) rest on RFC 6238's general prover and verifier model. GitHub Docs lists "Type: TOTP" and describes the app side only. That GitHub follows RFC 6238 is my reading, not a GitHub statement.
- "That's why my phone doesn't need the internet" is my reasoning from Beats 4 to 6. Google and Microsoft each say their own app's codes work without the internet, and no listed source says "because".
- The fact check read the five sources as page text, and pages can change. I read the Google and Microsoft pages myself in my browser.
- Claude's answer to the Your Turn prompt is not checked.
- The vertical version has a different layout. Beats 4, 5, 7, 8 and 10 swap between texts that landscape shows together, and Beat 8 has no line and no "on its way" label at the end.
- The outro logo card is marked "sparse by design" in both beat sheets, with a written reason.

## Watch

| Format | File | Link |
|---|---|---|
| 16:9 landscape, 3840×2160, 2:43 | `AuthenticatorCode_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1GnkWEK_Z9706FXAzg3Ej1bwrLgp2QGUk/view?usp=drive_link) |
| 9:16 vertical, 2160×3840, 2:43 | `AuthenticatorCode_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1XN4rIR8FM5kVOgbmAfG8cXp7CU9mvvv_/view?usp=drive_link) |

## Reproduce

From the `brutalist.art` toolkit, with `REEL` set to this folder:

```bash
./art run "$REEL"
./art final "$REEL" --height 2160
./art run "$REEL/vertical" --height 3840
./art final "$REEL/vertical" --height 3840
```

## Sources

See the Sources list in [SCRIPT.md](SCRIPT.md#sources) and the claim-by-claim evidence in [FACTCHECK.md](FACTCHECK.md).
