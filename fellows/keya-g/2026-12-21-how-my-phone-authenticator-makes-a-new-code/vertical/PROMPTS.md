# PROMPTS — How Does My Phone Authenticator Make a New Code Every 30 Seconds?

No open generation slots. No image model and no paid API. Bookends are Remotion compositions; B02 and B04–B10 are drawn
Manim scenes. Narration is local Kokoro `af_bella`.

## B01: typed ask

> Explain how my phone's authenticator makes a new code.

Result lines:

> My phone and the website share a secret  
> Both count the same 30-second steps  
> Each side gets the same 6 digits  

## B03: hesitant writer

Typed: "The website sends my phone the code." Replaced by: "My phone makes the code itself." One swap of the whole
sentence, both lines exactly as in `SCRIPT.md`. The correction is planned to finish near a quarter of the beat, before 50%.

## BVDT: verdict card

> It's calculated  
> So where does the code come from?  
> It isn't sent to my phone. It's calculated.  
> My phone and GitHub never send each other the code ahead of time.  
> They share a secret from that QR code and the same 30-second clock so both sides get the same 6 digits.  

The comma in "30-second clock, so" is removed on screen. The heading is words from the script. The narration reads the
script text. Row 39 in `FACTCHECK.md` is about the third line.

## BHTF: Your Turn (typed on screen)

> Explain how my authenticator app makes a new 6-digit code every 30 seconds without internet in simple steps.

This is the "Prompt shown on screen" line of `SCRIPT.md`, unchanged. The narration reads the full script line, including
the comma after "internet" and the part about saving your recovery codes.

A good answer: explains that the app and the website share a secret from the setup scan, that time is cut into steps
(30 seconds by default), that each side mixes the secret with the current step into 6 digits, and that no internet is
needed for that calculation. Claims about how a particular app or site is built would be guesses.

## Listen-check (voice only)

These are phoneme settings and predictions from the voice's text reader, **not a listening result**. Please listen to
the generated audio and tell me what to fix.

| Word | Setting | Predicted sound | Listen in |
|---|---|---|---|
| Keya | `kˈeɪjɛə` | "Kay-yeah" | B01 |
| TOTP | `tˈiː ˈoʊ tˈiː pˈiː` | "T-O-T-P", letter by letter. Without the setting the reader says "TAHT-p" (`tˈɑːtp`). | B05 |
| GitHub | default `ɡˈɪt hˈʌb` | "git-hub" | B02, B04, BVDT |
| QR | default `kjˌuːˈɑːɹ` | "Q-R" | B04, BVDT |
| authenticator | default `ɔːθˈɛntᵻkˌeɪɾɚ` | "aw-THEN-tih-kay-ter" | B01, B04, B07, BHTF |
| Microsoft | default `mˈaɪkɹəsˌɑːft` | "MY-kruh-soft" | B07, B10 |
| Android | default | "AN-droyd" | B09 |
| 6-digit, 30-second | default | "six-digit", "thirty-second" | B02, B06, BVDT, BHTF |

Your script says to check "GitHub" and "QR" by ear. They have no settings, so if either sounds wrong, tell me which and I
will propose a setting for you to approve. Keya and TOTP are the only changes from the defaults, and every beat is at normal speed.
