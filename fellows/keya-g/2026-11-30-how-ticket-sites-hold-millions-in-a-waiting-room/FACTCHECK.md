# FACTCHECK — How Concert Ticket Sites Hold a Million Fans in a Waiting Room

Narration is `SCRIPT.md` verbatim. This check changed nothing in the script and added no claim or source. Suggested
wordings below are for you to decide on.

## Sources, and what was actually read

Only the seven sources listed in `SCRIPT.md` count as evidence.

| Source | Result |
|---|---|
| allkpop article (Mexico City sell-out) | **Confirmed by Keya in a browser:** about 1.1 million, "simultaneously", Mexico City, Ticketmaster credited; no tour name and no show count. My fetch got HTTP 403, so I have not read it myself. |
| Cloudflare docs, "About Waiting Room" | Page text read. |
| Cloudflare "Waiting Room" product page | Page text read as served; the listed address redirects to /products/waiting-room/. |
| Cloudflare blog, random queueing | Opening and the queueing sections read; the rest searched for key terms. |
| SoFi Stadium announcement | Announcement text read. |
| IBTimes UK article (BTS presale guide) | Read through a fetch tool that returns short quotes and summaries; the bots sentence was checked against its quoted wording. Beat 8's new line is checked against this article only. |
| Time Out tickets guide | The presale passages read; the rest searched for key terms. |

The Cloudflare About page and blog were fetched again for the revised lines. Pages were fetched as they stood at checking and can change. Text that a page loads only in a live browser would be missed.

**Verdicts:** SUPPORTED · SIMPLIFIED (true in outline, detail dropped) · PARTLY (source is weaker than the sentence) ·
NOT FOUND (the passage quoted in your notes was not on the page as fetched) · NOT STATED (no readable source says it) ·
NOT VERIFIED (depends on a page that could not be read) · EXEMPT (your experience, view or framing) · PROCESS (about this video).

**Tally (31 rows):** 11 SUPPORTED · 12 SIMPLIFIED · 1 PARTLY · 0 NOT FOUND · 0 NOT STATED · 0 NOT VERIFIED · 4 EXEMPT · 3 PROCESS

## Claims by beat

