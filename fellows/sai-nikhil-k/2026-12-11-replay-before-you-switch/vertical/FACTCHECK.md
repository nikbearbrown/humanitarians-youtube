# FACTCHECK — Replay Before You Switch

| # | Claim | On screen | Verified by | Result |
|---|---|---|---|---|
| 1 | Netflix rebuilds the systems behind its play button | B00 narration | post, Summary: "re-architecture of the edge APIs that drive the playback component" | ✅ |
| 2 | Replay testing copies real production requests down the existing and the new path, captures, compares, reports | B01 figure + narration | post, "Replay Traffic Testing" + figure "Replay Testing Framework" | ✅ |
| 3 | Each copy shares an ID with its original; the answers join into a pair | B02 narration, note | post: "a unique identifier with identical values on both paths, which is used to correlate" | ✅ |
| 4 | Headline = match rate; fix and replay until the mismatch rate is acceptably low | B02 rows | post, "Comparison" | ✅ (formalised; see SOURCES honesty log) |
| 5 | match rate = matching / compared; mismatch rate = (compared − matching) / compared | B02 rows | `build_beats.py check_figures()`: (9827 − 9811) / 9827 = 1 − 9811/9827; compared = joined − lineage discards | ✅ algebra |
| 6 | Timestamps differ, lists come back reordered, the catalog can change between calls | B03 narration | post, "Normalization" (timestamps, unsorted lists) and "Lineage" (streams added/removed) | ✅ |
| 7 | Lineage = a checksum of the data behind the answer | B03 narration + note | post: "data versions or checksums for all dependencies … referred to as a lineage" | ✅ |
| 8 | Toy: raw diff 9962, after normalizing 133, after lineage check 16 | B04 rows | `evidence/replay_test.out` (seed 1211); parsed + asserted by `build_beats.py` | ✅ |
| 9 | All 16 are the planted bug, on one rare old TV | B04 narration, B06 line 4 | `.out`: "tv-2014 16 (of 16 requests from this device)"; script asserts every remaining mismatch is tv-2014 | ✅ |
| 10 | Device-driven first, then server-driven, now a dedicated service | B05 | post, "Device Driven" / "Server Driven" / "Dedicated Service": "The latest approach that we have used" | ✅ |
| 11 | Device-driven cost the viewer's device; server-driven tangled replay code with business logic | B05 narration | post: "wasting device resources … impact on device QoE"; "inserting the replay-related logic alongside the production code … coupling" | ✅ |

## Rendered-frame math review

Filled in after the render: B02 at each row's reveal and at 15/50/85%, both aspects.
