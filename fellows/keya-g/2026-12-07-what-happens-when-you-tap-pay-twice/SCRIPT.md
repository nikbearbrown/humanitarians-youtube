# What Happens When You Tap Pay Twice? — Script

**Fellow:** Keya G. · **Week 9** · **Voice:** Kokoro `af_bella` · **Pronounce:** Keya = kˈeɪjɛə ("Kay-yeah"); check "PayPal", "Stripe", "Adyen" ("AD-yen") by ear

Story plan, topic, research and decisions: Keya. Example script drafted with Claude from Keya's story plan and reading notes; Keya approved and edited it.
Visuals: simple illustrative graphics only (a phone, a Pay button, a dotted network line that breaks, a server box, a key tag, a saved-answer card, a calendar for the key's lifetime). No company logos, no screenshots of real apps, no MBTA logos or photos.

## 1. Intro
Hi, I am Keya, and this video is about what happens when you tap Pay twice. The voice you're hearing is an AI voice reading my script.

## 2. Hook
On the Green Line in Boston, I tapped my phone to pay for my ride. Then, by mistake, my phone touched the reader again. When I checked, I'd only paid once. I don't know exactly how the T's system caught it, but online payments use a clever idea to stop the same thing.
`[Keya's experience]`

## 3. Overview
On screen, typed then corrected: "The app just ignores your second tap." → "A unique key tells the server it's the same payment."

The app doesn't just ignore your second tap. A unique key tells the server it's the same payment. Let's see how it works, step by step.

## 4. Why it happens
Networks are unreliable. Your Wi-Fi drops, or the app freezes. Sometimes the payment goes through, but the confirmation never reaches you. So you try again.
`[Stripe blog; Square docs]`

## 5. The key
To make retrying safe, the app attaches a unique key to the payment request. It's like a label that says, this is payment number one. Try again, and the same key goes with it.
`[Stripe docs; Square docs]` — SIMPLIFIED

## 6. The server remembers
The first time the server sees a key, it processes the payment and saves the answer. When the same key comes back, it doesn't take the money again. It sends back the answer it already has.
`[Stripe docs; Square docs; Square blog]`

## 7. Same key, different amount
And if the same key arrives with a different amount, the server doesn't guess. It returns an error, because one key should mean one payment.
`[Square docs; Stripe docs]`

## 8. Same idea, different rules
Stripe, PayPal, Square and Adyen all use this idea, but their rules differ. One big difference is how long they remember a key. Stripe can remove keys after at least 24 hours. Adyen keeps them for 7 to 14 days. PayPal keeps its ID for up to 45 days. There's even a draft internet standard for it.
`[Stripe docs; PayPal docs; Square docs; Adyen docs; IETF draft]`

## 9. Keys don't last forever
Servers don't keep every key forever. So a retry is only safe while the key is still remembered. And if your second tap creates a new key, the server sees a brand new payment.
`[Stripe docs; Square blog]`

## 10. Verdict
So, what happens when you tap Pay twice? Usually, you pay once. It's not the button that protects you. It's the key behind it.

## 11. Your turn
Your turn. Paste this into Claude: Explain idempotency keys using a real example of paying for food online, and what happens if my Wi-Fi drops right after I tap Pay. And next time an app freezes while you're paying, check your account before you tap again.

Prompt shown on screen: "Explain idempotency keys using a real example of paying for food online, and what happens if my Wi-Fi drops right after I tap Pay."

## 12. Outro
What Happens When You Tap Pay Twice? Built with Claude, for Humanitarians AI.

## Notes for the fact check
- Keya's rule: nothing goes in that isn't checked against these sources. Flag anything unsupported, and don't add claims or sources without asking.
- Beat 2 is Keya's own experience on the MBTA Green Line. Do not explain how the MBTA's fare system works; no listed source covers it. The video only uses it as the hook.
- Beat 4: Stripe blog, "Networks are unreliable."; Square docs describe a payment that succeeds but the connection fails before the confirmation arrives.
- Beat 5 is SIMPLIFIED: in the docs, the "client" that creates the key is the system calling the payment API (often the shop's server), not necessarily the phone. The docs say a client generates the key.
- Beat 6: Stripe's saved-response behaviour is stated for API v1; say "the server", not Stripe, in narration. Stripe docs (saves the status code and body of the first request for a key; retries return the saved response); Square docs (same key, the endpoint knows it's a duplicate and doesn't take the payment again); Square blog (same key returns the current successful response).
- Beat 7: Square docs (same key with a different amount returns an error); Stripe docs (compares incoming parameters with the original and errors if they differ).
- Beat 8: key lifetimes must be checked in each company's own docs: Stripe (keys can be removed after they're at least 24 hours old, stated for API v1), Adyen (7 to 14 days), PayPal (up to 45 days). If any figure isn't in the official doc, flag it and I'll drop it. IETF draft is still a draft, so say "draft".
- Beat 9: Stripe docs (a new request is generated if a key is reused after the original is pruned); Square blog (protection only works when the retry carries the same key).
- Beat 10 "Usually, you pay once" is deliberate: these protections cover retries with the same key, not every possible double charge.
- Beat 11 is an instruction; Claude's answer is not checked here.

## Sources
- Stripe blog, "Designing robust and predictable APIs with idempotency" — https://stripe.com/blog/idempotency
- Stripe docs, "Idempotent requests" — https://docs.stripe.com/api/idempotent_requests
- PayPal docs, "Idempotency" — https://developer.paypal.com/api/rest/reference/idempotency/
- PayPal docs, "Making PayPal REST API requests" — https://developer.paypal.com/api/make-api-requests
- Square docs, "Idempotency" — https://developer.squareup.com/docs/build-basics/common-api-patterns/idempotency
- Square blog, "Understanding the Essentials: Idempotency" — https://developer.squareup.com/blog/understanding-the-essentials-idempotency
- Adyen docs, "API idempotency" — https://docs.adyen.com/development-resources/api-idempotency
- IETF draft, "The Idempotency-Key HTTP Header Field" — https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/
