# Weekly Hours: Evaluating ICD-11 Mapping in the Diagnostic Lookup Table

**Project:** MEDAS 2.0 — Diagnostic Lookup Table (DLUT) and ICD-11 terminology evaluation
**Report Week:** Oct 17, 2026 - Oct 30, 2026
**Total Hours:** 45.0 hrs

---

## Weekly Hours Breakdown Oct 17, 2026 - Oct 23, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **DLUT Framework Study** | Reviewing the DLUT workflow end to end: ICD-11 standardization, synonym resolution, Same/Different human validation and pending-term expansion | 2.0 |
| **Evaluation Design** | Defining two independent measures (case-level diagnosis-text correctness and ontology-level ICD-11 correctness) and the gap metric between them | 4.0 |
| **Test Set Preparation** | Assembling the 420 clinical test cases with their reference diagnoses for the evaluation | 3.0 |
| **Workflow Runs** | Running the DLUT workflow on the test cases to produce diagnosis terms and their ICD-11 mappings | 3.5 |
| **Mapping Review Data** | Compiling the 2,700+ reviewed diagnosis-term mappings with their Same/Different labels for scoring | 3.5 |
| **Data Validation** | Consistency checks on labels, duplicate terms and missing or malformed codes before scoring | 2.5 |
| **Total** | | **22.5** |

---

## Weekly Hours Breakdown Oct 24, 2026 - Oct 30, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Technical Research** | Studying ICD-11 structure (chapters by body system, parent and child codes) relevant to interpreting mapping errors | 2.0 |
| **Metric Computation** | Computing case-level and ontology-level correctness and the share of clinically correct diagnoses that become incorrect after ICD-11 mapping (about 30–45%) | 3.5 |
| **Error Analysis** | Classifying every text-correct, code-incorrect case by what went wrong in the mapping | 4.0 |
| **Pattern Analysis** | Grouping errors into semantic collapse, cross-system mapping errors and loss of granularity, and confirming they cluster rather than occur at random | 3.5 |
| **Case Review** | Walking through representative cases for each pattern to confirm the classification | 2.5 |
| **Findings & Recommendation** | Writing up the findings and the recommendation to treat terminology validation as an independent layer, reported separately from case-level accuracy | 3.0 |
| **Total** | | **22.5** |

---

**Two-week total:** 45.0 hrs
