# Defining the study

2026-10-27 to 2026-11-02

## Summary

Reviewed what is known about retracted papers being cited and about chatbots using them, and defined the study.

## What was done

- Reviewed the bibliometric work on continued citation of retracted papers (Hsiao & Schneider, 2021: only 722 of 13,252 post-retraction citation contexts acknowledged the retraction) and the small chatbot audits (Yao et al., Zhang et al., Labenbacher et al., Thelwall).
- Found no study of retrieval-level exposure in a standard medical RAG pipeline, so that became the question.
- Defined direct exposure (a retrieved paper is itself retracted) and one-hop exposure (a retrieved paper is not retracted but cites a retracted one), and three hypotheses.
- Chose the design: the 7,663 MIRAGE questions, a 5% sample of PubMed, BM25 keyword search returning 32 results, Retraction Watch plus PubMed's retraction tag for labels, and iCite for citation links.
- Checked the numbers in the sources against the originals, and corrected two: the year of the main study (2021, not 2022) and a stem-cell result that pooled three models.

## Evidence

- [Definitions, hypotheses and design](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/CONTEXT.md)
- [Background and prior work](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/README.md)

## Not done, and limits

No results this week. This week is the design.

## Records

- [Frictional log](FRICTIONAL.md)
- [Hours](../weekly-hours/2026-10-27-weekly-hours.md)
