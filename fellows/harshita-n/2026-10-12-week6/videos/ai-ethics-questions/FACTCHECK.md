# FACTCHECK — ai-ethics-questions

Status: **GATE F — PASS.** This reel names one REAL, specific incident (Amazon's
2018 scrapped AI recruiting tool, used in B03 to make the "worst-case fairness"
question concrete) — unlike this toolkit's usual lightweight "no named claims"
pass, that claim was verified via live web search on 2026-10-19, cross-checking
multiple independent sources, before the beat sheet was finalized. Every other
beat (B00-B02, B04-B07) is general, illustrative design-ethics argument — no
other real company, product, or statistic is named or implied anywhere in the
script.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00 | "When you design an AI feature, are you actually making an ethical decision — and do you even notice when you are?" | N/A — framing question, not a factual claim | Rhetorical setup for the reel's argument; asserts nothing checkable | — |
| 2 | B01 | "Every AI feature you design makes an ethical decision, whether you notice it or not... even the ones nobody sat down and decided to make." | N/A — editorial thesis statement | This is the reel's own argument/opinion (a common position in design-ethics and HCI discourse — "defaults are decisions" — but stated here as the reel's claim, not attributed to a study or source), not a factual assertion requiring a citation | — |
| 3 | B02 | "Does this require consent? ... did they agree to it — or accept a default they never read? A forty-page terms update isn't consent." | N/A — general illustrative framing, no named product/company/statistic | Standard, widely-discussed UX/privacy critique (informed-consent vs. "notice and consent" via long unread terms documents is a well-established critique in privacy/UX literature); no specific claim about any named company's terms length or practice is made — "forty-page" is illustrative, not a cited figure | — |
| 4 | B03 | "In twenty eighteen, Amazon scrapped an AI recruiting tool after discovering it had taught itself to penalize resumes that included the word 'women's' — because it had learned from a decade of resumes submitted mostly by men. The average accuracy looked fine. The worst-case outcome didn't." | ✓ PASS — verified real incident | Confirmed via live web search 2026-10-19 against multiple independent sources (originally broken by Reuters, Oct 10, 2018; corroborated by CNBC, MIT Technology Review, Euronews, Built In, and the AI Incident Database, Incident #37). Amazon built an experimental resume-scoring tool (built 2014, in use/tested through ~2017) trained on roughly 10 years of resumes submitted to the company, which were disproportionately from men given tech's gender skew. The system taught itself to downgrade resumes containing the word "women's" (e.g. "women's chess club captain") and penalized graduates of two all-women's colleges. Amazon's engineers tried to fix specific instances of bias but concluded they could not guarantee the model wouldn't find other, more subtle proxies for gender, and scrapped the project; the company has stated recruiters never relied on it as the sole factor in hiring decisions. The spoken line's framing — that it "learned from a decade of resumes submitted mostly by men" and "taught itself to penalize" the word "women's" — matches the reporting precisely. "The average accuracy looked fine, the worst-case outcome didn't" is the reel's own editorial gloss on the well-documented fact pattern (the tool worked well enough in aggregate to be deployed internally for evaluation before the specific harm surfaced), not a separate statistic requiring its own citation | None needed. If ever revised to add a specific number (e.g. "60% of the training resumes," a specific count of affected candidates), that detail is NOT in the sourced reporting and should either be omitted or newly verified — the sources confirm the mechanism and the "women's" penalization, not a precise bias magnitude |
| 5 | B04 | "There's a real line between a helpful nudge and exploiting a genuine psychological weak point. AI makes that line easier to cross... A reminder that helps you remember a medication is a nudge. A notification engineered to trigger anxiety... is something else entirely." | N/A — general illustrative contrast, no named product | Restates a well-established distinction in behavioral-design/dark-patterns discourse (nudge vs. manipulation, turning on perceived respect for autonomy); both examples (medication reminder, anxiety-triggering notification) are generic/illustrative, not attributed to any specific named app or company | — |
| 6 | B05 | "Who's accountable when it's wrong? ... If the answer is nobody — that's the problem. That's a design gap, not just a legal one." | N/A — rhetorical/editorial framing | Restates the reel's own argument; no specific statistic, study, or named incident is claimed | — |
| 7 | B06 | "These questions have no single right answer. But not asking them is itself a decision — and usually the wrong one..." | N/A — rhetorical synthesis / tagline | Restates the reel's own thesis; introduces no new factual content | — |
| 8 | B07 | "The ethics questions every AI product designer should ask. I'm Harshita Nimbal." | N/A — title restate | No factual content | — |

## Open items blocking Gate F sign-off

None. The one real-incident claim actually spoken on screen (row 4, B03) is
backed by multiple independent, current, citable sources below; every other
row is editorial/illustrative framing that makes no checkable factual
assertion about a real, named entity.

## Sources

- [Reuters (as reported via CNBC) — "Amazon scraps a secret A.I. recruiting tool that showed bias against women"](https://www.cnbc.com/2018/10/10/amazon-scraps-a-secret-ai-recruiting-tool-that-showed-bias-against-women.html) — carries the original Reuters (Jeffrey Dastin) reporting; primary source for the tool's build timeline, the 10-year male-skewed training set, and the "women's" penalization
- [MIT Technology Review — "Amazon ditched AI recruitment software because it was biased against women"](https://www.technologyreview.com/2018/10/10/139858/amazon-ditched-ai-recruitment-software-because-it-was-biased-against-women/) — independent corroboration, same core facts
- [Euronews — "Amazon scraps secret AI recruiting tool that showed bias against women"](https://www.euronews.com/2018/10/10/amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women) — independent corroboration
- [Built In — "Amazon abandons AI hiring tool exposed for gender bias"](https://builtin.com/artificial-intelligence/amazon-abandons-ai-hiring-tool-exposed-gender-bias) — independent corroboration, additional context on the all-women's-college penalty
- [AI Incident Database — Incident 37: "Amazon's Experimental Hiring Tool Allegedly Displayed Gender Bias in Candidate Rankings"](https://incidentdatabase.ai/cite/37/) — structured incident record aggregating 34 reports on this case; confirms the training-data mechanism, the "women's" penalization, and that Amazon has stated recruiters never relied on the tool as the sole hiring factor

## Editorial framing (labeled, no verification needed)

No company, product, or named individual other than Amazon's 2018 recruiting
tool (row 4) appears anywhere in this script. All other examples — the
location-history consent scenario (B02), the medication reminder and
anxiety-triggering notification (B04) — are explicitly generic/illustrative,
consistent with the brief's instruction to keep examples generic unless a
real, citable one fits cleanly. No verbatim quotes are used from any source;
the Amazon incident is paraphrased and attributed by year and company, not
quoted.
