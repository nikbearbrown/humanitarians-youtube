# FACTCHECK — Five Papers, One Lesson (Boopesh M.)

- **Week covered:** 6–12 Dec 2026
- **Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

Checked 2026-12-07; re-checked 2026-12-13 after the folder was renamed from
`2026-12-07-five-papers-one-lesson/` (one on-screen note added in B20; one clause of B60 changed and re-voiced because it was no longer true
for the week covered; all other narration unchanged).

A progress update that reviews the five AI-in-finance explainers so far as a short literature
review: what each paper argued, one number from each of our own seed-locked experiments, the
lesson they share, and what comes next.

## Sources and how strongly each is backed

- **[SUM]** = `code/series_summary.py` → `code/results.json` + `code/run.log`. It reads the five
  earlier folders' own `code/results.json` (the files their films were built from) and computes
  nothing new beyond two percentages and counts. Run twice: both files byte-identical
  (`results.json` `346ea4e0…4e00`, `run.log` `92e53dc3…609e`; `code/determinism.txt`).
  Inputs (SHA-256, each identical to its blob in merge commit `798f0961`):
  deep-hedging `6bf103c0…ede1e`, fraud-accuracy-trap `65aa3915…f9b`, backtest-mirage `eb3269e5…ba56`,
  why-did-the-ai-say-no `996419d6…7153`, ai-sells-a-big-order `adcb0c64…c9b6`.
- **[F1]…[F5]** = each earlier folder's `FACTCHECK.md`. Every read status in this film is copied
  from there and **not upgraded**: `series_summary.py` stops unless a marker sentence for that
  status is found verbatim in the folder's FACTCHECK.md.
- **[GIT]** = read-only `git log` / `git ls-tree` / `git merge-base` on `humanitarians-youtube`
  (no command that changes the checkout), inside `series_summary.py`. On 2026-12-13 the local clone
  was shallow (`origin/main` @ `e13c5551` reaches back 177 commits), so the merge commit was found in
  all local refs and its ancestry to `origin/main` could not be re-checked locally (printed, not asserted).
- **[GH]** = GitHub's own pull-request records, read 2026-12-13 with `gh api`:
  `pulls/446` → merged, base `main`, merge commit `798f0961…`, merged_at 2026-11-24T18:29:04Z;
  `pulls/545` → merged, base `main`, merged_at 2026-12-10T00:25:31Z (= 9 Dec 19:25 New York time),
  title "fellows/boopesh-m: backfill reports, videos and week 8 slides (Nov 22 – Dec 5)".
- **[BF]** = the two backfill STEM folders' own README.md (`2026-12-07-backfill-nov-22-28-catching-the-odd-trade/`,
  `2026-12-07-backfill-nov-29-dec-5-spotting-a-market-regime/`): each says "**Backfill.**" and
  "**Built:** 7 Dec 2026"; `scenes.py` asserts both phrases before it draws the B20 note.
- **[SEARCH]** = WebSearch result listing, 2026-12-07 (RePEc/IDEAS, London Business School
  repository). Not opened in full.
- **[BRIEF]** = the coordinator's brief for this week.

All five experiments ran on **synthetic or simulated data** (said in B20 narration and on screen in
B20 and B40, and in the outro).

## The five papers, and how each was read (copied from [F1]–[F5])

| # | Film (date) | Main source | Read status | Where the film's claim about it comes from |
|---|---|---|---|---|
| 1 | Hedging When Trading Isn't Free (Oct 24) | Buehler, Gonon, Teichmann & Wood, *Deep Hedging*, Quantitative Finance 2019 | ⚠️ **not read directly** (arXiv/publisher blocked) | the first author's public code README (`hansbuehler/deephedging`), read; abstract only via search summaries |
| 2 | The 99.9% Accuracy Trap (Nov 1) | ULB / Worldline card-fraud data; Dal Pozzolo, Caelen, Johnson & Bontempi 2015 | ⚠️ **paper not read directly** (Kaggle→paper citation link from search results) | dataset facts from a verbatim copy of the Kaggle dataset description |
| 3 | The Backtest Mirage (Nov 8) | Bailey, Borwein, López de Prado & Zhu, Notices of the AMS 61(5), 2014 | ⚠️ **not read directly** (every copy blocked) | WebSearch result summaries only; paraphrase, never quoted |
| 4 | Why Did the AI Say No? (Nov 15) | Regulation B, 12 CFR 1002.9 | ✅ **read** verbatim — from a GitHub mirror of the official eCFR text, not ecfr.gov itself | (b)(2): reasons "must be specific and indicate the principal reason(s)" |
| 4b | (same film) | Lundberg & Lee, NeurIPS 2017 (Shapley values) | ⚠️ **citation only, not read** | title/authors/venue from the authors' repository |
| 5 | How an AI Sells a Big Order (Nov 22) | Almgren & Chriss, *Optimal Execution of Portfolio Transactions*, 2000 | ✅ **read** (author version, §Intro, §1.1–2.3) | intro: the two extreme strategies (fast = impact, slow = risk) |
| 5b | (same film) | Nevmyvaka, Feng & Kearns, ICML 2006 | ⚠️ **not read** | title/authors/venue from search listings only |

