# SOURCES — Replay Before You Switch

## Provenance (what Sai supplied)

- 2026-12-14: "lets work on doing two videos for 12-11" + the URL below for one of them, "use images in the
  blog. make it close to 1:30 min".
- netflixtechblog.com refuses automated fetches (curl: Cloudflare 403, as on 2026-12-01). Sai saved the page
  (Web Page, Complete) to `~/Downloads`; copied to `brutalist.art/netflix-migration/` (untracked; never commit).
  The article text (≈2,600 words) and all five figures were extracted from that copy; no paste was needed.

## Source table

| What | Where | Used for |
|---|---|---|
| "Migrating Critical Traffic At Scale with No Downtime — Part 1", Netflix Technology Blog, Shyam Gala, Javier Fernandez-Ivern, Anup Rokkam Pratap, Devang Shah, May 4 2023 (`datePublished` 2023-05-04T21:32:37Z) | https://netflixtechblog.com/migrating-critical-traffic-at-scale-with-no-downtime-part-1-ba1c7a1c7835 | every claim about Netflix |
| Figure "Replay Testing Framework" | `images/src/nm00.png` (1075×411) | B01 |
| Figures "Device Driven Replay", "Server Driven Replay", "Dedicated Replay Service" | `images/src/nm01–nm03.png` | B05 |
| Figure "Replay Traffic Analysis" | `images/src/nm04.png` (966×232) | B03 |
| Netflix "N" mark: Simple Icons 16.40.0 path (CC0-1.0 path data; its source brand.netflix.com/en/assets/logos), hex #E50914 | `icons/logos/netflix/netflix-01.svg/.png` (new) | plate kickers (LOGO LAW) |
| Our toy replay test | `evidence/replay_test.py` → `replay_test.out` | B04, B06 line 4, B02's algebra check |

Figure licence: the page's metadata says `ALL_RIGHTS_RESERVED`. Used credited on Sai's instruction ("use images
in the blog"), the terms he set for the 11-20 Netflix reel ("their figures, credited"). One sidecar per figure.

## Week-scope commits

None. This is the week's generic-topic reel; its source is the post, not a repository.

## Honesty log

- The post has no equation. B02's two rows formalise the post's own words ("the count of responses joined by
  the correlation identifier, matches and mismatches … the overall match rate"; "bring down the mismatch
  percentage to an acceptable number"). The denominator is *compared* pairs because the post discards pairs
  whose lineages differ before comparing.
- Every number on screen is from our toy, labelled "Toy replay on a laptop", and the narration calls the bug
  planted. No Netflix number appears in the reel: the post gives none.
- The post's analysis order (join → lineage → normalize → diff) is shown as drawn in B03; B04 reports
  normalize-first counts (see PEDAGOGY, "Step order").
