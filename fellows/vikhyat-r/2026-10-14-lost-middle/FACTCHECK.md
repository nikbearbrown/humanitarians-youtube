# FACTCHECK.md — hai-lost-middle

Every claim that reaches the screen or the narration. Verified 2026-10-13 against the
sources linked, fetched that day.

Verdicts: **SUPPORTED (primary)** · **SUPPORTED (inference)** — follows directly from a
primary figure · **AUTHOR'S FRAMING / REASONING**.

Primary source throughout: [Liu et al., *Lost in the Middle: How Language Models Use Long
Contexts*, arXiv 2307.03172](https://arxiv.org/abs/2307.03172) (v3, Nov 2023; accepted to
TACL). Tables are read from the paper's appendix ([HTML](https://ar5iv.labs.arxiv.org/html/2307.03172)).

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | Where the answer sits in a long input can decide whether the model gets it right | SUPPORTED (primary) | Abstract: performance "is often highest when relevant information occurs at the beginning or end of the input context, and significantly degrades" in the middle |
| B01 | A study published in 2023 | SUPPORTED (primary) | arXiv v1 6 July 2023; accepted to TACL (comment field) |
| B01 | Models got a question and twenty documents; only one held the answer; the rest were distractors | SUPPORTED (primary) | §2.1: "exactly one of the documents contains the answer … and k − 1 'distractor' documents do not"; 10, 20 and 30 documents tested. The reel uses the 20-document setting |
| B01 | Distractors were on topic, but no help | SUPPORTED (primary) | §2.1: distractors are passages retrieved as relevant to the question that do not contain the answer |
| B02 | They moved the one document — first, fifth, tenth, fifteenth, last — with the same question and documents | SUPPORTED (primary) | §2.1: the position of the answer document is varied; Table 6 reports indices 0, 4, 9, 14, 19 (positions 1, 5, 10, 15, 20) |
| B03 | GPT-3.5-Turbo: answer first, right about three times in four | SUPPORTED (primary) | Table 6: 75.8% at index 0 |
| B03 | Moved to the middle: just over half | SUPPORTED (primary) | Table 6: 53.8% at index 9 |
| B04 | The five points: 75.8, 57.2, 53.8, 55.4, 63.2 | SUPPORTED (primary) | Table 6, GPT-3.5-Turbo row. The line between points is drawn for reading, not measured between them |
| B04 | The curve makes a U: strongest at the start, better at the end, a sag in the middle | SUPPORTED (primary) | Abstract and Fig. 1 ("U-shaped performance curve") |
| B05 | With no documents, from memory alone, the same model scored 56 percent | SUPPORTED (primary) | Table 1: closed-book 56.1% |
| B05 | With the answer in the middle it did worse than that | SUPPORTED (primary) | §1: middle performance "is lower than its performance when predicting without any documents"; 53.8% < 56.1% |
| B06 | Claude, MPT and LongChat dipped in the middle too | SUPPORTED (primary) | Table 6: Claude-1.3 59.9 → 55.9 / 56.8 → 60.1; MPT-30B-Instruct 53.7 → 51.8 → 56.3; LongChat-13B (16K) 68.6 → 52.5 → 55.0. Claude's dip is the shallowest; LongChat's is mostly a drop after the first position |
| B06 | Versions built for longer inputs did no better than the originals | SUPPORTED (primary) | §2.3: "extended-context models are not necessarily better than their non-extended counterparts". Table 6: GPT-3.5-Turbo (16K) 75.7 / 57.3 / 54.1 / 55.4 / 63.1; Claude-1.3 (100K) 59.8 / 55.9 / 57.0 / 57.4 / 60.0 |
| B06 | Mini charts share one scale (50–78%) | AUTHOR'S CHOICE | Same scale for all four so the dips are comparable |
| B07 | The authors point to the human parallel: people recall the first and last items of a list best | SUPPORTED (primary) | Liu et al. relate the U-curve to the serial-position effect, "humans tend to best remember the first and last elements of the list", citing Murdock (1962) and Ebbinghaus (1913) |
| B07 | Psychologists call it the serial position effect | SUPPORTED (primary) | Murdock, B. B. (1962), "The serial position effect of free recall", *J. Exp. Psychol.* 64(5):482 |
| B07 | The nine-word list on screen | ILLUSTRATION | Not data; a stand-in list |
| B08 | Long prompts are ordinary: search results, a contract, notes | AUTHOR'S FRAMING | Examples of long inputs |
| B08 | The model takes it all in, but doesn't use it all equally well | SUPPORTED (primary) | Abstract: models "do not robustly make use of information in long input contexts". The shaded bar is an illustration of the U, not measured values |
| B09 | Asking the question before the documents as well as after made a lookup task nearly perfect | SUPPORTED (primary) | §4.2, query-aware contextualization: "dramatically improves performance on the key-value retrieval task", near-perfect at 75, 140 and 300 pairs |
| B09 | On the harder questions it helped much less | SUPPORTED (primary) | Same section: it "minimally affects" the multi-document QA trends |
| B10 | Put the important part at the start or the end; say what you're asking up front | SUPPORTED (inference) | From the U-curve (B04) and query-aware contextualization (B09) |
| B10 | The study tested models from 2023 | SUPPORTED (primary) | Models listed in §2.2 (GPT-3.5-Turbo, Claude-1.3, MPT-30B-Instruct, LongChat-13B), all 2023 versions |
| B10 | Newer ones may dip less | AUTHOR'S FRAMING | Hedged on purpose; no claim about any newer model is made |

## Cut, and why

- **Exact numbers for newer models.** I did not find a primary source re-running this test on
  current models in the same setting, so the reel does not claim the effect has shrunk or stayed.
- **"Accuracy" for the lookup task in B09.** The paper reports near-perfect performance; I show
  it as "nearly perfect" rather than inventing a percentage.
- **The 30-document setting** (GPT-3.5-Turbo 16K falls to 50.5% at position 10). True, but a second
  chart would repeat the same point.
