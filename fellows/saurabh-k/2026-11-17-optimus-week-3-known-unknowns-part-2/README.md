# Optimus Week 3: Part 2, measuring the coverage bar's bias

- **Week:** 17–23 Nov 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** none presented to the PM this week

## Summary

Part 1 ended on a risk I could not ignore. Filtering closures at a coverage bar of 0.85 keeps the
third of a codebase that is legible to static analysis. If those are also the easier questions,
then every score I measure on this benchmark is inflated. I held off on measuring models until I
knew.

The bar is biased, but not in one direction. Pooled across repositories the bias looks like
nothing. That number is an artifact. Per repository the effect is large and it points opposite ways
in different repositories, so the pooled figure is two large biases cancelling out.

## What I finished

1. **A census instead of a sample.** `tools/census.py` computes the closure of every definition in
   a repository and writes one row per seed. **3,263 closures across five repositories**, twelve
   times the 266 Part 1 sampled.
2. **A comparison tool.** `tools/bias.py` compares kept against discarded closures on size, depth,
   module spread and seed type, using Cliff's delta. It is rank based and assumes nothing about the
   shape of the distribution, which mattered: the distributions turned out bimodal and a mean would
   have misled me.
3. **Reproduced Part 1 first.** Restricted the same way: 31.4% usable against 32.3% recorded,
   median coverage 0.800 against 0.796, and whole-repo coverage within 0.003 of every Part 1 figure.

## Results

### The pooled bias is two large opposite biases cancelling

Cliff's delta on closure size, kept minus discarded:

| repo | n | kept | delta on size |
|---|---:|---:|---:|
| click | 627 | 62.5% | **+0.616** |
| flask | 482 | 20.5% | +0.189 |
| jinja | 1,064 | 14.1% | +0.065 |
| black | 794 | 22.0% | −0.321 |
| requests | 296 | 35.8% | **−0.549** |
| **pooled** | **3,263** | **28.3%** | **+0.115**, which reads as nothing |

In click the bar keeps the biggest closures. In requests and black it keeps the smallest. A bias
that changes sign cannot be corrected with one adjustment, which makes it worse for a pooled
benchmark than a uniform bias would have been.

### Half the kept pool is near-trivial, for an arithmetic reason

Coverage is a fraction, so a small denominator makes it coarse. With 5 resolvable references
nothing lands between 0.8 and 1.0, so the 0.85 bar quietly becomes "no unresolved references at
all". **473 of 922 kept closures, 51.3%, sit at coverage exactly 1.0 with a median of 2
definitions.**

### Seed type is not neutral either

Attribute seeds are kept at 17.2% against 31.5% for methods (chi-squared, p = 6.8e-15).

## What this changed

- The benchmark cannot be pooled across repositories. I report per repository, and any aggregate is
  an average over repository results, never over closures.
- The filter needs two numbers rather than one: coverage at least 0.85 and at least 20 resolvable
  references.
- click must not be allowed to dominate. It contributes over half the usable pool.

## Evidence

- [Part 2 results](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/PART_2_RESULTS.md)
- [PR #31 — Part 2, the coverage bar's selection bias, measured](https://github.com/Nenyax-AI/team-work/pull/31) (merged 24 Nov)

The `team-work` repo is private to the Nenyax organisation, so I repeat the figures here rather
than leaving them behind a link.
