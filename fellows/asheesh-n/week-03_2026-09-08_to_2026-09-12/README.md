# Week 3 — Sep 8, 2026 to Sep 12, 2026

**Reporting period:** Sep 8, 2026 – Sep 12, 2026  
**Entry status:** Originally reported Sep 2026; rewritten with more detail on Dec 17, 2026

## Previous week

The proposal was approved by Komal and Prof. Nina, the Open Psychometrics dataset was chosen, the ≥0.90 congruence threshold was pre-registered, and data cleaning was started.

## Work that was done this week

Built the main validation pipeline. It computes Tucker's congruence coefficient (using the upper triangle of the correlation matrix so duplicate cells don't inflate agreement), runs a custom implementation of the Jennrich test to check whether two correlation matrices differ significantly, and uses bootstrapping to put confidence intervals around the results.

A decision was also needed on how to handle the size mismatch between a real dataset of hundreds of thousands of respondents and a much smaller synthetic sample. The real risk sits on the small synthetic side, where statistics become unstable, so the full real dataset was kept and bootstrapped only the synthetic side (asymmetric bootstrapping).

To make sure the pipeline actually works, it was tested on two self-built cases with known outcomes: one where real and synthetic data should match, and one where they clearly shouldn't. The pipeline passed the first and correctly failed the second. That confirmed the tests detect real differences instead of always returning a pass.

## Next steps

- Document the architectural decisions made this week in a Software Design Document and route it through Gru.
- Check that reverse-scored items were handled correctly across all 50 questions.
- Write up the dual test-case validation for a wider audience.
