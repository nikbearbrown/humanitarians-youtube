# Final Report — Canvas LTI Integration

**Date:** 13 December 2026
**Period:** 2 November – 13 December 2026
**Documentation:** [`medhavy-2.0/09-canvas-lti-integration.md`](https://github.com/Medhavy/medhavi-hub/blob/main/medhavy-2.0/09-canvas-lti-integration.md)
**Branch:** [`feature/lti-integration`](https://github.com/Medhavy/medhavi-hub/tree/feature/lti-integration)

## Summary

The Canvas LTI 1.3 launch works end to end against a local Docker Canvas. All
integration code is on `feature/lti-integration`; it is not merged to `main` and
not deployed. Setup, architecture and troubleshooting are in the documentation
linked above.

## Work completed

**Security fixes** (from the security review, 5 November):

| Commit | Change |
|---|---|
| `741c890` | Replaced `X-Frame-Options` with CSP `frame-ancestors` (`LTI_FRAME_ANCESTORS`) so Canvas can embed the Hub |
| `36c77de` | Access tokens require a verified signature; removed the unsigned-token fallback |
| `ad3ef21` | Test launch endpoint disabled outside development; removed hardcoded signing fallback; last substring role check replaced with the allow list |
| `2bc60fd` | Row level security on `chat_memory_turns` and `learner_profiles` (`06_chat_memory_rls.sql`) |

**Documentation:** [`09-canvas-lti-integration.md`](https://github.com/Medhavy/medhavi-hub/blob/main/medhavy-2.0/09-canvas-lti-integration.md) added to `main` on 10 December.

**Tooling:** `scripts/register-local-canvas.mjs` and `scripts/register-deployment.mjs`
register Canvas platforms and deployments in the database (`f145a23`).

## Branch status

| Branch | State |
|---|---|
| `main` | No LTI code |
| `development` | LTI implementation without the security fixes |
| `feature/lti-integration` | LTI implementation with the security fixes. 12 ahead / 9 behind `development` |

## Open items

| # | Item | Where to start |
|---|---|---|
| 1 | Instructors get access to all private textbooks | `app/api/access/verify/route.ts` (~line 245): remove the `instructor` bypass so access goes through `getUserAccess()`. Tests: `tests/textbook-access.test.ts` |
| 2 | Instructor role allow list duplicated in three files, and the copies differ | Consolidate `lti-auth-bridge.ts`, `lti-v1-oauth.ts`, `lti-user-sync.ts` into one list. Tests: `tests/lti-roles.test.ts` |
| 3 | Launch records expire after 1 hour; privacy page says 12 months | `02_lti_multi_tenant_schema.sql` vs `app/privacy/page.tsx`. Cleanup `pg_cron` job is commented out |
| 4 | LTI 1.1 launch has no feature flag | `app/api/lti/v1/launch/route.ts`. Gate or remove before production |
| 5 | RLS migrations not applied | Apply `05_lti_multi_tenant_rls.sql` and `06_chat_memory_rls.sql` to each environment |
| 6 | Not tested on a real Canvas | Needs a Developer Key from Northeastern IT. Follow docs §9.8.6–9.8.8, set `LTI_FRAME_ANCESTORS`, verify the iframe launch |
| 7 | Merge to `development` | Rebase first. Retest a launch after merge (headers, token verification and access scope all change). See docs §9.13 |

## Next steps

Start with items 1–3: code-only, no external dependencies. Items 5–7 need
environment access and Canvas admin rights.
