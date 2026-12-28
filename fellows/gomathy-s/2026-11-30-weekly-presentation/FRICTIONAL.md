# Frictional log: week of 2026-11-30

## 2026-12-06: fund lookup, SIGNALS, AGENT and G5 (work dated 5–6 December)

Written on Sunday 6 December, the last day of the week. It is drawn from the
[RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/2c52d5444e73eee7a153797820477a191dae2847/insider-signals/logs/RUN_LOG.md)
entries of 5–6 December, which were written while the work happened. I did not append this file day by day.
No work is logged for 30 November to 4 December.

**What I worked on.** The fund-issuer lookup, Rules 12–14, the SIGNALS stage and gate G4, the AGENT stage, the
link-check tool, and gate G5 of the Mycroft `insider-signals` module.

### What I tried and expected

- **Fund exclusion (Rule 12).** I wanted fund issuers out of the signals, decided before any cluster existed.
  I looked up every issuer of an eligible buy on EDGAR (4,005 issuers) and used four criteria: name patterns,
  registered-fund forms, a business development company (BDC) election, and a short hand-checked list
  (Schedule 12).
- **Rules 13 and 14.** I registered the cluster, score and label rules, and the backtest design, before running
  SIGNALS, so the results could not shape them.
- **The AGENT stage.** I expected it to run end to end without a model (`--no-llm`) and stop at the human
  attestation gate, never writing a report by itself.

### Where it resisted, and what I did next

- **The first fund-lookup fetch was not usable.** It used a generic User-Agent and 4 workers, which is not how
  the module is meant to call SEC. I discarded its output and re-ran at 1 request/s with my own User-Agent:
  4,049 requests, all HTTP 200.
- **Three unexplained requests.** Three Capital Southwest requests are in the request log with no recorded
  source. I logged that rather than removing them.
- **Rule 12's BDC criterion could be read two ways.** I chose "an election in force at any time in the study"
  over "no later withdrawal". The other reading would have made 6 issuers (24 eligible buys) not funds.
- **Most of Schedule 12 was redundant.** Of the original 10 issuers on the hand list, 9 were already caught by
  the BDC criterion. I cut the list to the one issuer nothing else catches, Capital Southwest, and checked its
  citation against EDGAR.
- **SIGNALS formatting.** The first run wrote one score as `35.0` and another as `35`, and created
  `clusters.json` readable only by me. Both were fixed and the stage re-run, and every count was identical.
- **The recipe and the code disagreed (P6)** on what happens with no model available. The recipe said notes
  "degrade to rule-based"; the code writes no notes. I changed the recipe, not the code: no notes without a
  model, and AI notes are out of scope for v1.
- **G5 originally required a run with a model.** Because of the decision above, I changed G5 to: the `--no-llm`
  run completes to the attestation gate, every signal has at least 2 filing links, and a seeded sample of
  25 filing links resolves on sec.gov.
- **Attestation file names could collide.** They were named by date, so two runs on one day would share a
  record. I renamed them by run ID and re-ran the agent once. I archived the superseded run
  (`isa-20261206T023943Z`); it was never committed.
- **Commit order.** I committed the agent stage, with `link_check.py`, before running the link check. So the
  commit whose message mentions G5 contains no G5 result. The check and my G5 decision are in the next commit.

### What Claude contributed, and what I decided

- **Claude (AI) wrote:**
  - the code and tests for `fund_lookup.py`, `signals.py`, `langgraph_pipeline.py` and `link_check.py`;
  - the RUN_LOG entries;
  - the reason for closing TODO 10 (in-memory checkpointer for tests, SQLite for real runs), which I confirmed
    as written;
  - three interpretations in `signals.py` (how merging, the completing filing and the reporting period are
    judged), which it flagged for me to confirm. I confirmed them, and they were registered as Rule 13
    clarifications.
- **Claude ran:** the test suites, and the deliberate-bug checks that showed the tests can fail.
- **Claude flagged:** the recipe/code mismatch, and the commit-order problem above.
- **I decided:**
  - Rules 12–14, before any cluster, score or return existed;
  - the BDC reading and the Schedule 12 cut;
  - to clear G4 after reading the SIGNALS counts;
  - "no notes without a model", and the new G5 condition;
  - naming attestations by run ID, and archiving the superseded run;
  - to run the link check with my User-Agent;
  - to clear G5 after reading the result: 25 of 25.
- **Process exception:** the recipe and `data/verified/` were edited on my explicit written instruction, without
  the separate plan-mode step the repository asks for. Each case is logged.

### What I understand now, and what is still open

- **Understood:**
  - A gate needs a test someone else can repeat. Seeding the link sample from the packet's hash means anyone
    can re-draw the same 25 links.
  - Writing the rules first was worth the extra step. When SIGNALS was re-run after the formatting fix,
    nothing about the result could move the rules.
- **Still open:**
  - The G6 attestation, which I will write myself until an external reviewer is named.
  - The Rule 14 backtest. No return has been read yet.
  - The source of the three Capital Southwest requests.
  - Whether the survivorship gap (8,808 buys with no price) biases the results; it must be reported with them.
