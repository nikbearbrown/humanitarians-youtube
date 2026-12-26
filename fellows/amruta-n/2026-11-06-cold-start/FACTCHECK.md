# FACTCHECK — cold-start

| claim | beat | check | status |
|---|---|---|---|
| Most recommenders learn from behaviour ("people who watched this also watched that") | B01, BVDT | collaborative filtering (user-user / item-item, matrix factorisation) is the dominant family; hedged "most" | ✓ |
| New user / new item has no interactions → no personal signal | B01, B03 | shown in `evidence/cold_start.py`: a song with zero plays has an all-zero column, so its cosine similarity to every other song is 0.0 (undefined, guarded to 0) | ✓ (executed) |
| Co-played items get a similarity signal | B03 | A vs B from co-plays = 0.82 (same script) | ✓ (executed) |
| Content features let new items be matched by what they are | B03, BVDT | A vs New on genre/feature vector = 1.0 (same script); content-based / hybrid recommenders are the standard cold-start fix | ✓ (executed) |
| Fixes: onboarding questions, popularity fallback, exploration slots | B03, BVDT | standard cold-start mitigations in recommender-systems literature (preference elicitation, popularity baselines, explore/exploit bandits) | ✓ |
| Popular items get more popular (feedback loop) | B02, B04 | popularity bias / rich-get-richer feedback loops are well documented in recommender research; told as an illustrative example | ✓ (illustrative) |
| First session decides whether a user stays; first week decides whether an item sells | B04 | framed as importance of early moments, not as a measured statistic | ✓ (qualitative) |

## Copy changes from the supplied sheet
- **B03**: comment-only description replaced with real executed Python (`cold_start.py`, largeText): cosine similarity on a tiny users × songs play matrix (0.82 with co-plays, 0.0 for the new song) and on content features (1.0). The remaining fixes listed in one comment line.
- **BVDT**: artifactLines rewritten as full sentences with the same claims, using BVDT narration wording, for 4K fill.
- **B00 output[3]**: "The system finally had history to learn from" → "The system finally had your history" (Gate T §8.9 truncation flag).
- **BOUT**: ClaudeTitleOutro → HaiTitleOutro (@HumanitariansAI).
