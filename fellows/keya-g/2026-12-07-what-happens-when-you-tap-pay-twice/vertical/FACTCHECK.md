# FACTCHECK — What Happens When You Tap Pay Twice?

Narration is `SCRIPT.md` verbatim. This check changed nothing in the script and added no claim or source. Suggested
wordings below are for you to decide on.

## Sources, and what was read

Only the eight sources listed in `SCRIPT.md` count as evidence. All eight loaded, and their page text was extracted and
read at the relevant passages (found by search, then read in context). Pages can change, and text that loads only in a live
browser would be missed.

| Source | Used for |
|---|---|
| Stripe blog, idempotency | Beats 4, 5 |
| Stripe docs, "Idempotent requests" | Beats 2, 3, 5 to 9 |
| PayPal docs, "Idempotency" | Beats 8, 9 (lifetime note) |
| PayPal docs, "Making PayPal REST API requests" | Beats 2, 8, 10 |
| Square docs, "Idempotency" | Beats 4, 6, 7 |
| Square blog, "Understanding the Essentials: Idempotency" | Beats 4, 6, 7, 9 |
| Adyen docs, "API idempotency" | Beats 8, 9 |
| IETF draft, Idempotency-Key header | Beats 7, 8 |

**Verdicts:** SUPPORTED · SIMPLIFIED (true in outline, detail dropped) · PARTLY (source is weaker than or differs from the
sentence) · NOT STATED (no listed source says it) · EXEMPT (your experience, advice or the assumption being corrected) ·
PROCESS (about this video).

**Tally (35 rows):** 13 SUPPORTED · 14 SIMPLIFIED · 0 PARTLY · 1 NOT STATED · 4 EXEMPT · 3 PROCESS

## Claims by beat

| # | Beat | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | 1 | "The voice you're hearing is an AI voice reading my script." (with the topic line) | PROCESS | True: Kokoro `af_bella`. |
| 2 | 2 | You tapped your phone on the Green Line, it touched the reader again by mistake, and you had paid once. | EXEMPT | Your experience. No listed source covers it, and nothing about the fare system is claimed or drawn. |
| 3 | 2 | "I don't know exactly how the T's system caught it" | EXEMPT | A statement of what you don't know. |
| 4 | 2 | "…online payments use a clever idea to stop the same thing." | SUPPORTED | PayPal API requests page: "if a user presses a buy button multiple times, they aren't charged for each button press." Stripe docs: retries "without accidentally performing the same operation twice". "Clever" is your opinion. |
| 5 | 3 | "The app doesn't just ignore your second tap." | NOT STATED | No listed source says what an app does with a second tap. It reads as the correction of a likely assumption, and "just" leaves room for an app to also block the button. |
| 6 | 3 | "A unique key tells the server it's the same payment." | SIMPLIFIED | Stripe docs: the key is what "the server uses to recognize subsequent retries of the same request". It works only if the second request carries the same key (open item 1). |
| 7 | 3 | On screen: "The app ignores your second tap." | EXEMPT | The assumption being corrected; it is deleted on screen. Shortened from `SCRIPT.md`. |
| 8 | 4 | "Networks are unreliable." | SUPPORTED | Stripe blog, same sentence. |
| 9 | 4 | "Your Wi-Fi drops…" | SUPPORTED | Stripe blog: "trouble connecting to Wi-Fi". |
| 10 | 4 | "…or the app freezes." | SIMPLIFIED | Neither source tagged on this beat mentions a freezing app. Square blog (listed) names "Client failures, networking errors, or just poorly written code"; a freeze is a plain example of a client failure. |
| 11 | 4 | "Sometimes the payment goes through, but the confirmation never reaches you." | SUPPORTED | Square docs: the payment is processed but "your connection fails before you receive success confirmation". Stripe blog: "The call could succeed, but the connection break before the server can tell its client". |
| 12 | 4 | "So you try again." | SUPPORTED | Square docs: "you make the request again". |
| 13 | 5 | "To make retrying safe, the app attaches a unique key to the payment request." | SIMPLIFIED | Stripe blog and docs: "a client generates" a unique key. The client is whatever calls the payment API, often a shop's server, not necessarily your app. |
| 14 | 5 | "It's like a label that says, this is payment number one." | SIMPLIFIED | An analogy. Real keys are random or other unique strings (Stripe docs suggest V4 UUIDs), not a count. |
| 15 | 5 | "Try again, and the same key goes with it." | SIMPLIFIED | Stripe blog: the client "retries the request with the same ID". That is what a client should do; it is not automatic. |
| 16 | 6 | "The first time the server sees a key, it processes the payment and saves the answer." | SIMPLIFIED | Stripe docs, API v1: saves "the status code and body of the first request" for a key, "after endpoint execution begins". A request that fails validation is not saved. |
| 17 | 6 | "When the same key comes back, it doesn't take the money again." | SUPPORTED | Square docs: "It doesn't take the payment again." |
| 18 | 6 | "It sends back the answer it already has." | SIMPLIFIED | Stripe API v1 returns the saved response; Square docs return the first successful response; Square blog says "the current successful response". PayPal's idempotency page says latest status, and Stripe API v2 may return an updated response. |
| 19 | 7 | "…if the same key arrives with a different amount… It returns an error" | SIMPLIFIED | Square docs: a different amount gives an error, but "this behavior might vary depending on the API". Stripe docs: errors if parameters differ (stated for API v1). The IETF draft says a server that does not compare payloads treats it as a duplicate. |
| 20 | 7 | "…the server doesn't guess… because one key should mean one payment." | SUPPORTED | Square blog: "for each transaction you want to make, you have a unique idempotency_key". Stripe gives the reason as preventing accidental misuse. |
| 21 | 8 | "Stripe, PayPal, Square and Adyen all use this idea" | SUPPORTED | Each of the four has a listed page describing it. PayPal notes that not all of its APIs support the header. |
| 22 | 8 | "…but their rules differ." | SUPPORTED | The listed pages give different key lifetimes (rows below) and describe different replies to a repeat. |
| 23 | 8 | "One big difference is how long they remember a key." | SUPPORTED | Stripe, Adyen and PayPal give different lifetimes. "Big" is your judgment. No figure for Square was found on its two listed pages. |
| 24 | 8 | "Stripe can remove keys after at least 24 hours." | SIMPLIFIED | Stripe docs: "after they're at least 24 hours old", stated for API v1. |
| 25 | 8 | "Adyen keeps them for 7 to 14 days." | SUPPORTED | Adyen docs: "Idempotency keys are valid for a period of 7 to 14 days after first submission." |
| 26 | 8 | "PayPal keeps its ID for up to 45 days." | SIMPLIFIED | PayPal API requests page: "PayPal stores the ID for up to 45 days." Its idempotency page says to see each API's reference for how long; those references are not listed sources and were not read. |
| 27 | 8 | "There's even a draft internet standard for it." | SUPPORTED | IETF Internet-Draft, intended status Standards Track. It is a draft, not an adopted standard. |
| 28 | 9 | "Servers don't keep every key forever." | SIMPLIFIED | Stripe removes keys, Adyen and PayPal give limited lifetimes. No source says this of every server. |
| 29 | 9 | "So a retry is only safe while the key is still remembered." | SUPPORTED | PayPal: retry "for as long as the server stores the ID". Stripe: a key reused after removal starts a new request. |
| 30 | 9 | "…if your second tap creates a new key, the server sees a brand new payment." | SIMPLIFIED | Square blog: making a new key each time the code runs would charge the customer twice, though it adds that the same card token could not be charged twice anyway. So other safeguards may still stop it. |
| 31 | 10 | "Usually, you pay once." | SIMPLIFIED | PayPal API requests page supports it for repeated presses when the ID is used. "Usually" is deliberate and no source gives a rate: these cover retries with the same key only. |
| 32 | 10 | "It's not the button that protects you. It's the key behind it." | SIMPLIFIED | Framing. No listed source discusses button protections; apps may use them too. |
| 33 | 11 | The prompt to paste into Claude. | PROCESS | An instruction. Claude's answer is not checked here. |
| 34 | 11 | "…check your account before you tap again." | EXEMPT | Your advice. No listed source gives it. |
| 35 | 12 | "Built with Claude, for Humanitarians AI." | PROCESS | True of the process described at the top of `SCRIPT.md`. |

