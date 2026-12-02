# FACTCHECK.md — hai-copies-of-copies

Every claim that reaches the screen or the narration. Verified 2026-11-10 against the PDF of the
source, fetched that day and read as text (`pdftotext -layout`); quotes below are from it. The
arXiv version (v3, 14 Apr 2024) was read alongside for wording only; every location below is the
Nature version.

Verdicts: **SUPPORTED (primary)** · **ARITHMETIC** · **AUTHOR'S FRAMING / ILLUSTRATION**.

Primary source: [Shumailov, Shumaylov, Zhao, Papernot, Anderson & Gal, *AI models collapse when
trained on recursively generated data*, Nature 631, 755–759 (2024)](https://doi.org/10.1038/s41586-024-07566-y)
(published online 24 July 2024; open access). Earlier version: [*The Curse of Recursion: Training on
Generated Data Makes Models Forget*, arXiv 2305.17493](https://arxiv.org/abs/2305.17493) (first
posted May 2023). Oxford, Cambridge, Imperial College London, Toronto / Vector Institute, Edinburgh.

The language experiment is fine-tuning a small model (OPT-125m) for nine generations, five runs
each. The reel reports what that experiment showed, not how today's large models behave.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | AI may soon write much of the text online; in 2024 a paper in Nature asked what happens when new models train on it | SUPPORTED (primary) | Abstract (p. 755): "Here we consider what may happen to GPT-{n} once LLMs contribute much of the text found online." Published online 24 July 2024, Nature 631 |
| B01 | A chain: model 0 learns from human data, its output trains the next, generation after generation | SUPPORTED (primary) | Fig. 1a caption (p. 756): "data are assumed to be human-curated and start off clean; then model 0 is trained and data are sampled from it"; p. 756 caption b,c: "model 1 was trained on the data produced by model 0, model 2 was trained on data produced by model 1 and so on" |
| B02 | Each copy is a little off; rare things are sampled less often, so the tails start to disappear | SUPPORTED (primary) | p. 757: "At first, the tails (low-probability events) begin to disappear as a result of the low probability of sampling them and, over time, support of the distribution shrinks." "A little off" = statistical approximation error (p. 755) — our gloss |
| B02 | The curves on screen | ILLUSTRATION | Labelled "illustrative"; drawn after the idea in Fig. 1a ("Tails shrink over time"), not from data |
| B03 | "Early model collapse": losing the rare cases first | SUPPORTED (primary) | Definition 2.1 (p. 755): "In early model collapse, the model begins losing information about the tails of the distribution" |
| B03 | According to the authors, rare cases are often relevant to marginalized groups | SUPPORTED (primary) | Discussion (p. 759): "Preserving the ability of LLMs to model low-probability events is essential to the fairness of their predictions: such events are often relevant to marginalized groups." |
| B04 | "Late model collapse": output converges on something with little resemblance to the original and far less variety | SUPPORTED (primary) | Definition 2.1 (p. 755): "in late model collapse, the model converges to a distribution that carries little resemblance to the original one, often with substantially reduced variance." Theorem 3.1 (p. 757): "collapses to be zero variance as the number of generations increases" |
| B05 | They fine-tuned a small Meta model on a standard text dataset; each generation learned from the previous one's text | SUPPORTED (primary) | p. 757: "We fine-tune the OPT-125m causal language model made available by Meta through Hugging Face"; p. 758: "We fine-tune it on the wikitext2 dataset"; "Each experiment is run five times". "Small" is our word (125m vs. the "moderately large" models they chose not to train, p. 757) |
| B06 | Scored with perplexity on real text; higher is worse | SUPPORTED (primary) / FRAMING | Fig. 1 (p. 756): "Performance of OPT-125m models of different generations evaluated using the original wikitext2 test dataset"; "models trained on generated data are able to learn some of the original task, but with errors, as seen from the increase in perplexity" |
| B06 | The first model scored 34 | SUPPORTED (primary) | p. 758: "The original model fine-tuned with real wikitext2 data obtains 34 mean perplexity, from the zero-shot baseline of 115" |
| B06 | Trained only on generated text, "losing some performance, from 20 to 28 perplexity points" (quoted, not paraphrased) | SUPPORTED (primary) | p. 758, "Five epochs, no original training data": "training with generated data allows us to adapt to the underlying task, losing some performance, from 20 to 28 perplexity points." The sentence can be read two ways, so the narration repeats the paper's wording instead of choosing one. The likely reading (a loss of 20–28 points) is consistent with Fig. 1b (y-axis 35–60 against the 34 baseline) |
| B07 | The example input is about parish church towers; Gen 0 still writes about architecture; by Gen 9 it lists black-, white-, blue- and red-tailed jackrabbits | SUPPORTED (primary) | Example 1 (p. 758). Input: "…leading architects designed the parish church towers based on early examples of Perpendicular." Gen 0: "Revival architecture such as St. John's Cathedral in London." Gen 9: "architecture. In addition to being home to some of the world's largest populations of black @-@ tailed jackrabbits, white @-@ tailed jackrabbits, blue @-@ tailed jackrabbits, red @-@ tailed jackrabbits, yellow @-." On screen the "@-@" tokenizer marks are shown as hyphens |
| B08 | Three errors compound over generations: too few samples, models that can't represent everything, imperfect training | SUPPORTED (primary) | p. 755: "three specific sources of error compounding over generations": "Statistical approximation error… owing to the number of samples being finite"; "Functional expressivity error… owing to limited function approximator expressiveness"; "Functional approximation error… arising primarily from the limitations of learning procedures" |
| B09 | Keeping a tenth of the original data in every round meant only a slight drop | SUPPORTED (primary) | p. 758, "Ten epochs, 10% of original training data preserved": "with every new generation of training, a random 10% of the original data points is sampled… preservation of the original data allows for better model fine-tuning and leads to only minor degradation of performance." |
| B09 | Both setups still got worse | SUPPORTED (primary) | p. 758: "Both training regimes lead to degraded performance in our models" |
| B10 | According to the authors, genuine human data will grow in value | SUPPORTED (primary) | Abstract (p. 755): "the value of data collected about genuine human interactions with systems will be increasingly valuable in the presence of LLM-generated content in data crawled from the Internet." |
| B10 | So will knowing where text came from | SUPPORTED (primary) | Discussion (p. 759): "The need to distinguish data generated by LLMs from other data raises questions about the provenance of content that is crawled from the Internet: it is unclear how content generated by LLMs can be tracked at scale." |
| B10 | "A copy of a copy loses the rare details first" | AUTHOR'S FRAMING | Summary of B02–B03 |
| — | Chain diagram, bell curves, provenance tag | ILLUSTRATION | Shapes |

## Cut, and why

- **"AI already writes most of the internet."** The paper frames it as a possibility ("once LLMs
  contribute much of the text"); it measures no share of online text.
- **"This will happen to ChatGPT / today's models."** The experiment is OPT-125m, fine-tuned, nine
  generations; the authors say they could replicate it with larger models but chose not to (p. 757).
  The reel stays with what was run.
- **Perplexity "doubling" with a repetition penalty.** Real (p. 758, "Ablation: Repetitions"), but it
  needs the repetition-penalty setup explained; one perplexity number is enough.
- **Fig. 1b's longer tail of odd samples.** The paper also finds later generations produce
  "samples that would never be produced by the original model" (p. 756). True and interesting, but
  it sits awkwardly beside "tails disappear" in 100 seconds without the histogram.
- **"First mover advantage", click farms, Google and DuckDuckGo.** Discussion material (pp. 758–759);
  beyond the mechanism.
- **VAE and Gaussian-mixture experiments.** In the Supplementary Materials, not the main text read.
- **The "model dementia" name.** The arXiv footnote says it was dropped after feedback; not needed.
- **The arXiv year (2023).** The reel says 2024 — the Nature publication — and the outro cites Nature.
