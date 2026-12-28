# Retrieval and first results

2026-11-10 to 2026-11-16

## Summary

Built the citation links, ran retrieval over all questions, and measured the first results.

## What was done

- Built retraction-notice lists from PubMed (34,200) and Retraction Watch (31,668), 38,142 combined, so that notices are not counted as citing papers. 1,493 of them are also retracted papers, so the exclusion list keeps 36,649.
- Fetched citing papers from iCite for all retracted papers: 37,135 of 37,201 returned, 735,647 (retracted, citing) pairs from 597,694 unique citing papers.
- Flagged citing papers in the sample: 21,696 snippets (1.77%) cite a retracted paper.
- Ran BM25 over all 7,663 questions (245,121 results). At the top 32, 3.42% of questions (262) retrieved a retracted paper and 31.37% (2,404) retrieved a paper that cites one. At the top 5 it is 0.46% (35) and 9.32% (714).
- Found that one paper (PMID 25032021) is retrieved for 521 questions. Removing the 23 most repeated papers lowers the top-32 figure from 31.4% to 23.1%.
- First filter test: dropping retracted papers removes every direct hit and leaves the citing-paper figure unchanged.

## Evidence

- [Citation links](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/icite_fetch.txt)
- [One-hop flags](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/one_hop_table.txt)
- [Retrieval exposure](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/retrieval_exposure.txt)
- [Exposure analysis](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/exposure_analysis.txt)
- [Hub paper](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/hub_inspect.txt)
- [Filter test](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/filter_ablation.txt)
- [Scripts: retrieval](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/run_bm25_retrieval.py)
- [Scripts: filter test](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/filter_ablation.py)

## Not done, and limits

One-hop exposure is a risk flag, not proof that the citing paper is wrong. This is a 5% sample with one keyword search.

## Records

- [Frictional log](FRICTIONAL.md)
- [Hours](../weekly-hours/2026-11-10-weekly-hours.md)
