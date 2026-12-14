# FACTCHECK — Why a Like Count Looks Different on Two Phones

Narration is `SCRIPT.md` verbatim. Nothing in the script was changed by this check. Where a claim is weaker than the
sentence that carries it, the row says so and suggests a wording for you to decide on. Only the five sources listed in
`SCRIPT.md` were used. No claim or source was added.

## How this was checked

Each source listed in `SCRIPT.md` was fetched. For each claim I searched the page text for the claim's key terms and read
the passage around every match. I did not read each page from top to bottom, so a sentence elsewhere on a page that
changes a verdict could have been missed.

| Source (as listed in `SCRIPT.md`) | What was actually read |
|---|---|
| IBM, "What is data replication?" | Page text: the definition, the benefits, the synchronous and asynchronous passage. |
| Wikipedia, "Replication (computing)" | Page text: the opening definition and the terminology section. |
| Wikipedia, "Eventual consistency" | Page text: the opening definition and the soft-state and eventual-consistency passage. |
| Wikipedia, "CAP theorem" | Page text: the opening definition, the consistency, availability and partition-tolerance definitions, and the partition passage. |
| Bronson et al., "TAO: Facebook's Distributed Data Store for the Social Graph" | Text extracted from the PDF. Read: the abstract, the introduction's design statement, the workload section (the 0.2% line), and section 6.1 on consistency. The figures (charts) were not inspected; only the text was. |
| Your own experience and examples | Not checkable. Taken as you describe them. |

The five pages were fetched as they stand now; Wikipedia and IBM pages can change.

**Verdicts:** SUPPORTED (a fetched source says it) · PARTLY (the source is weaker than the sentence) · SIMPLIFIED (true in
outline; detail dropped) · NOT STATED (no listed source says it) · EXEMPT (your own experience, example or view, so not a
sourced claim) · PROCESS (a statement about this video).

