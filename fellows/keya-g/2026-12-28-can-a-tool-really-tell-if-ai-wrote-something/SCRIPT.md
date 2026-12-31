# Can a Tool Really Tell If AI Wrote Something? — Script

**Fellow:** Keya G. · **Week 12** · **Voice:** Kokoro `af_bella` · **Pronounce:** Keya = kˈeɪjɛə ("Kay-yeah"); TOEFL = "TOE-ful"; check "OpenAI", "ChatGPT", "perplexity" and "85.6 percent" by ear

Story plan, topic, research, test and decisions: Keya. Example script drafted with Claude from Keya's story plan and reading notes; Keya approved and edited it.
Visuals: simple illustrative graphics only (a text box, a detector gauge with a percentage, a sentence with each next word being guessed, two essay cards, a "no longer available" note). No company logos, no screenshots of real detector websites, and no real student essays.

## 1. Intro
Hi, I am Keya, and this video is about whether a tool can really tell if AI wrote something. The voice you're hearing is an AI voice reading my script.

## 2. Hook
I wrote one sentence about spring myself: "Spring is a beautiful season which succeeds winter and precedes summer." I pasted it into a free online AI detector, and it said 85 percent AI. Then I pasted a paragraph that AI wrote entirely. It scored 85.6 percent. Almost the same. So can a tool really tell?
`[Keya's test]`

## 3. Overview
On screen, typed then corrected: "A detector can tell who wrote it." → "A detector guesses from the words."

A detector can't see who wrote something. It can only look at the words. I wanted to know what that score really means. Let's see how it guesses, and where it goes wrong.

## 4. How detectors guess
Many detectors look at something called perplexity: how surprising the word choices are. They try to predict each next word. For example, after 'Spring is a beautiful', the word 'season' is easy to guess. If the words are easy to predict, the text looks more like AI.

## 5. OpenAI's own detector
Even OpenAI, the company behind ChatGPT, built a detector. In its own tests on a challenge set of English texts, it correctly flagged only 26 percent of AI-written text as likely AI, and it wrongly labelled human writing as AI 9 percent of the time.

## 6. Then it was gone
Then OpenAI took it down. Its note says the detector is no longer available due to its low rate of accuracy.

## 7. Short text is harder
OpenAI also said its detector was very unreliable on short texts, under 1,000 characters. My spring sentence was just 11 words.

## 8. The Stanford study
A Stanford study tested seven widely used detectors. More than half of 91 essays written by non-native English speakers for the TOEFL English test were flagged as AI-generated. But essays by US 8th graders were classified almost perfectly.

## 9. Change the words, change the score
Then the researchers changed only the words. When ChatGPT made the TOEFL essays' word choices richer, far fewer were flagged. When it made the 8th-grade essays' words simpler, far more were flagged. The essays started the same. Only the words changed.

## 10. Verdict
So can a tool really tell if AI wrote something? Not reliably. A detector can't see who wrote the words. Many only measure how predictable they are. That may be why my own sentence and an AI paragraph got almost the same score.

## 11. Your turn
Your turn. Paste this into Claude: Explain in simple steps how AI detectors guess whether text was written by AI, and why they can get it wrong. Then check: does its answer explain why predictable words can fool a detector? And if you write something yourself, keep your drafts and version history, so you can show your work if a detector ever flags it.

Prompt shown on screen: "Explain in simple steps how AI detectors guess whether text was written by AI and why they can get it wrong."

## 12. Outro
Can a Tool Really Tell If AI Wrote Something? Built with Claude, for Humanitarians AI.

## Notes for the fact check
- Keya's rule: nothing goes in that isn't checked against these sources. Flag anything unsupported, and don't add claims or sources without asking.
- Beat 2 is Keya's own test, on one free online detector: her own 11-word sentence (the one quoted) showed "85% AI possibility"; a paragraph written entirely by AI showed "85.6%". Do not name the website or any other detector it lists, and do not use the website's own accuracy claims. The video does not claim how that website's detector works.
- Beat 3 is Keya's framing, built from Beats 4 and 10.
- Beat 4: Stanford study (Patterns version): "Most GPT detectors use text perplexity to detect AI-generated text"; press release quoting James Zou: detectors work "by evaluating text perplexity, which is how surprising the word choice is in an essay". Narration says "many", not "all" or "most".
- Beat 5: OpenAI, "New AI classifier for indicating AI-written text": "In our evaluations on a 'challenge set' of English texts, our classifier correctly identifies 26% of AI-written text (true positives) as 'likely AI-written,' while incorrectly labeling human-written text as AI-written 9% of the time (false positives)."
- Beat 6: same OpenAI page, note at the top: "the AI classifier is no longer available due to its low rate of accuracy."
- Beat 7: same OpenAI page, Limitations: "The classifier is very unreliable on short texts (below 1,000 characters). Even longer texts are sometimes incorrectly labeled by the classifier." The line about this applies to OpenAI's classifier; the link to Keya's sentence is her own observation, not a claim about the website she used.
- Beat 8: Liang et al., "GPT detectors are biased against non-native English writers", Figure 1: seven widely-used GPT detectors; "More than half of the non-native-authored TOEFL ... essays are incorrectly classified as 'AI-generated,' while detectors exhibit near-perfect accuracy for US 8-th grade essays."
- Beat 9: same paper, Figure 1(c): enhancing word choices in TOEFL essays "significantly reduces misclassification"; simplifying word choices in US 8th-grade essays "significantly increases misclassification". "Far fewer / far more" stands in for "significantly" — mark SIMPLIFIED if needed.
- Beat 10 is Keya's verdict. "Not reliably": OpenAI, "it is impossible to reliably detect all AI-written text". "Many only measure how predictable they are" is SIMPLIFIED from Beat 4 (perplexity-based detectors).
- Beat 11: Keya's advice. Claude's answer to the prompt is not checked here.

## Sources
- OpenAI, "New AI classifier for indicating AI-written text" — https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text
- Liang, Yuksekgonul, Mao, Wu and Zou (Stanford), "GPT detectors are biased against non-native English writers" — https://arxiv.org/abs/2304.02819 (published in Patterns: https://pmc.ncbi.nlm.nih.gov/articles/PMC10382961/)
- Cell Press news release, "GPT detectors can be biased against non-native English writers" — https://www.eurekalert.org/news-releases/994660
