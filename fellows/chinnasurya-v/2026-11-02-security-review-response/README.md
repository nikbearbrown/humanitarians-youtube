# Security Review Response

Written work, not a video. The security and data handling document went to
Professor Brown on 15 October. It came back with a summary, two things it called
strong, and thirteen gaps a reviewer would be likely to flag. This folder covers
what I checked in the code against those thirteen, what the check turned up that
the review had not, the fixes, and version 2 of the document.

| | |
|---|---|
| Period | From 1 November 2026, weeks 1 and 2 of the agreement |
| Repository | `Medhavy/medhavi-hub`, private to the Medhavy organisation |
| Branch | `security/review-followups`, off `feature/lti-integration` |
| Document | Version 2 sent privately. Neither version is in this repository |

## How I worked through it

Each of the thirteen was treated as a claim to check against the code rather than
a comment to answer in prose. Seven needed a verification pass before the document
could say anything honest: the framing headers, token re-verification, the role
allow list, what the launch audit record actually is, what PostHog is configured to
send, what row level security covers, and where AI conversation history is stored.

The review was right on all thirteen. On four of them it was right for a reason it
could not have known, because the underlying problem is in code it had not seen.

## What the check found

| Finding | Where | Status |
|---|---|---|
| `X-Frame-Options: SAMEORIGIN` on every app page, including the sign-in page the callback redirects to. Canvas frames from the platform origin, so an iframe launch would have died there. The launches I had tested opened in a new window. | `next.config.js` | Fixed |
| The access-token verifier fell back to base64-decoding the payload whenever signature verification threw, so a hand-crafted token naming any user id was accepted and access was then evaluated for that user | `app/api/access/verify/route.ts` | Fixed |
| The matching half: with no signing secret configured, the issuer produced an unsigned base64 token rather than failing | `app/api/access/generate-token/route.ts` | Fixed |
| An unauthenticated endpoint that fabricated a launch, created or updated a real Clerk user, and returned an access token in a query parameter, with no environment gate | `app/api/test-canvas-auth/route.ts` | Fixed |
| Its token signer fell back to a literal `'fallback-secret'` when no secret was configured | `lib/lti-user-sync.ts` | Fixed |
| One role path still matched with `includes()` rather than the exact final-segment allow list used everywhere else | `lib/lti-user-sync.ts` | Fixed |
| AI conversation history, the full text of every question and reply, held in the Hub's own database with no row level security and no expiry, and a profile table mapping the conversation identifier to the Clerk user id | `db-migrations/03_chat_memory_profiles.sql` | Row level security added, migration not yet applied |
| The record the document called a launch audit entry is a session row that expires in one hour and is deleted by a cleanup function. It is not an audit trail. | `db-migrations/02_lti_multi_tenant_schema.sql` | Corrected in the document |
| PostHog person properties carry name and email, and events are attributed per person, including AI chat messages. The document said "usage events". | `app/api/analytics/posthog/route.ts` | Corrected in the document |
| Three code paths each carry their own copy of the instructor role allow list and the copies differ | `lti-auth-bridge.ts`, `lti-v1-oauth.ts`, `lti-user-sync.ts` | Open, stated in the document |

Two claims survived the check unchanged. Row level security really is on all
eleven LTI tables, eight in migration 05 and three in migration 03. Token
re-verification really does re-evaluate current access rather than only the
signature: it checks the Clerk user still exists and is not banned, that the token
predates no logout, and the user's access to that textbook as it stands at the
time of the call.

## The fixes

| Commit | Change |
|---|---|
| `741c890` | Framing moved from `X-Frame-Options` to a CSP `frame-ancestors` directive built from `LTI_FRAME_ANCESTORS`, so the named Canvas origins can frame the Hub. Four tests cover it. |
| `36c77de` | Signature required on both issuing and verifying an access token. A missing secret returns 503 instead of degrading to an unsigned mode. |
| `ad3ef21` | Simulated-launch endpoint returns 404 outside development, the literal signing fallback removed, and the last substring role match replaced with the allow list. |
| `2bc60fd` | Row level security on `chat_memory_turns` and `learner_profiles`, same service-role-only model as migration 05. |

Thirty tests pass. The branch is not pushed.

## Version 2 of the document

Fourteen changes, listed in the document's own last section so a reviewer can see
what moved. The substantive ones: AI conversation history added to the data
inventory, the retention table and the row level security coverage; the row level
security description rewritten to say policies are service-role only and
default-deny while per-user scope is enforced in application code; the OpenAI
no-identifiers claim qualified for free-form question text and the thirty day
abuse-monitoring retention stated; the launch audit claim corrected; a FERPA
section covering school official status and the absent data processing agreement
and incident response plan; a deletion table stating which copies a request does
not reach; and recovery objectives, restore drills and the backup retention window
stated as undefined or unconfirmed.

## Still unresolved

Four things cannot be settled from the code and are waiting on people with access
I do not have: the Supabase plan tier and its backup retention window, whether a
restore has ever been tested, whether branch protection is enabled on `main` and
`development`, and whether a zero retention agreement is in place with OpenAI.
Until they come back the document says they are unconfirmed rather than guessing.

The migration adding row level security to the chat memory tables is written but
has not been applied to the dev database.