So: **2 of the 5 main sources were read directly** (Regulation B, from a mirror; Almgren & Chriss);
3 were not, and neither companion paper was ([SUM] `series.main_sources_read_directly = 2`).

## Claims, beat by beat

| Beat | Claim (spoken / shown) | Verdict | Source / check |
|---|---|---|---|
| B00 | "This is an AI voice reading my script" | ✅ | Kokoro `am_onyx`; approval record in `beat_sheet.json → metadata.approvals.voice` (both sheets), written by the coordinator from Boopesh's own chat approval on 2026-12-07; not written by this build |
| B00 | composer output: 5 papers · 5 seed-locked replications, all on synthetic data; one number each 42% · 99.8% · −0.37 · 2 of 3 · 18%; main sources read directly 2 of 5 | ✅ | [SUM] `series`, `papers.*.headline.show` |
| B10 | "Five papers taught ~~five lessons~~ one lesson" | editorial | the film's thesis, argued in B50 |
| B20 | Five explainers from Oct 24 to Nov 22 | ✅ | [SUM] folder dates `2026-10-24` … `2026-11-22` |
| B20 | Each took one paper or rule and tested its idea in a small Python experiment with a fixed seed and synthetic data | ✅ | [SUM] seeds 7 · 42 · 42 · 42 · 20261122/7; synthetic flags asserted per folder (hedging: simulated Black–Scholes paths by construction). "Replication" in this film means a small experiment that tests the paper's idea, not a reproduction of the paper's own experiments (fraud and credit are experiments around the idea) |
| B20 | Only two of the five main sources could be read directly; status chips per film | ✅ | table above; [SUM] |
| B20 | on screen only (added 2026-12-13, not spoken): "Not in this review: 2 backfill explainers, made Dec 7" | ✅ | [BF]; the two are Catching the Odd Trade (Isolation Forest, week of 22–28 Nov) and Spotting a Market Regime (hidden Markov model, week of 29 Nov – 5 Dec), both made on 7 Dec 2026 |
| B30 | Deep hedging: let a neural network learn the hedge, fees included | ✅ via [F1] README; ⚠️ paper not read | [F1]: "Objective: maximise a utility of payoff + hedge gains − proportional costs"; "Network decides the position each day" |
| B30 | Card-fraud data: in real card transactions, fraud is very rare | ✅ dataset description (verbatim copy); ⚠️ paper not read | [F2]: 492 frauds in 284,807 transactions, 0.172 % |
| B30 | Bailey and colleagues: test enough strategies and one looks great by luck | ⚠️ search summaries only | [F3]: summaries paraphrase "high simulated performance is easily achievable after backtesting a relatively small number of alternative strategy configurations" |
| B30 | Regulation B: a denied applicant is owed specific reasons | ✅ (mirror of official text) | [F4] 12 CFR 1002.9 (a)(2), (b)(2). (a)(2) lets the creditor give the statement or disclose the right to one; "is owed" summarises both |
| B30 | Almgren and Chriss: selling fast costs impact, selling slowly carries risk | ✅ read | [F5] A&C intro, two extreme strategies |
| B30 | footnote "Also cited, not read directly: Lundberg & Lee 2017 · Nevmyvaka, Feng & Kearns 2006" | ✅ | [F4], [F5] |
| B40 | Learned hedge paid **42 %** less in fees than the textbook (Black–Scholes delta) hedge, though its results spread wider | ✅ | [SUM] 1 − 0.64877 / 1.11387 = 41.76 % → 42 %; std 0.5653 → 0.7478 (0.5 % fee, 40,000 fresh test paths) |
| B40 | A model that always says legit was **99.8 %** accurate and caught no fraud | ✅ | [SUM] `always_legit.accuracy` 0.998268, `caught` 0 (of 148 test frauds), synthetic data |
| B40 | Best of 10,000 rules on pure noise: Sharpe **−0.37** on years it never saw | ✅ | [SUM] `main_world.winner.oos_sharpe` −0.369 (in-sample 1.687, not shown), 2 held-out years, 10,000 rules |
| B40 | Two equally good credit models shared only **2 of 3** top reasons | ✅ | [SUM] `n_shared` 2; test AUC 0.8358 / 0.8362 (equal to 3 dp); top 3 {dti, util, missed} vs {missed, util, history} |
| B40 | Learned seller cut its bad-day cost by **18 %**, at a slightly higher average cost | ✅ | [SUM] 95th-percentile cost 65.37 → 53.59 bps: 1 − 53.59 / 65.37 = 18.02 % → 18 %; average 9.89 → 13.31 bps (20,000 held-out simulated days) |
| B40 | sixth card: all 5 — fixed random seed · synthetic data · scored on held-out data | ✅ | [SUM] `all_seed_locked`, `all_synthetic_or_simulated`, `all_scored_on_held_out_data` (40,000 paths · 85,443 transactions · 504 days · 6,000 applicants · 20,000 days) |
| B50 | In finance, data are noisy and scarce, so a model can overfit or mislead | editorial (the brief's lesson), illustrated by the series | noisy: the backtest winner came from pure noise; scarce: 148 frauds among 85,443 test transactions ([SUM] `lesson`) |
| B50 | Hold data out — all five were scored on data their models never trained on | ✅ | held-out sizes above |
| B50 | Count your trials (Backtests); judge by cost and risk, not accuracy alone (Deep hedging, Card fraud, Big orders); explain each decision (Credit reasons) | editorial mapping | [SUM] `lesson.habits`; each matches the takeaway of that earlier film |
| B60 | My fellows folder, with the source folders of all ten earlier videos, was merged into the main repository on November 24, in pull request #446 | ✅ | [GIT] `798f0961` "Merge pull request #446 from nikbearbrown/boopesh-m", committer date 2026-11-24 10:29:03 −08:00 (13:29 New York); ancestor of `origin/main` (checked 2026-12-07; on 2026-12-13 the clone was shallow, and [GH] `pulls/446` confirms the merge into `main` with this commit); `fellows/boopesh-m` had 0 dated folders in its first parent and 10 after it. The rendered MP4s are on Drive, not in GitHub, hence "source folders" |
| B60 | This week's paper: DeMiguel, Garlappi and Uppal (2009), on 1/N portfolios; "being built this week, so its results are not shown here" (chip: "being built · not shown here") | ✅ [BRIEF] for the week covered, 6–12 Dec: its code was first run on 7 Dec (`2026-12-13-the-1-n-surprise/code/determinism.txt`, 2026-12-07T23:50Z) and its film was still being finished on 13 Dec. **Changed on 13 Dec:** the 7 Dec line ended "…so there are no results yet", which was no longer true for the whole week (the 1/N code had results by the evening of 7 Dec); only this sentence and the chip were changed, and only B60 was re-voiced / ⚠️ citation | ⚠️ citation seen in search listings only: "Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?", Review of Financial Studies 22(5):1915–1953. **None of its findings or numbers is shown or spoken** |
| B80 | prompt that checks one of your results four ways | — | not answered in the film |
| B90 | credits, AI-voice line, data line | ✅ | — |

Nothing is claimed about Boopesh's weeks of 22 Nov – 12 Dec other than the merge of PR #446 (in the
film) and, in the paperwork only (README.md, description.txt), that his backfill reports and videos
were merged on 10 Dec 2026 in PR #545 ([GH]; 10 Dec in UTC, 9 Dec evening in New York).

## Arithmetic
- Fees: 0.6487729 / 1.1138743 = 0.58244 → 41.76 % less → "42 %".
- Bad day: 53.59 / 65.37 = 0.81980 → 18.02 % lower → "18 %".
- Fraud accuracy: 85,295 / 85,443 = 0.998268 → "99.8 %".
- Backtest: −0.36904 → "−0.37".
