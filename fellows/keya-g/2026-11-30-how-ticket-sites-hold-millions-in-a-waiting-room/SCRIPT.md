# How Concert Ticket Sites Hold a Million Fans in a Waiting Room — Script

**Fellow:** Keya G. · **Week 8** · **Voice:** Kokoro `af_bella` · **Pronounce:** Keya = kˈeɪjɛə ("Kay-yeah"); check "BTS", "ARMY", "Weverse" by ear

Story plan, topic, research and decisions: Keya. Example script drafted with Claude from Keya's story plan and research notes; Keya approved and edited it.
Visuals: simple illustrative graphics only (a drawn queue counter, a drawn stadium, a crowd of dots, a waiting-room door letting a few through, a cookie tag, a raffle drum, a membership card, a seat map). No BTS photos, members' images, album art, logos, or screenshots of Ticketmaster, Weverse or any real site.

## 1. Intro
Hi, I am Keya, and this video is about how concert ticket sites hold a million fans in a waiting room. The voice you're hearing is an AI voice reading my script.

## 2. Hook
I've never queued for concert tickets myself, but I've watched my friends do it. You wait for the exact time. Then a screen shows how far along you are, and how many people are ahead of you. And when your turn finally comes, it's fastest fingers first.
`[Keya's experience, through her friends]`

## 3. Overview
On screen, typed then corrected: "The fastest click wins." → "The queue decides who goes first."

It's not just the fastest click that wins. Before you can click at all, a queue decides who goes first. Let's see how, step by step.

## 4. A million at once
When BTS's world tour went on sale in Mexico City, about 1.1 million users joined the virtual waiting room at the same time, according to Ticketmaster as reported by allkpop.
`[allkpop, reporting Ticketmaster]`

## 5. The waiting room
A website can't serve everyone at once. So when traffic gets too high, a virtual waiting room steps in. Instead of letting everyone hit the site and crash it, it lets people through a few at a time. As spots open up, more people are let in.
`[Cloudflare: About Waiting Room; Cloudflare Waiting Room page]`

## 6. Your place in line
How does it remember you? Each visitor gets a cookie. It shows when you first arrived and your place in the queue.
`[Cloudflare: About Waiting Room; Cloudflare blog: Random Queueing]`

## 7. Who goes first?
There are different ways to choose who goes next. First in, first out works like a supermarket line: people are seen in the order they arrive. A random queue works more like a raffle: people are picked at random, whenever they arrived. Joining early gives you more chances, but doesn't guarantee you a place. It's designed to give everyone a fair chance.
`[Cloudflare blog: Random Queueing]`

## 8. Checking who's in line
For the BTS presales, the queue also checked who you were. You needed an ARMY Membership. And to help stop bots and duplicate purchases, as IBTimes reported, your Weverse email had to match your Ticketmaster email. If they didn't match, you couldn't join the queue at all. Then your membership number unlocked the tickets.
`[SoFi Stadium announcement; Time Out; IBTimes]`

## 9. Fastest fingers
But getting through the queue isn't the end. From what I saw with my friends, once you're in, you still have to choose your seats quickly. The queue can't make more tickets. It only decides who gets the chance to try.
`[Keya's experience, through her friends]`

## 10. Verdict
The waiting room isn't just slowing you down. It's keeping the site alive. And first in line, or a fair chance? I think every site has to choose.

## 11. Your turn
Your turn. Paste this into Claude: Explain the difference between a first-in-first-out queue and a random queue for concert tickets, and which one is fairer for someone who arrives a minute late. And next time you're in an online queue, ask yourself which kind it might be.

Prompt shown on screen: "Explain the difference between a first-in-first-out queue and a random queue for concert tickets, and which one is fairer for someone who arrives a minute late."

## 12. Outro
How Concert Ticket Sites Hold a Million Fans in a Waiting Room. Built with Claude, for Humanitarians AI.

## Notes for the fact check
- Keya's rule: nothing goes in that isn't checked against these sources. Flag anything unsupported, and don't add claims or sources without asking.
- Beats 2 and 9 are Keya's own experience, through her friends; say so, as the narration does.
- Beat 4: allkpop reports that "according to Ticketmaster, approximately 1.1 million users joined the virtual waiting room simultaneously" for the Mexico City dates (checked in the article: no tour name and no show count, so neither is said). Keep "as reported by allkpop". Do not add other cities or numbers unless asked.
- Beat 5: Cloudflare's About Waiting Room docs (waiting rooms protect the site from traffic surges; as spots open up, more people are let in).
- Beat 6: Cloudflare blog (Random Queueing): each visitor gets a cookie that records when they first arrived and their status in the queue.
- Beat 8 (added at Keya's request): IBTimes reports "To prevent duplicate purchases and bot activity, BigHit emphasised that Weverse and Ticketmaster accounts must use the same email for presale eligibility." Keep "as IBTimes reported" and "to help"; the reason is tied to the email match only; do not say it stops all bots.
- Beat 7: Cloudflare blog: FIFO "simply means that people are seen in the order they arrive"; random: "users are selected from the Waiting Room at random, regardless of their initial arrival time"; "joining a random queue earlier than someone else will give you more attempts to be accepted, but does not guarantee you will be let in"; "Random queueing is designed to give everyone a fair chance."
- Beat 8: SoFi Stadium's announcement: the Weverse ID email "must match the email associated with the account holder's Ticketmaster account. If the emails do not match, it will not be possible to join the queue." Time Out: the nine-digit ARMY Membership number "becomes your presale key". This applied to the North America/Europe presales; rules differed in some regions, so the narration says "for the BTS presales" generally — mark SIMPLIFIED. The Ticketmaster UK help page was unavailable when checked, so it is not used.
- Beat 10: "I think every site has to choose" is Keya's view.
- Beat 9: "The queue can't make more tickets" is framing.
- No photos, logos or screenshots of BTS, Ticketmaster, Weverse or real sites.

## Sources
- allkpop, "BTS sells out Mexico City concerts in 37 minutes as 1.1 million join virtual queue" — https://www.allkpop.com/article/2026/01/bts-sells-out-mexico-city-concerts-in-37-minutes-as-11-million-join-virtual-queue
- Cloudflare docs, "About Waiting Room" — https://developers.cloudflare.com/waiting-room/about
- Cloudflare, "Waiting Room" product page — https://www.cloudflare.com/waiting-room
- Cloudflare blog, "Waiting Room: Random Queueing and Custom Web/Mobile Apps" — https://blog.cloudflare.com/waiting-room-random-queueing-and-custom-web-mobile-apps/
- SoFi Stadium, BTS world tour announcement (ARMY Membership presale details) — https://www.sofistadium.com/news/detail/pop-royalty-bts-announce-their-long-awaited-return-to-the-stage-with-massive-70-date-world-tour-including-four-shows-at-sofi-stadium
- IBTimes, "BTS World Tour 2026: Presale Dates, Ticket Prices, Resale Laws by Country, and How to Avoid Scams" — https://www.ibtimes.co.uk/bts-world-tour-2026-presale-dates-ticket-prices-resale-laws-country-how-avoid-scams-1770831
- Time Out, BTS world tour tickets guide — https://www.timeout.com/usa/news/bts-just-announced-the-largest-k-pop-tour-of-all-time-dates-how-to-get-tickets-011426