| # | Beat | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | 1 | "…how concert ticket sites hold a million fans in a waiting room." (also the title, and beat 12) | PARTLY | The figure behind it is about 1.1 million for one sale, the Mexico City dates (rows below). No listed source says ticket sites generally hold that many. |
| 2 | 1 | "The voice you're hearing is an AI voice reading my script." | PROCESS | True: Kokoro `af_bella`. |
| 3 | 2 | Never queued yourself; watched friends. Wait for the exact time; a screen shows progress and people ahead; then fastest fingers first. | EXEMPT | Your experience through your friends, and the narration says so. Not checked against any site. |
| 4 | 3 | "It's not just the fastest click that wins. Before you can click at all, a queue decides who goes first." | SIMPLIFIED | Cloudflare About: a visitor enters a waiting room "if page traffic approaches a user-defined threshold"; otherwise they access the page directly. So there is not always a queue. "Not just the fastest click" is framing. |
| 5 | 3 | On screen: "The fastest click wins." corrected to "The queue decides who goes first." | SIMPLIFIED | The first line is the viewer's likely assumption. The second has the same limit as the row above. |
| 6 | 4 | "When BTS's world tour went on sale in Mexico City…" | SUPPORTED | Keya confirmed Mexico City in the allkpop article. SoFi and Time Out cover a BTS world tour. No tour name is said. |
| 7 | 4 | "…about 1.1 million users joined the virtual waiting room … according to Ticketmaster as reported by allkpop." | SUPPORTED | Confirmed by Keya in the allkpop article, in a browser. The site refused my fetch, so I have not read it myself. The figure and the Ticketmaster credit are confirmed. |
| 8 | 4 | "…at the same time…" | SUPPORTED | Confirmed by Keya in the allkpop article, in a browser. The site refused my fetch, so I have not read it myself. The article says "simultaneously". |
| 9 | 5 | "A website can't serve everyone at once. So when traffic gets too high, a virtual waiting room steps in." | SIMPLIFIED | Cloudflare About: queues visitors "when your traffic approaches a previously defined threshold that might otherwise bring an application down". "Can't serve everyone at once" is shorthand for a capacity limit. |
| 10 | 5 | "Instead of letting everyone hit the site and crash it, it lets people through a few at a time." | SIMPLIFIED | Cloudflare About ("might otherwise bring an application down"; "dynamic outflow of requests") and product page ("protects origin servers from being overwhelmed"). "Crash" and "a few at a time" are plain wording; the number let in is set by the site. |
| 11 | 5 | "As spots open up, more people are let in." | SIMPLIFIED | Cloudflare About: "Because waiting rooms support dynamic inflow and outflow, new spots appear more quickly"; the cookie manages "dynamic outflow". The sentence puts that in plain words. |
| 12 | 6 | "How does it remember you? Each visitor gets a cookie." | SIMPLIFIED | Cloudflare About: "Each user receives a cookie to manage the dynamic outflow of requests…". Blog: assigned "an encrypted cookie" on joining. This is Cloudflare's product; no source says every ticket site does it. |
| 13 | 6 | "It shows when you first arrived…" | SUPPORTED | Blog: the cookie is used "to prove your initial arrival time and status". |
| 14 | 6 | "…and your place in the queue." | SIMPLIFIED | Blog says "status", not "place". The cookie holds an arrival-time bucket that first-in-first-out ordering uses. In a random queue (beat 7) arrival order does not decide who goes next. |
| 15 | 7 | "There are different ways to choose who goes next." | SUPPORTED | Blog: FIFO, and "an additional approach: random queueing". |
| 16 | 7 | "First in, first out works like a supermarket line: people are seen in the order they arrive." | SUPPORTED | Blog: waiting "to check out at a supermarket"; "people are seen in the order they arrive". |
| 17 | 7 | "A random queue works more like a raffle: people are picked at random, whenever they arrived." | SUPPORTED | Blog: the raffle comparison; "users are selected from the Waiting Room at random, regardless of their initial arrival time". |
| 18 | 7 | "Joining early gives you more chances, but doesn't guarantee you a place." | SUPPORTED | Blog: "will give you more attempts to be accepted, but does not guarantee you will be let in". |
| 19 | 7 | "It's designed to give everyone a fair chance." | SUPPORTED | Blog: "Random queueing is designed to give everyone a fair chance." |
| 20 | 8 | "For the BTS presales, the queue also checked who you were." | SIMPLIFIED | SoFi and Time Out describe rules for the ARMY Membership presale. Rules differed by region (for example SoFi gives different membership types for North America and for the UK and Europe). They are announced rules, not an observed check. |
| 21 | 8 | "You needed an ARMY Membership." | SIMPLIFIED | SoFi: "Only ARMY MEMBERSHIP holders who register in advance will be eligible to join the queue". The advance registration is left out. |
| 22 | 8 | "And to help stop bots and duplicate purchases, as IBTimes reported, …" | SIMPLIFIED | IBTimes: "To prevent duplicate purchases and bot activity, BigHit emphasised that Weverse and Ticketmaster accounts must use the same email for presale eligibility — a detail often overlooked by fans." The reason now sits on the email match, as in the article. The article credits BigHit, which the narration leaves out, and links to no original. "To help stop" claims no more than "to prevent", and does not say all bots are stopped. |
| 23 | 8 | "…your Weverse email had to match your Ticketmaster email. If they didn't match, you couldn't join the queue at all." | SUPPORTED | SoFi: "must match the email associated with the account holder's Ticketmaster account. If the emails do not match, it will not be possible to join the queue." Time Out agrees on matching. |
| 24 | 8 | "Then your membership number unlocked the tickets." | SUPPORTED | SoFi: the 9-digit number "must be entered to unlock access to tickets". Time Out: it "becomes your presale key". It unlocks access, not a guaranteed ticket. |
| 25 | 9 | "…getting through the queue isn't the end … you still have to choose your seats quickly." | EXEMPT | What you saw through your friends, and the narration says so. |
| 26 | 9 | "The queue can't make more tickets. It only decides who gets the chance to try." | EXEMPT | Framing, as your notes say. In the BTS presale, membership rules also decided who could try (beat 8). |
| 27 | 10 | "The waiting room isn't just slowing you down." | SIMPLIFIED | Cloudflare About: visitors wait "until it is their turn", and the room guards against traffic that might bring an application down. So it slows you and does more. |
| 28 | 10 | "It's keeping the site alive." | SIMPLIFIED | Cloudflare About and product page: protects against surges that might bring an application down or overwhelm servers. |
| 29 | 10 | "And first in line, or a fair chance? I think every site has to choose." | EXEMPT | Your view. The blog offers both methods and says each suits different situations. |
| 30 | 11 | The prompt and "ask yourself which kind it might be." | PROCESS | An instruction and a question. Claude's answer is not checked here. A queue may not be either of these two kinds. |
| 31 | 12 | "Built with Claude, for Humanitarians AI." | PROCESS | True of the process described at the top of `SCRIPT.md`. |

