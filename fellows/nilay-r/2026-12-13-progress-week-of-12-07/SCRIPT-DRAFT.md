# Script draft v2: progress update, week of Dec 7 (Claude's draft, for Nilay to revise)

Edit "On screen" (the card headline; \n = new line) and "Narration" freely. "Visual" says what the card shows (chart / diagram / example).
Sources: fellows/nilay-r/2026-12-13-weekly-report/REPORT.md, 2026-12-07-direction-and-wice-pilot/README.md,
research/wice-handcheck.md (item 12, reviewed by Nilay), research/ragtruth-notes.md (response 16556).
About 400 words, roughly 2 min 15 s.

## B00 cold open
On screen: Week of Dec 7: testing my research direction\nNilay R. · Progress update · Humanitarians AI
Visual: title card. "Week of Dec 7: testing my research direction" / Nilay R. · Progress update · Humanitarians AI / AI-voice disclosure.
Narration: Hi, I am Nilay and this video is about my progress this week: testing whether my research direction holds up, and piloting an alternative.

## B01 context: what the project is
On screen: My project: check each claim against its source
Visual: DIAGRAM. AI answer → split into claims → each claim checked against the cited passage → three verdict boxes: Supported / Contradicted / Not in source.
Narration: Quick context. My project builds a check for AI answers that cite sources. It splits the answer into claims and checks each claim against the passage it cites. Each claim comes out supported, contradicted, or not in the source.

## B02 last week's finding: the gray zone
On screen: Last week: a gray zone in RAGTruth
Visual: CHART (segmented bar, 1,861 of 2,527 = 74% "marked true, not in source") + REAL EXAMPLE box: Q "What is the eurozone crisis in simple terms?" → answer phrase "use the euro as their common currency" highlighted, tag "true, but not in the passages" (RAGTruth response 16556).
Narration: Last week I found a gray zone in RAGTruth, a dataset of labeled hallucinations. About three in four of its subtle unsupported labels are flagged as true, just not in the source. For example, asked to explain the eurozone crisis, one model said these countries use the euro as their common currency. That's true, but none of the passages it was given say so.

## B03 the rule I fixed this week
On screen: This week: the strict rule
Visual: DIAGRAM. The euro phrase → fork: "Strict rule → Not in source" / "Lenient rule → Supported". Below: CHART, a 2,700-unit bar with a thin 49 sliver: "Responses whose outcome changes: 49 of 2,700".
Narration: So what verdict should that get? This week I fixed the rule. Under the strict rule, it counts as not in the source, even though it's true. A lenient rule would let it pass. I also checked how much the choice matters: it changes the outcome for only 49 of 2,700 responses.

## B04 stress-testing the plan
On screen: Stress-testing the plan
Visual: TABLE card. "8 alternatives · 7-criterion rubric · AI reviewers scored, I decided". Rows: Current plan: needs revising · E′ (delete the evidence): shortlisted · D′ (distractor passages): fallback · B (label budgets): alive but thin. Side note: "Detectors trained on these labels → tested on the same labels = circular".
Narration: Then, with AI reviewers critiquing and scoring the options, I stress-tested my plan against eight alternatives on a seven-criterion rubric. The decisions were mine. The detector half of my plan answers itself: detectors trained on RAGTruth learned these spans as hallucinations, so testing them on the same spans just repeats their training. A 2026 preprint already reports a detector result on these spans, though I still need to read it in full myself. Whether the spans are actually true is still open.

## B05 the alternative, with a real example
On screen: The alternative: delete the evidence, change one fact
Visual: DIAGRAM with REAL WiCE EXAMPLE (test00057). Claim: "The Granby Zoo eventually traded Cornelius to the San Diego Zoo in exchange for a giraffe." Article: two supporting sentences shown struck through ("deleted"). Then two claim cards side by side: "San Diego Zoo: true" vs "Toronto Zoo: one fact changed, false". Footer: "The article now supports neither. Only one is true."
Narration: One alternative made the short list. It uses WiCE, short for Wikipedia Citation Entailment: claims from Wikipedia, paired with the web pages they cite. Here's a real claim: the Granby Zoo traded Cornelius, a rhinoceros, to the San Diego Zoo for a giraffe. I delete the two sentences in the article that support it. Then I make a copy with one fact changed, say, a different zoo. Now the article supports neither version, but only one is true. That turns my gray-zone question into a controlled test.

## B06 the pilot numbers
On screen: The WiCE pilot (preliminary)
Visual: CHART, funnel bars: 571 supported claims (train + test) → 420 stand alone (pronoun filter) → 284 lose a fact when the evidence is deleted → 233 tight rule → about 200 estimated usable, with a 95% interval bar 152–221 and a dashed line at the bar of 200. Label: "preliminary: 9 of 25 judgements not yet reviewed by me".
Narration: Starting from 571 supported claims, my filters leave 233 candidates. I committed the sample and the rules before judging anything. From a hand check of 25, the estimate is about 200 usable pairs, with a wide 95 percent interval, from 152 to 221. My bar was 200, so this lands right on it. And it's preliminary: nine of the twenty-five judgements are AI drafts I haven't reviewed yet.

## B07 next + takeaway
On screen: Next steps
Visual: card. "Next: review the last 9 · Time a 10-span audit · Take both pilots to Prof. Brown" + takeaway line "Test a direction with small pilots whose rules are fixed in advance".
Narration: Next, I review those nine and time a ten-span audit of the gray-zone labels. Then both pilots go to Professor Brown, who makes the direction call. The takeaway: before committing to a direction, test it with small pilots whose rules are fixed in advance. Thanks for watching.
