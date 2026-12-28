# PEDAGOGY — Who Can Review? (claude-hai · Vendor Intelligence weekly update, ~2.5min)

**Genre:** weekly project update / changelog (neutral framing). One ticket: role-based
authentication. Direct follow-on to the 2026-10-23 dashboards reel.

**Light throughline (verdict):** hiding a control isn't access control — gate the *action*
at the endpoint, not the view, and make every privileged action name *who* did it.

**Audience (HAI):** followers of the Fellows' build; anyone adding auth to a tool with a
view/act distinction and a human-review step.

## Act structure
- B00 ASK (composer) — I hid the Approve button last week, but the API behind it had no
  auth; anyone with the URL could still approve ✓
- B01 THE GAP (grid) — no auth at all; approve + rewrite endpoints open; the split hid the
  page not the lock; approvals were anonymous (notes + time, no who) ✓
- B02 TWO ROLES (versus) — viewer (search stays open, no login) vs analyst (sign in, can
  review); require_analyst on /review-queue + /review/{brief_id}; 401 / 403 / 200 ✓
- B03 WHO APPROVED (example) — new app_users table + brief_cache.reviewed_by column →
  approvals write the reviewer's email; a log becomes a record ✓
- B04 THE DETAILS (grid) — app_users not users (Supabase search_path trap), no default
  JWT secret, sessionStorage not localStorage, dummy hash + identical error so emails
  don't leak ✓
- B05 verdict · B06 handoff (hidden, or gated? does it name who acted?) · B07 outro ✓
- Body B01–B04 = 4K PIL cards; Claude UI only at B00/B05/B06/B07 (ILLUSTRATE LAW).

## Correctness (DOUBLE-CHECK LAW — verbatim from the creator's PR)
- API had **no authentication**; every endpoint open, including the two that approve /
  rewrite a brief. The prior dashboard split hid the button but not the endpoint.
- Fix: individual accounts, two roles. **Viewing stays public** (search needs no login);
  **review actions require the analyst role.** `require_analyst` applied to `/review-queue`
  and `/review/{brief_id}`. Acceptance: no token → **401**, viewer → **403**, analyst →
  **200**, invalid token → 401.
- Audit gap: `brief_cache` had `review_notes` + `reviewed_at` but **no reviewed_by** —
  approvals anonymous. New `app_users` table (email, password_hash, role, is_active) + new
  `brief_cache.reviewed_by`; approvals now record the reviewer's email.
- Details (the transferable security care):
  - **`app_users`, not `users`** — Supabase provides its own `auth.users` in the same DB;
    a bare `users` resolves via `search_path` to the wrong table (caught during
    verification; renamed while empty).
  - **`JWT_SECRET` has no default** — a hardcoded fallback would make every deployment
    forgeable by anyone who read the source.
  - **Token in `sessionStorage`, not `localStorage`** — expires with the tab, not the
    shared machine.
  - **Dummy password hash on unknown email** + identical message for wrong-password vs
    unknown-email — so timing and copy don't disclose registered addresses.
- Honest limits (said on-screen in the verdict / narration): plain HTTP in dev needs TLS;
  no login rate limiting; two test accounts to remove.
- Out of scope for this reel (the PR flags them as splittable separate concerns, not auth):
  `settings.require()` wired into the four collector entry points, and the `crontab.txt`
  rewrite. Omitted to keep the reel on one ticket.

## PROOF note (genre caveat)
A changelog, not a framework-first explainer — the teaching rubric scores modestly by
design. Production gate: every figure legible (401/403/200; app_users columns; reviewed_by)
and sourced from the creator's own PR. The most transferable moment is the pairing of B01
("the split hid the page, not the lock") with B04 (the security details) under the verdict
"hiding a control isn't access control."

## Narration review (GATE P)
Listen for: is "hiding the button changed the page, not the lock" landed as the real point
(B01)? Is "gate what people can *do*, not what they *see*" landed (B02)? Is the audit gap
(anonymous → named) concrete (B03)? Are the four security details each a real decision with
a reason, not a list (B04)? Are the honest limits stated, not buried?

VERDICT: PASS
