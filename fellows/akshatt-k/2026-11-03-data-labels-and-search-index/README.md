# Data, labels and the search index

2026-11-03 to 2026-11-09

## Summary

Built the data foundation and checked it.

## What was done

- Assembled the data: Retraction Watch, PubMed's retraction tag (35,274 papers), the MIRAGE benchmark, and a uniform 5% sample of the PubMed corpus (every 20th baseline file, 58 files).
- Built the label table: 37,201 retracted papers (Retraction Watch 30,546, PubMed tag 35,274, 28,619 in both). 21 are flagged as later reinstated. The counts reconcile: the overlap plus each list's own count gives the union.
- Scanned the sample: 1,224,889 abstracts, 1,528 of them retracted (0.1247%).
- Checked the benchmark's gold evidence papers: 0 of 500 (PubMedQA) and 6 of 3,467 (BioASQ) are retracted, about what chance predicts (about 4.3 expected).
- Built the BM25 search index over all 1,224,889 abstracts and tested it: all 23 PubMedQA questions whose gold paper is in the sample return it at rank 1.

## Evidence

- [Label table summary](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/label_summary.txt)
- [Sample scan](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/corpus_scan.txt)
- [Benchmark gold-paper check](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/mirage_gold_check.txt)
- [Index check](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/bm25_index_check.txt)
- [Scripts: labels](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/build_labels.py)
- [Scripts: scan](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/scan_corpus.py)
- [Scripts: gold check](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/check_mirage_gold.py)
- [Scripts: index check](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/check_bm25_index.py)

## Not done, and limits

Papers that only carry the PubMed tag (6,655) have no retraction date or reason. Only about 5% of the benchmark's gold papers are in the sample. The index test is easy, because the query is the paper's own title.

## Records

- [Frictional log](FRICTIONAL.md)
- [Hours](../weekly-hours/2026-11-03-weekly-hours.md)
