# Week 1 report

- **Period:** Week 1: Monday, December 21 to Friday, December 25, 2026

- **Fellow:** Roshan S. ([@roshanshetty271](https://github.com/roshanshetty271))
- **Role:** AI Developer, Jobs MCP
- **Individual project:** [Jobs MCP dataset](https://github.com/nikbearbrown/jobs-mcp-dataset)
- **Group project:** [Jobs MCP](https://github.com/nikbearbrown/jobs-mcp-dataset)
- **Project manager:** Prof. Nik Bear Brown

## Hours

**25 hours.**

| Day | Hours |
| --- | --- |
| Monday, December 21 | 2 |
| Tuesday, December 22 | 6 |
| Wednesday, December 23 | 6 |
| Thursday, December 24 | 8 |
| Friday, December 25 | 3 |
| **Total** | **25** |

## What I did

### 1. Assignment 1 and Issue #39

I checked the legal names of 10 company records for Assignment 1. The first pass was 7 accept, 3 needs evidence, and 0 conflict. I then drafted 27 evidence lines for those 10 companies.

Rohan D. reviewed those lines on December 25. After the added Delaware and FDA evidence, 9 of 10 companies were accepted. Nanopath stayed needs evidence, because no public registration or filing confirms its exact legal entity name.

The 27 evidence lines reviewed by Rohan D. are in [Issue #39](https://github.com/nikbearbrown/jobs-mcp-dataset/issues/39), under @roshanshetty271. The issue is open. I added Rohan D.'s review notes in a comment on the same issue. This is an issue, not a commit or a pull request.

### 2. GLEIF 100-record pilot

I ran a local pilot against the GLEIF Golden Copy published December 25, 2026, 00:00 UTC (3,540,581 LEI records).

| Result | Count |
| --- | --- |
| Matched | 49 |
| Ambiguous | 22 |
| Not found | 29 |

I also drafted a `sources.json` entry for the GLEIF Golden Copy and the GLEIF LEI API. That entry is local. It is not in the repository. The comment on Issue #39 notes that two lines refer to GLEIF, which is not yet registered in `dataset/sources.json`.

Nothing from this pilot was downloaded to or run on Explorer.

### 3. Co-op and internship research

I prepared a co-op and internship research package, checked December 24 and rechecked December 25.

- 10 program proposal lines
- 8 recruiting routes
- 11 dated vacancy observations
- 3 candidate new employers

The package is a draft for review. It was not submitted, and no accepted records were changed.

## Evidence

| Claim | Where to check |
| --- | --- |
| 27 evidence lines for the 10 Assignment 1 companies | [Issue #39](https://github.com/nikbearbrown/jobs-mcp-dataset/issues/39) |
| Rohan D.'s December 25 review | [Comment on Issue #39](https://github.com/nikbearbrown/jobs-mcp-dataset/issues/39) |
| Week 1 slides | [slides.html](../2026-12-21-week-1-presentation/slides.html) |
| Frictional log | [FRICTIONAL.md](../2026-12-21-week-1-jobs-mcp/FRICTIONAL.md) |
| STEM video | [beat sheet](../2026-12-21-week-1-video-stem-legal-entity-identifiers/beat_sheet.json). Direct link: [https://youtu.be/YEtWBn4tbAU](https://youtu.be/YEtWBn4tbAU) |
| Week 1 progress video | [beat sheet](../2026-12-21-week-1-video-progress/beat_sheet.json). Direct link: [https://youtu.be/VvkssX6fLjA](https://youtu.be/VvkssX6fLjA) |

Both videos are uploaded to YouTube as unlisted videos, so anyone with the link can watch them.

## Slides

The presentation is [slides.html](../2026-12-21-week-1-presentation/slides.html). I am not recording a presentation as done. That still needs to be confirmed after the team meeting.

## Blockers and open items

- Project manager listed here: Prof. Nik Bear Brown (confirmed by Rishabh M. by email). The [project manager directory](https://github.com/nikbearbrown/humanitarians-youtube/blob/main/fellows/project-managers/README.md) does not list Jobs MCP yet.
- GLEIF `sources.json` entry is drafted and not submitted.
- 22 ambiguous GLEIF matches still need a person to review them.
- Co-op proposals need schema approval before submission.

## Next

- Review the ambiguous GLEIF matches.
- Keep the co-op package as a draft until the schema decision.
