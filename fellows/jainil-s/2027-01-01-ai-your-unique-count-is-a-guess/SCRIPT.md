# SCRIPT — Your Unique Count Is A Guess

Week ending 2027-01-01 · `ai-` track · first of three explainers.

Narration as delivered. Kokoro `am_onyx`; measured durations are the master clock.

**Total 2:54.5** across 8 beats. Master 16:9 3840×2160. The Short carries no
endcard and runs the same length.

---

### B00 — ASK · 19.88s

*ClaudeComposerAsk*

> Goddag. This is Jainil. Daily actives were fifty thousand yesterday and fifty thousand five hundred today, so that is one percent growth, and somebody is about to put it in a deck. The problem is not the arithmetic. It is that neither of those numbers is a count. Today: why your warehouse quietly estimates distinct users, why the error never washes out, and why the growth number on top of it is noise.

### B01 — BLUF · 14.27s (+0.8s lead silence)

*BrutalistHesitantWriter*

> Your unique-user count is an estimate. Above a few thousand rows, most warehouses stop counting and start approximating, because an exact answer means holding every distinct value in memory at once. Nobody tells the analyst, and the query looks the same.

### B02 — SETUP · 20.03s

*ClaudeBarChart*

> And in fairness, the estimate is good. A thousand distinct users comes back essentially exact. Ten thousand is off by eight tenths of a percent. A hundred thousand, seven tenths. A million, half a percent. Every one of those is under one percent, which for most reporting is completely acceptable. If the story ended here there would be no video. It does not end here, because of what kind of wrong it is.

### B03 — BODY · 29.82s

*CardSet*

> Here is one day. Two hundred and fifty thousand real distinct users, and the warehouse returns two hundred and forty-six thousand, six hundred and sixty-nine. Off by three and a third thousand, which is one and a third percent. Now run the query again. You get the same number. Run it five times, you get it five times, because the estimate is a deterministic function of the data — the same rows always hash the same way. It is not a noisy reading that averages out. It is one fixed wrong answer that you will get for as long as that day exists.

### B04 — BODY · 34.58s

*DistributionShape*

> Which brings us to the number people actually report. Growth. Take two days, each estimated with that sub-one-percent error, and subtract them. The errors do not cancel, because the two days are different sets of users and get different errors. So here is a true one percent increase, measured two hundred and forty times. On average it reads as nine tenths of a percent, which looks fine. But the spread runs from minus one percent to plus three and a half. Thirteen point eight percent of the time, a day that genuinely grew is reported as a decline. Your error bar on the level was under one percent. Your error bar on the change is the same size as the change.

### B05 — LAND · 29.26s

*StageRail*

> So, three things. First, find out whether your engine is approximating, because most of them do it by default and none of them mention it in the result. Second, if the slice is small enough, ask for the exact count — sixteen kilobytes of registers against eight megabytes of keys is a trade worth making at scale, and a terrible one on a thousand rows. And third, stop reporting small differences computed from two estimates. The level is trustworthy. The change between two levels is not, and that is the number that goes in the deck.

### B06 — HANDOFF · 22.21s

*ClaudeComposerAsk*

> Your turn. Paste this into Claude. Find the query behind your active-user number and work out whether it is an exact count or an approximate one — check your engine's documentation for the default, because it is usually approximate and usually unmentioned. Then run it twice against the same frozen day. If the two answers match, that tells you it is deterministic, which is exactly the property that stops the error averaging out. It does not tell you it is right.

### B07 — OUTRO · 3.65s

*HaiTitleOutro*

> Your unique count is a guess. This is Jainil. Subscribe.
