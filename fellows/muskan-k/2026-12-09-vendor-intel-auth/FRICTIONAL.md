# Frictional log — Vendor Intelligence update: Who Can Review?

## 2026-12-09 — weekly project-update reel (changelog), 16:9 + 9:16
Project: Mycroft Vendor Intelligence
PM: Tanmay Sangam


- **Drive:** https://drive.google.com/drive/folders/1zhv9xw6eNUDYDYet6ezF8uMIOTIlg__G

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md` (GATE P: PASS),
`PROOF-REVIEW.md` (8/12, gate PASS), `_qc/REPORT.md`, `vendor-intel-auth.mp4`,
`short/vendor-intel-auth-short.mp4`. Source: my PR (role-based authentication). (YouTube: TBD.)

**What I was working on.** One ticket: add role-based authentication to the vendor-intel
API. It's the direct sequel to the 2026-10-23 dashboards reel — there I split the reviewer
page off the public one, but that only hid the Approve button. The API behind it had no
auth at all; anyone with the URL could still approve or rewrite a brief, and nothing
recorded who did. This ticket adds real accounts and two roles (viewer / analyst), gates
the review endpoints with `require_analyst`, and adds a `reviewed_by` column so approvals
stop being anonymous. The reel's throughline writes itself: hiding a control isn't access
control — gate the action, and name who acted.

**What I tried, and what I expected.**
* The build is routine now, so I expected the friction to be in the *ticket*, not the reel
  — and it was. The genuinely interesting part was the security details, which is also what
  makes the changelog transferable rather than just "I shipped auth."

**Where it resisted, and what I did next.**
* The real catch was in the code, during verification: I'd named the table `users`, and an
  `information_schema` query came back with Supabase's *own* `auth.users` columns instead
  of mine — a bare `users` was resolving through `search_path` to the wrong table. A query
  written later in the Supabase SQL editor could have silently hit the wrong one. Renamed
  to `app_users` while the table was still empty; later it would have been a migration.
  That became beat B04's first card.
* On the reel side, the only friction was length — the changelog is dense (four security
  details plus the roles plus the audit gap). First audio pass was **3:09**, over the
  Shorts cap, with B04 alone at 38s. Trimmed B00/B02/B04 and regenerated → **2:57**, no
  beat cut. Everything else ran clean (cards legible first try, Short pipeline correct).

**What Claude contributed, and what I did with it.**
* Mine: the ticket (the gap, the two roles, the audit column, and every security decision
  — the table rename, no default secret, sessionStorage, the dummy hash and identical
  error), and the neutral framing.
* Claude's: built the reel under DOUBLE-CHECK with every figure taken verbatim from my PR
  (401/403/200, require_analyst endpoints, app_users columns, reviewed_by), kept the two
  out-of-scope branch items (settings.require, crontab) *out* so the reel stays one ticket,
  trimmed to fit the cap without dropping a beat, and ran PROOF (8/12, gate PASS) — flagging
  B01→verdict ("the split hid the page, not the lock") as the transferable moment and B04
  as the one beat dense enough to split in a longer cut.

**What I understand now, and what I still do not.**
* Understood: the view/act distinction from the dashboards reel was only half the fix.
  Hiding the control is UI; the actual control is auth on the endpoint plus attribution on
  the action. Both halves, or neither counts.
* Still open (follow-ups I filed): rate-limit `/auth/login`, surface `reviewed_by` in the
  reviewer UI and brief history, and serve the API over TLS in any deployed environment.