Questions (beat 2's "which one is right?", beat 6's "Why not keep every copy in sync, all the time?" and beat 9's "So why
do I see my own like straight away?") are not claims and are not rows, except where they carry one.

**Tally (38 claims):** 10 SUPPORTED · 14 SIMPLIFIED · 0 PARTLY · 9 EXEMPT · 5 PROCESS · 0 NOT STATED.

Nothing is NOT STATED and nothing is PARTLY. The four earlier PARTLY rows and the ticket prompt were fixed by your edits to beats 4, 8, 9, 10 and 11; see "Resolved by your edits". Rows marked SIMPLIFIED are true in outline and are left as they are unless you say otherwise.

## Claims by beat

| # | Beat | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | 1 | "Hi, I am Keya, and this video is about why a like count can look different on two phones." opens the video. | PROCESS | Matches the required opening line in `docs/FELLOWS-SUBMISSION.md`. |
| 2 | 1 | "The voice you're hearing is an AI voice reading my script." | PROCESS | True: Kokoro `af_bella`. Required disclosure in `docs/FELLOWS-SUBMISSION.md`. |
| 3 | 2 | "I've noticed that when someone likes a post, the count doesn't always change on another screen until that person refreshes." | EXEMPT | Your own experience (tagged in `SCRIPT.md`). No listed source describes any particular app doing this, and none is needed for an observation. Taken as you describe it. |
| 4 | 2 | "Two phones, the same post, two different numbers. So which one is right?" | EXEMPT | Your observation and a question. Not a sourced claim. |
| 5 | 3 | "Neither phone is broken." | SIMPLIFIED | Wikipedia, Eventual consistency: "until an update converges, it is possible that different queries for a record see different values", so a difference between two copies is expected in this kind of system. The sources describe the general model. None looked at your two phones or names an app, so this is the explanation your sources support, not a diagnosis of what you saw. See decision 1. |
| 6 | 3 | "There are many copies of that count." | SIMPLIFIED | IBM: "creating and maintaining multiple copies of the same data in different locations". Wikipedia, Replication (computing): "maintain multiple copies of data". The TAO paper describes a data store spread over "thousands of machines" in a "geographically distributed instance", and uses a 'like' as one of its example pieces of data. No listed source says how any given app stores one like count. |
| 7 | 3 | "Each phone is seeing a copy at a slightly different moment." | SIMPLIFIED | Wikipedia, Eventual consistency (different queries see different values until an update converges). TAO paper: a follower "may see a stale value" until consistency is restored, and "replication lag is usually less than one second". "A slightly different moment" is a plain-language rewording; no source uses it. |
| 8 | 3 (on screen) | "One of the phones is wrong." is typed, then corrected to "That phone is just behind." | SIMPLIFIED | On screen only, not narrated. The first line is the viewer's likely misconception, not a claim. The second is the same framing as the narration on the same screen (each phone is seeing a copy at a slightly different moment); no listed source names a particular phone or says one is behind. |
| 9 | 4 | "Big apps don't keep just one copy of their data. They keep many copies in different places." | SIMPLIFIED | IBM and Wikipedia describe replication as a general technique (IBM: "across an organization"; Wikipedia: "serve requests from geographically distributed locations"). The one big system any listed source describes in detail is TAO, which is spread over many machines and places. "Big apps" as a group is not counted or named anywhere, so it is a plain-language stand-in. See decision 2. |
| 10 | 4 | "This is called replication." | SUPPORTED | IBM: "Data replication is the process of creating and maintaining multiple copies of the same data in different locations". Wikipedia: "Replication in computing refers to maintain[ing] multiple copies of data". |
| 11 | 4 | "It keeps the data available." | SUPPORTED | IBM: "as a way of ensuring data availability, reliability and resilience". Wikipedia: replication serves "to improve availability, fault-tolerance, accessibility, and performance". |
| 12 | 4 | "…and helps keep it from being lost if one copy fails." | SUPPORTED | IBM: "even if one copy becomes inaccessible due to disaster, outage or any other reason, another copy can be used as a backup. This redundancy helps organizations minimize downtime and data loss". The reworded sentence keeps the source's "helps", so it does not promise more than IBM does. It is a close paraphrase of "helps minimize… data loss". |
| 13 | 5 | "But copies take time to update." | SIMPLIFIED | IBM: asynchronous replication means data "is first copied to the main server and only then copied to replica servers in batches" (synchronous replication copies at once, so this holds for the asynchronous kind). TAO paper: "Replication lag is usually less than one second." |
| 14 | 5 | "So for a moment, two copies can show different numbers." | SIMPLIFIED | Wikipedia, Eventual consistency: "even without further external updates, until an update converges, it is possible that different queries for a record see different values." "For a moment" is a wording choice; the page gives no time. The TAO paper's "usually less than one second" is the only listed time and is Facebook's system only. |
| 15 | 5 | "This is called eventual consistency." | SUPPORTED | Wikipedia, Eventual consistency: "Eventual consistency is a consistency model used in distributed computing to achieve high availability." |
| 16 | 5 | "…if no new changes are made, all the copies eventually return the latest value." | SUPPORTED | Wikipedia: "if no new updates are made to a given data item, eventually all read accesses to that item will return the last updated value." The TAO paper says the same of its copies: "all copies of data in TAO will be consistent". "Copies return" is a short way to say reads of the copies. |
| 17 | 6 | "A rule called the CAP theorem says that when part of a network can't reach the rest, a system has to choose…" | SUPPORTED | Wikipedia, CAP theorem: "Thus, if there is a network partition, one has to choose between consistency or availability." It is named a theorem ("also named Brewer's theorem"), so "a rule" is a plain-language rewording. |
| 18 | 6 | "…when part of a network can't reach the rest…" | SIMPLIFIED | Wikipedia defines partition tolerance as the system continuing to operate "despite an arbitrary number of messages being dropped (or delayed) by the network between nodes". "Can't reach the rest" is the everyday version. |
| 19 | 6 | "…always give the most recent answer, even if that sometimes means no answer at all…" | SIMPLIFIED | Wikipedia: consistency means "Every read receives the most recent write or an error." Your added clause is the "or an error" half, put in plain words: a system that picks consistency during a partition may refuse to answer rather than answer. "No answer at all" is a plain-language stand-in for "an error"; the page does not use that phrase. |
| 20 | 6 | "…or always give an answer, even if it's a little old." | SIMPLIFIED | Wikipedia: availability means "Every request received by a non-failing node in the system must result in a response, without the guarantee that it contains the most recent version of the data." "Even if it's a little old" is your own simplification, as your note says: the page does not say how old. |
| 21 | 7 | "Which one matters depends on what you're counting." | EXEMPT | Your own view. Consistent with the TAO paper, which says its design suits applications that "should not expect the data to be stale in the common case, but should be able to tolerate it"; that is not support for the sentence. |
| 22 | 7 | "If two people try to buy the same cinema seat, the system has to be exactly right, or the seat is sold twice." | EXEMPT | Your own example, not a claim about any specific ticket system (your note). None of the five sources mentions ticketing or seat booking, so no source checks this. It is reasoning from the CAP page's definition of consistency. |
| 23 | 7 | "But a like count that's a moment behind? That's fine." | EXEMPT | Your own view. Not in any listed source. |
| 24 | 8 | "Facebook's engineers described their system for this, called TAO, in a research paper." | SIMPLIFIED | The paper's authors are listed with "Facebook, Inc." and it describes TAO as the data store for the social graph. Its worked example includes a user's 'like' stored as an association. "For this" is looser: the paper does not discuss like counts looking different on two devices. See decision 5. |
| 25 | 8 | "At the time, it handled a billion reads and millions of writes every second…" | SUPPORTED | TAO paper abstract: "TAO can process a billion reads and millions of writes each second." Body: "Our TAO deployment continuously processes a billion reads and millions of writes per second." "At the time" and the past tense keep it about the paper's system as the paper describes it, not about today, which no listed source covers. |
| 26 | 8 | "…and only zero point two percent of requests were writes." | SUPPORTED | TAO paper: "Reads dominate, with only 0.2% of requests involving a write." The figure is from the paper's measured workload. |
| 27 | 8 | "It explicitly favoured availability over strong consistency…" | SUPPORTED | TAO paper: "explicitly favors availability and per-machine efficiency over strong consistency". The narration keeps the first half of that. |
| 28 | 8 | "…and its copies usually caught up in less than a second." | SUPPORTED | TAO paper: "Replication lag is usually less than one second." |
| 29 | 9 | "So why do I see my own like straight away?" | EXEMPT | Your own experience. Not checked against any app. |
| 30 | 9 | "The paper describes what's called read-after-write consistency…" | SIMPLIFIED | TAO paper: "In normal operation (at most one failure encountered by a request) TAO provides read-after-write consistency within a single tier." The narration credits the paper, as your note asks, but leaves out "in normal operation" and "within a single tier"; the paper also says failing over between tiers "may cause read-after-write consistency to be violated". Marked SIMPLIFIED, as your note asks. |
| 31 | 9 | "…the person who makes a change sees it right away, even before every copy has caught up." | SIMPLIFIED | TAO paper: the cache is updated "synchronously… with locally written values" when the master returns a changeset, and the changeset goes to "the follower tier that originated the write"; other tiers get refills and invalidations asynchronously, and "replication lag is usually less than one second". "Right away" is the narration's wording. Marked SIMPLIFIED, as your note asks. |
| 32 | 10 | "The count isn't wrong. It's just catching up." | SIMPLIFIED | Follows from rows 5 to 7 and 14 above, for the normal case. The TAO paper also says a follower "may see a stale value" while a leader is only partly available, so a count can stay behind longer than a moment when something fails. No listed source says what happened on your phones. See decision 1. |
| 33 | 10 | "For a like, being fast matters more than being perfect. For a ticket, it's the other way round." | EXEMPT | Your view and your own example. The TAO paper's choice of availability over strong consistency is the same kind of trade-off for its own data, but the paper does not say anything about tickets. |
| 34 | 10 | "I think every app has to choose what it can afford to get slightly wrong." | EXEMPT | Your view, now marked "I think". Not claimed as a sourced fact. For context, not support: Wikipedia, CAP theorem, says that during a partition "one has to choose between consistency or availability", and the TAO paper states one system's choice. No listed source covers every app. |
| 35 | 11 | "Open the same post on two devices, like it on one, and watch how long the other takes to change." | PROCESS | An instruction, not a claim. The outcome depends on the app; no listed source predicts what a viewer will see, and some apps may show no gap at all. |
| 36 | 11 | The prompt: "…and why a ticket site might need every copy to agree." | EXEMPT | Your own cinema-seat example, now hedged with "might" (the earlier "can't" is gone). Related to the CAP page's definition: "Consistency means that all clients see the same data at the same time, no matter which node they connect to." No listed source mentions ticketing, and Claude's answer to the prompt is not checked here. |
| 37 | 12 | "Built with Claude, for Humanitarians AI." | PROCESS | True of the process: `SCRIPT.md` says the example script was drafted with Claude from your story plan and research notes, and you approved and edited it. |
| 38 | all | On-screen figures and symbols. | PROCESS | The only figures drawn are the ones in `SCRIPT.md`: a billion reads, millions of writes, 0.2%, less than one second. Counts on the phones and copies are the symbols N and N+1, not numbers. The bars for "a billion" and "millions" show an order-of-magnitude contrast, not scale. |

## Your notes for the fact check, followed

- **Beat 2 and the cinema seat (beat 7)** are your own experience and example, marked EXEMPT. Beat 7's seat example is not treated as a claim about any specific ticket system.
- **Beat 4:** replication's purpose (copies in different places, for availability and against data loss) is from IBM and Wikipedia. Your reworded sentence ("helps keep it from being lost") keeps IBM's "helps": row 12.
- **Beat 5:** the Wikipedia quote and the "different queries for a record see different values" passage are both on the page as you quote them.
- **Beat 6:** the partition sentence, the consistency definition ("every read receives the most recent write or an error") and the availability definition are on the CAP page as you quote them. "Even if it's a little old" is marked SIMPLIFIED.
- **Beat 8:** all four quotes are in the paper: "a billion reads and millions of writes each second", "only 0.2% of requests involving a write", "explicitly favors availability and per-machine efficiency over strong consistency", "Replication lag is usually less than one second". The narration now says "At the time" and uses the past tense: rows 25 to 28.
- **Beat 9:** the paper says "within a single tier" under normal operation; marked SIMPLIFIED. The narration now credits the paper.
- **The YouTube "301 views" source** is not used and appears nowhere in the script.
- **No app logos or screenshots;** the post and phones are generic drawings. See `SHOTLIST.md`.
- **No years or dates** are in the narration or in any file written for this video.

## Resolved by your edits

- **"always give the most recent answer" (beat 6)** now adds "even if that sometimes means no answer at all": row 19, SIMPLIFIED (the page says "or an error").
- **"stops it being lost" (beat 4)** is now "helps keep it from being lost": row 12, SUPPORTED.
- **Present tense in beat 8** is now "At the time… handled… favoured… caught up": rows 25 to 28, SUPPORTED.
- **"Every app chooses" (beat 10)** is now "I think every app has to choose": row 34, EXEMPT as your view.
- **"why a ticket site can't work that way" (beat 11 prompt)** is now "might need every copy to agree": row 36, EXEMPT as your example. The narration and the on-screen prompt are the same text.
- **Beat 9** now credits the paper ("The paper describes…").

## Still open (yours to decide; none changes `SCRIPT.md`)

1. **"Neither phone is broken" and "The count isn't wrong. It's just catching up." (beats 3 and 10).** Your sources support this as the general explanation for eventually consistent systems. They do not look at your two phones and name no app, and the TAO paper says copies can stay stale longer when something fails. If you want it to stay a claim about the model rather than your phones, the script could say "Neither phone has to be broken" and "The count isn't necessarily wrong. It may just be catching up."
2. **"Big apps" (beat 4).** Plain-language stand-in; no source counts or names big apps. Fine to keep; it is flagged so you know it is yours.
3. **"their system for this" (beat 8).** The paper does not discuss like counts looking different on two devices; a 'like' is only an example of its data. If you want it exact: "described a system for data like this" or just "described their system, called TAO".
4. **Beat 9's picture.** The paper's read-after-write holds "within a single tier" in normal operation. The drawing shows only that normal case and is labelled "Simplified"; say so if you want it labelled differently.
