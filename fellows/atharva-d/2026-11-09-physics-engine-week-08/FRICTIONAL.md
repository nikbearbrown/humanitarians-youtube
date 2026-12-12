# Physics Engine — Week 08

## 2026-11-09 to 2026-11-15 — Polish, problem-history page attempt, hard meeting with Nik
*Written 2026-11-16*

Hours Worked - 32

Planned (mid-point roadmap): Problem history page; search and filter by topic and badge; 'find similar problems' UI with Shailly; integration tests.

**What I worked on**
- Frontend polish: `EmptyState` component, `RouteErrorPage` (replaces React Router's default crash screen), `Skeleton`/`ResultSkeleton` loading states with reduced-motion support.
- `useRole` hook and `/me` API wiring to show or hide admin-only UI, with tests.
- Merged Shailly's branch (her `/me`, `admin_list_users`, `set_user_role` endpoints) as she asked.
- Started the problem-history page on top of her `problems_log` table.
- Weekly meeting with Prof. Nik, Prof. Sri and Jash attended.

**What I tried, and what I expected**
- Expected the history page to be a per-student 'my past problems' page.
- Expected to explain my own pipeline in the meeting without trouble.

**Where it resisted, and what I did next**
- `problems_log` has no user ID by design (de-identified, admin-read-only, tied to the open Q6 privacy question). A per-student history page is impossible with this table; only an admin view is.
- My test account showed role 'user' when Shailly said it should be 'admin'. Checked the `/me` response, then the `profiles` table: the problem was server/data side, not my code. Sent it back to Shailly instead of patching the frontend.
- TypeScript strict-mode build error in the `useRole` tests. Fixed.
- In the meeting I could not explain my own pipeline clearly. I contradicted myself ('Yeah. No, this is done by Python libraries'), said I wasn't sure what the code maps, and said answers were 'already predefined', which sounded like dataset answers leak into the solver.
- Facing the numbers afterwards: the engine answered 0 of 26 UGPhysics Electromagnetism problems (17 no matching card or missing values, 8 failed parsing). It never gave a wrong answer, but it gave almost no answers. 'The engine works' only holds for the 16-problem high-school golden set.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude wrote the polish components, the `useRole` hook and tests. I ran build, test and lint.

**What I understand now, and what I still don't**
- Understand: dataset answers must never reach the solver or the plot. 
- Understand: writing formula cards by hand doesn't scale to 1,200 problems in the weeks left.
- Open: is the engine replaced, or kept as one tool inside the skills approach?
- Open: Q6 still not confirmed; role mismatch with Shailly.

**Evidence**
- https://github.com/jashshah127/humanitariansai branch `feature-atharva`: `frontend/src/` (EmptyState, RouteErrorPage, Skeleton, useRole)
