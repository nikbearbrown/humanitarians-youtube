# Script draft v2: What are hallucinations? (Claude's draft, for Nilay to revise)

Edit "On screen" (the card headline; \n = new line) and "Narration" freely. "Visual" says what the card shows (chart / diagram / example).
Sources: Maynez, Narayan, Bohnet, McDonald, "On Faithfulness and Factuality in Abstractive Summarization", ACL 2020 (arXiv 2005.00661), read in full text 2026-12-13 (Sec. 2.1, 2.2, 5.2, 5.3, Table 2, Fig. 1); RAGTruth response 16556 and the 74% count (research/ragtruth-notes.md).
Scope: Maynez's numbers are from one-sentence BBC news summaries (XSum, 500 articles) and 2020-era models. The narration ties them to "the study" and the chart footnote says so.
About 430 words, roughly 2 min 30 s.

## B00 cold open
On screen: What are hallucinations, and can one be true?\nNilay R. · AI explainer · Humanitarians AI
Visual: title card. "What are hallucinations, and can one be true?" / Nilay R. · AI explainer · Humanitarians AI / AI-voice disclosure.
Narration: Hi, I am Nilay and this video is about what hallucinations are in AI-written text, and why some of them turn out to be true.

## B01 definition
On screen: Hallucination: output the source doesn't support
Visual: DIAGRAM. Source document → AI model → output; one phrase in the output highlighted, with a note: "not supported by the source = hallucination". Credit: Maynez et al., ACL 2020.
Narration: In my last video, RAG answers still made things up. Researchers call that a hallucination. A 2020 Google Research study of AI-written news summaries gives a simple definition: any part of the output that the input document doesn't support.

## B02 two kinds
On screen: Two kinds of hallucination
Visual: DIAGRAM, two columns. Intrinsic: "Misuses what's in the source". Source "The talk is on Monday; the workshop is on Tuesday." → output "The talk is on Tuesday." Extrinsic: "Adds what the source never says". Same source → output "The talk is on Monday, and it's free."
Narration: They split hallucinations into two kinds. Intrinsic ones take information that is in the source and get it wrong, like attaching a date to the wrong event. Extrinsic ones add information you can't infer from the source at all.

## B03 a made-up example
On screen: Illustrative example
Visual: EXAMPLE card ("Illustrative example"). Passage: "The library opened in 1998, after a fire in 1989 destroyed the old one. It holds 40,000 books." Answer: "The library opened in 1989, holds 40,000 books, and is the largest in the city." Three phrases tinted → Supported / Intrinsic / Extrinsic.
Narration: Here's a made-up example. The passage says a library opened in 1998, after a fire in 1989, and holds forty thousand books. The answer says it opened in 1989, holds forty thousand books, and is the largest in the city. The book count is supported. 1989 is in the source, but attached to the wrong event, so it's intrinsic. Largest in the city isn't in the source at all, so it's extrinsic.

## B04 which kind is more common
On screen: Extrinsic hallucinations are far more common
Visual: CHART, grouped bars from Maynez Table 2: % of summaries with an intrinsic vs extrinsic hallucination, for four models (PTGen 19.9 / 63.3, TConvS2S 17.7 / 71.5, TranS2S 19.1 / 68.1, BertS2S 16.9 / 64.1) and human-written (7.4 / 73.1). Footnote: "One-sentence BBC summaries (XSum), Maynez et al. 2020, Table 2".
Narration: Which kind is more common? In their study, extrinsic, by far. Depending on the model, 63 to 72 percent of summaries had an extrinsic hallucination, against 17 to 20 percent with an intrinsic one. Even the summaries written by journalists added outside information in 73 percent of cases.

## B05 the twist: some are true
On screen: Some hallucinations are true
Visual: REAL EXAMPLE from the paper (Fig. 1): article about a London mayoral election; model summary says "2016" (highlighted) → "not in the article, but correct". Side stat: "Over 90% of extrinsic hallucinations were wrong (Maynez et al.)".
Narration: Here's the twist: extrinsic content can be true. In one of the study's examples, a model said a London mayoral election was in 2016. The article never said so, but it was right. Journalists often add context like this. Still, the authors found that over 90 percent of extrinsic hallucinations were wrong.

## B06 the same thing in RAG
On screen: The same thing happens in RAG
Visual: REAL EXAMPLE (RAGTruth response 16556): Q "What is the eurozone crisis in simple terms?" → answer phrase "use the euro as their common currency" highlighted → "true, but not in the passages". Below: CHART, segmented bar 1,861 of 2,527 = 74% "marked true, not in source".
Narration: The same thing shows up in RAG. Asked to explain the eurozone crisis, one model said these countries use the euro as their common currency. True, but none of the passages it was given say so. In RAGTruth, about three in four of the subtle unsupported labels are like this: marked true by the annotators, but not in the source.

## B07 strict vs lenient
On screen: Is a true addition a hallucination?
Visual: DIAGRAM. "A true claim the source doesn't give" → fork: "Strict rule: hallucination" / "Lenient rule: fine". Quote line: "no consensus in the research community" (Maynez et al.).
Narration: So is a true addition a hallucination? The paper says the field has no consensus. A strict rule says yes, because the source doesn't support it. A lenient rule lets it through, because it's true. Which rule a checker uses changes what it calls a hallucination.

## B08 takeaway
On screen: Two questions, not one
Visual: DIAGRAM, two checkboxes: "Does the source say it?" and "Is it true?", with a 2x2 mini-grid showing a claim can pass one and fail the other.
Narration: So when you check an AI answer against its sources, ask two separate questions. Does the source say this? And is it true? A claim can pass one and fail the other. Thanks for watching.
