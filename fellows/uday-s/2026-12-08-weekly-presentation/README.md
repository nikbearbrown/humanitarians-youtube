# Weekly presentation — 2026-12-08

**Project:** Mycroft  
**Project Manager:** Durga Sai Tanmay Sangam  
**Fellow:** Uday S. ([@Udaydsmls](https://github.com/Udaydsmls))  
**Reporting period:** 5 – 8 Dec 2026

- **Deck:** [slides.html](slides.html) (arrow keys, space or click to move; prints one slide per page)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Week of 5 – 8 Dec

- **Mycroft: started the Retail Investor Anxiety Index recipe, with a frozen sample corpus and step 1.**
  Commit [`2aa82a3`](https://github.com/Udaydsmls/mycroft/commit/2aa82a394e6537c7573cee3f3776a1d937dcd29a)
  on branch `feat/retail-anxiety-index-week1`. Nobody had started this recipe before.
  - **Measured the original first.** I ran the original n8n workflow's own code nodes, unchanged, over
    invented data. That recorded what the original actually does, instead of assuming it.
  - **The headline index can't tell a measurement from a missing file.** The Signal Aggregator
    returns 50 when there are no scored posts, and also 50 for an empty subreddit. If every source
    fails, the headline index is still 50.
  - **The two corpora show the same thing.** The clean set has 24 invented posts, 8 per subreddit,
    and scores 50 (a real average, 50.08). The defective set has one truncated source file and 5
    dropped posts, so only 10 posts get through. It also scores 50.
  - **The original drops posts without reporting them.** Node 1A drops 3 posts and node 1B drops 2.
    A score of `1.2k` becomes null, and `YOLO` and `WSB` are extracted as stock tickers.
  - **Defects were written down before the code.** There are 15 planted defects (D01–D15), and each
    one names the step and output field that must catch it: 5 at step 3, 8 at step 4 and 2 at step 5.
  - **Testing.** The self-test passes 30/30 and leaves the repository untouched. A mutation check
    catches 3 of 3 planted bugs, each with the check meant to catch it.
  - **Corrections to my own commit message.** The 6 deliberate breaks produce 7 assertions, because
    break 5 is tested two ways. The "82 recipes nobody had begun" figure could only be bounded: 91
    recipes have none of their declared step scripts on disk.
  - Frictional log: [`../frictional-logs/2026-12-08-retail-anxiety-week1.md`](../frictional-logs/2026-12-08-retail-anxiety-week1.md)
- **Progress video, Mycroft episode 16: *Fifty Either Way*.**
  [2026-12-08-mycroft-weekly-fifty-either-way/](../2026-12-08-mycroft-weekly-fifty-either-way/).
  12 beats, ~3:52 (231.74 s measured), voiced by Onyx. This is a build episode rather than a
  defect hunt.
- **STEM/AI video: *A Label Is Not A Fix*** (AI in on-call incident response).
  [2026-12-08-a-label-is-not-a-fix/](../2026-12-08-a-label-is-not-a-fix/).
  11 beats, ~4:17 (257.13 s measured).
  - RCACopilot's 0.766 is a micro F1 for predicting the root-cause category of 653 incidents.
    24.96% of those incidents (163) had a category never seen before.
  - In the second Microsoft study, the best configurations named the root cause correctly 39% of the
    time, judged by hand on 97 predictions.
  - Hallucination fell from 40% with the retrieval baseline to 4% with the agent. 66% of the agent's
    wrong answers were it saying it didn't have enough information.
- **Pull request for this work:** [nikbearbrown/humanitarians-youtube#554](https://github.com/nikbearbrown/humanitarians-youtube/pull/554)

## Open items

- Steps 2–6 of the Retail Investor Anxiety Index are not built. Steps 3, 4 and 5 already have defects
  they must catch (5, 8 and 2).
- The port needs a way to report "no data" instead of 50. A parity check on the headline index alone
  would pass a port that just returned the default.
- The recipe still has `[TODO: DEV]` markers. Closing them will mean editing the recipe text.
- The "82 unclaimed recipes" count hasn't been reproduced exactly.

## Video masters

- [Google Drive: this week's rendered videos](https://drive.google.com/drive/folders/1ezzal9Q8IIRWQPdr5b5E-uAK3ClYjpXd)
