# Weekly Hours: Diagnosis Synonym Resolution in MEDAS Aggregation

**Project:** MEDAS 2.0 — Aggregation System (multi-engine diagnosis aggregation)
**Report Week:** Oct 03, 2026 - Oct 16, 2026
**Total Hours:** 45.0 hrs

---

## Weekly Hours Breakdown Oct 03, 2026 - Oct 09, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **KT & Code Exploration** | Walking through the aggregation flow in `response_handler.py`: parsing each engine's diagnoses and ICD-11 codes, building the unified diagnosis list and normalizing per-engine probabilities | 2.5 |
| **Audit System API Study** | Studying the Audit System lookup API: standard names per ICD-11 code, registered synonyms and their review statuses | 2.0 |
| **Problem Analysis** | Analyzing how the same diagnosis under different names splits engine agreement, and collecting examples from engine outputs | 2.0 |
| **Implementation — Synonym Resolution** | Implementing `validate_with_audit`: standard-name match, then cleared-synonym match, then registering unknown names as `new` for review | 4.0 |
| **Implementation — Audit Integration** | Wiring resolution to `get_lookup_by_icd` (with per-code caching) and `add_synonym` (status and timestamp payload) | 3.0 |
| **Edge Cases & Normalization** | Handling bracketed text, case and whitespace differences, missing ICD codes, an unavailable Audit System and the sync-lookup configuration flag | 2.5 |
| **Testing & Validation** | Verifying the unified diagnosis list and per-engine probability vectors with mixed standard names, cleared synonyms and unknown names | 2.5 |
| **Total** | | **22.5** |

---

## Weekly Hours Breakdown Oct 10, 2026 - Oct 16, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Technical Research** | Studying LLM-based approaches to synonym resolution and LLM-as-judge evaluation for clinical terminology | 2.0 |
| **Experiment Data Preparation** | Assembling diagnosis names, ICD-11 codes and known synonym pairs from engine outputs and the lookup data for offline evaluation | 3.0 |
| **Experiment — Synonym Resolution** | Running `synonym_experiment`: prompting models to resolve an engine's diagnosis name to the standard name for its ICD-11 code | 3.5 |
| **Experiment — Synonym Judgment** | Running `synonym_judgment`: prompting models to decide whether two diagnosis names refer to the same condition | 3.5 |
| **Model Comparison & Analysis** | Comparing model results across both experiments (Llama and GPT performed best) | 3.0 |
| **Error Analysis** | Reviewing disagreements and failure cases to understand where model judgment is unreliable for clinical names | 2.0 |
| **Findings & Integration Considerations** | Writing up the offline findings and why the approach stays out of production for now (human review remains the decision point) | 1.5 |
| **Total** | | **22.5** |

---

**Two-week total:** 45.0 hrs