## Open items for you

None stops the audio.

1. **PayPal's 45 days (beat 8).** The figure is on PayPal's API requests page. Its idempotency page says each API's
   reference gives how long the ID is stored, so a particular PayPal API may differ. "Up to" allows for shorter.
2. **A new key (beat 9).** True for the key check itself. The Square blog notes another safeguard can still stop a double
   charge.
3. **Beat 3, "doesn't just ignore your second tap"** stays NOT STATED: no listed source says what apps do. It works as
   framing.
4. **Same key (beats 3, 10, title).** Beat 9 now says what happens with a new key, which covers the earlier concern.

## Resolved by your edits

- Beat 8 no longer compares Stripe's saved answer with PayPal's latest status, so the difference between PayPal's two
  pages no longer affects the narration. Beat 6 still says "the server", not Stripe.
- Beat 8 now says "after at least 24 hours", matching the Stripe docs.
- Beat 9 no longer says a server "can't" remember every key.

## On-screen labels in the drawn scenes

Labels restate the narration and add no new figure.

- **B03:** the typed correction is "A unique key says it's the same payment.", shortened from the script's "A unique key
  tells the server it's the same payment." Same verdict (SIMPLIFIED). The voice reads the full script line.
- **B02:** "paid once" and "how: unknown" (your experience), then "online payments", "a key", "a clever idea". Nothing shows
  how the fare system works.
- **B04 to B07:** "payment done", "no confirmation", "try again?", "payment 1" (a label, not a real key format), "money",
  "processed", "saved answer", "sent back", "no second charge", "amount A" and "amount B" (not money figures), "error".
- **B08:** the only figures on screen: Stripe "24 hours or more", Adyen "7 to 14 days", PayPal "up to 45 days"; Square's
  card reads "not listed": no lifetime was found on its two listed pages. "internet standard" carries a "draft" stamp.
- **B09:** a blank calendar, "safe only while remembered", "new key", "new payment".

## Your notes for the fact check, followed

- Beat 2 is marked as your experience; the MBTA system is not explained.
- Beat 4 rests on the Stripe blog and Square docs; only "the app freezes" needs the Square blog.
- Beat 5 is marked SIMPLIFIED for who the "client" is.
- Beat 6 says "the server", not Stripe. Beat 7 was checked against the passages your notes name.
- Beat 8: all three figures are in the company's own docs, so none is dropped. It says "draft".
- Beat 9 was checked against the Stripe docs and Square blog.
- Beat 10 "Usually" is kept. Beat 11 is treated as an instruction.