## Open items

None blocks the audio. One is yours to weigh:

1. **Title, beats 1 and 12, "a million fans" (PARTLY).** It rests on one sale. Keep it as your framing, or narrow it, for
   example "how a concert ticket site held a million fans".

Also: **beats 5 to 7 describe Cloudflare's product.** No listed source says Ticketmaster or the BTS sale used Cloudflare.
The script does not say so, and no visual should suggest it.

## Resolved by your edits

- Beat 8, the IBTimes line: the reason now sits directly on the email match, so it is no longer read as the reason for the
  queue or the membership.
- Beat 6 source tag: `SCRIPT.md` now lists the About page and the Cloudflare blog (Random Queueing). The blog carries the
  arrival-time wording ("to prove your initial arrival time and status"); the About page carries the cookie.

- Beat 4: the tour name and show count are gone; the rest is confirmed from your reading of the article.
- Beat 5: "the next person is let in" is now "As spots open up, more people are let in."
- Beat 6: "a small piece of data" and "if you leave the page" are gone.
- Beat 10: now "isn't just slowing you down".
- Title: "Millions" is now "a Million". The folder name and file slug still say "millions"; neither is shown or spoken.

## On-screen labels in the drawn scenes

The scenes add short labels that restate the narration and add no new claim or figure. B05 to B07 are labelled "general
idea", name no company and carry nothing over from the BTS beats. B06 shows "first arrived" and "place in queue" (SIMPLIFIED,
as in the table). B07 shows "early: more tries", "no guarantee", "a fair chance". B08 shows "BTS presales", "ARMY Membership",
the two email names, "must match", "no match", "cannot join", "helps stop bots" (the IBTimes reason, SIMPLIFIED as in the table; it does not say all
bots are stopped), "tickets unlocked" (access, not a guaranteed ticket); the six
blank number blocks are decoration, not a digit count. B09 shows "no extra tickets" (your framing).

In the 9:16 version the B04 attribution reads "Ticketmaster via allkpop" (shortened to fit; same attribution), the
verdict card header reads "Inside the Concert Ticket Waiting Room" (the full title was cut off), and the verdict lines are
"The waiting room isn't just slowing you down." / "It's keeping the site alive." / "First in line or a fair chance?" /
"I think every site has to choose." Narration is unchanged.

## Your notes for the fact check, followed

- Beats 2 and 9 are marked as your experience through friends.
- Beat 4 keeps "as reported by allkpop"; no other cities or numbers were added.
- Beat 8 is marked SIMPLIFIED for region differences. The IBTimes reason keeps "as IBTimes reported" and "to help", is tied to
  the email match only, and does not say all bots are stopped. The Ticketmaster UK help page is not used.
- Beat 10 "I think every site has to choose" is your view. Beat 9 "can't make more tickets" is framing.
- No photos, logos or screenshots are used in the drawn scenes. The outro carries the Humanitarians AI mark.
