# FACTCHECK: why write your predictions down first?

| Beat | Claim | Evidence | Status |
|---|---|---|---|
| B01 | Results look expected in hindsight; trying many analyses can turn up a chance result. | General statistics point; no result claimed. The "five ways" card is an illustration, not data. | general |
| B02 | Writing predictions and the plan down before the analysis. Further reading: Nosek, Ebersole, DeHaven, Mellor (2018), "The preregistration revolution", PNAS 115, 2600–2606, doi:10.1073/pnas.1708274114. | Bibliographic details checked on Crossref, 2026-12-27; article text not read | citation details only |
| B02 | In this project the plan was committed before the script ran. | d5a6f78 (plan and predictions) precedes 3c7dd21 (results), docs/lenient-rule-plan | commits |
| B03 | Four predictions, two held. P1 same order: held. P2 every strict → lenient change under 0.02: failed, 0.032 for MiniCheck in QA. P3 leaving out never lowers a score: held. P4 LettuceDetect closest to 0.5: failed. | `lenient-auroc-results.md`, "Prediction check", 48c4174 | reported, tagged on screen |
| B04 | A record keeps failed predictions visible. | General point | general |

The four predictions were written by Claude Code, not by Nilay; the narration doesn't say who wrote them.

**Changed in review:** the first draft described failed prediction P4 the wrong way round, so B03 now uses P2; B04 no longer says timestamps prove the order.
