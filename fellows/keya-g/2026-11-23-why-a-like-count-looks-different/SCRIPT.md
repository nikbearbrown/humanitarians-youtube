# Why a "Like" Count Looks Different on Two Phones — Script

**Fellow:** Keya G. · **Week 7** · **Voice:** Kokoro `af_bella` · **Pronounce:** Keya = kˈeɪjɛə ("Kay-yeah")

Story plan, topic, research and decisions: Keya. Example script drafted with Claude from Keya's story plan and research notes; Keya approved and edited it.
Visuals: simple illustrative graphics only (two phones with a heart and a count, database copies on a map, a split network, a cinema seat map, cache tiers). No Facebook, Instagram, YouTube or other app logos, and no screenshots of real apps.

## 1. Intro
Hi, I am Keya, and this video is about why a like count can look different on two phones. The voice you're hearing is an AI voice reading my script.

## 2. Hook
I've noticed that when someone likes a post, the count doesn't always change on another screen until that person refreshes. Two phones, the same post, two different numbers. So which one is right?
`[Keya's experience]`

## 3. Overview
On screen, typed then corrected: "One of the phones is wrong." → "That phone is just behind." (short, with no commas, so the correction finishes typing early and the text can be large with normal line spacing)

Neither phone is broken. There are many copies of that count, and each phone is seeing a copy at a slightly different moment. Let's see how, step by step.

## 4. Many copies
Big apps don't keep just one copy of their data. They keep many copies in different places. This is called replication. It keeps the data available, and helps keep it from being lost if one copy fails.
`[IBM: What is data replication; Wikipedia: Replication (computing)]`

## 5. Catching up
But copies take time to update. So for a moment, two copies can show different numbers. This is called eventual consistency: if no new changes are made, all the copies eventually return the latest value.
`[Wikipedia: Eventual consistency]`

## 6. The trade-off
Why not keep every copy in sync, all the time? A rule called the CAP theorem says that when part of a network can't reach the rest, a system has to choose: always give the most recent answer, even if that sometimes means no answer at all, or always give an answer, even if it's a little old.
`[Wikipedia: CAP theorem]`

## 7. Tickets and likes
Which one matters depends on what you're counting. If two people try to buy the same cinema seat, the system has to be exactly right, or the seat is sold twice. But a like count that's a moment behind? That's fine.
`[Keya's example]`

## 8. A real system
Facebook's engineers described their system for this, called TAO, in a research paper. At the time, it handled a billion reads and millions of writes every second, and only zero point two percent of requests were writes. It explicitly favoured availability over strong consistency, and its copies usually caught up in less than a second.
`[Bronson et al., "TAO: Facebook's Distributed Data Store for the Social Graph", USENIX ATC]`

## 9. Seeing your own like
So why do I see my own like straight away? The paper describes what's called read-after-write consistency: the person who makes a change sees it right away, even before every copy has caught up.
`[Bronson et al., TAO]`

## 10. Verdict
The count isn't wrong. It's just catching up. For a like, being fast matters more than being perfect. For a ticket, it's the other way round. I think every app has to choose what it can afford to get slightly wrong.

## 11. Your turn
Your turn. Open the same post on two devices, like it on one, and watch how long the other takes to change. Then paste this into Claude: Explain eventual consistency using a like count on two phones, and why a ticket site might need every copy to agree.

Prompt shown on screen: "Explain eventual consistency using a like count on two phones, and why a ticket site might need every copy to agree."

## 12. Outro
Why a Like Count Looks Different on Two Phones. Built with Claude, for Humanitarians AI.

## Notes for the fact check
- Keya's rule: nothing goes in that isn't checked against these sources. Flag anything unsupported, and don't add claims or sources without asking.
- Beat 2 is Keya's own experience; beat 7's cinema-seat example is Keya's own example, not a claim about any specific ticket system.
- Beat 4: from IBM and Wikipedia on replication (copies in different places, for availability and against data loss).
- Beat 5: Wikipedia: "if no new updates are made to a given data item, eventually all read accesses to that item will return the last updated value", and before convergence "different queries for a record see different values."
- Beat 6: Wikipedia: "if there is a network partition, one has to choose between consistency or availability"; consistency is "every read receives the most recent write or an error"; availability is that every request gets a response. "Even if it's a little old" is a simplification.
- Beat 8: TAO paper: "a billion reads and millions of writes each second"; "only 0.2% of requests involving a write"; "explicitly favors availability and per-machine efficiency over strong consistency"; "replication lag is usually less than one second." The paper is about Facebook's system at the time it was written; the narration says "described", not how it works today.
- Beats 4, 8, 9, 10 and 11 were reworded after the first fact check: "helps keep it from being lost" (IBM: "helps minimize"); beat 8 in past tense, as the paper describes the system when it was written; beat 9 credited to the paper; the verdict's last line is Keya's view ("I think"); the prompt says a ticket site "might need" every copy to agree, not that it can't work that way.
- Beat 9: the paper says TAO provides read-after-write consistency "within a single tier" under normal operation; the narration simplifies this. Mark SIMPLIFIED.
- The YouTube "301 views" source was dropped: it's a personal blog about bot verification, not replication.
- No app logos or screenshots; the "post" and "phones" are generic drawings.

## Sources
- IBM, "What is data replication?" — https://www.ibm.com/think/topics/data-replication
- Wikipedia, "Replication (computing)" — https://en.wikipedia.org/wiki/Replication_(computing)
- Wikipedia, "Eventual consistency" — https://en.wikipedia.org/wiki/Eventual_consistency
- Wikipedia, "CAP theorem" — https://en.wikipedia.org/wiki/CAP_theorem
- Nathan Bronson et al., "TAO: Facebook's Distributed Data Store for the Social Graph", USENIX ATC — https://files.usenix.org/s3fs-public/cdn/atc13-bronson.pdf
