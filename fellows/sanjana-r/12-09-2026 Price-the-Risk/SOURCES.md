# SOURCES — Expected Monetary Value (project management)

- Expected Monetary Value (EMV) / decision-tree analysis: standard quantitative risk-analysis
  technique (PMI PMBOK, decision analysis). EMV of an option = upfront cost + Σ(probability ×
  impact) over its outcomes; the preferred option has the highest (least negative) EMV.
- Executable evidence: src/emv.py is run live; the upfront and EMV rankings on screen are its real
  stdout. See FACTCHECK.md for the arithmetic.

## Editorial notes
- The scenario (accept / mitigate / transfer a vendor risk; 30% → 5% failure, −$50k impact) is an
  illustrative worked example. No real vendor or project is named.
- Probabilities and impacts are inputs to be calibrated, as the film states.
