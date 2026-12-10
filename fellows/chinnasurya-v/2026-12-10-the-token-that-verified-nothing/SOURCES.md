# SOURCES — The Token That Verified Nothing

## Narration

Written for this reel. Spoken verbatim by Kokoro (`am_onyx`) with no
paraphrasing at synthesis time; `script.md` is the text of record.

The speaker self-identifies as Surya in B00, which is the script's own line and
the same identification used across this series.

## Claims and where they come from

The full table is in `FACTCHECK.md`, one row per on-camera claim. In summary:

**From the codebase** (`Medhavy/medhavi-hub`, branch `feature/lti-integration`):
the access verification route and its removed base64 fallback, the token issuing
route, the payload field names, the 503 on a missing secret, and the rejection
on signature failure.

**From specifications:** RFC 7519 §3 for the structure of a JWT and the fact
that a payload is encoded rather than encrypted; RFC 7515 for the signature.

**From the security review:** the finding itself, which came from reading the
route during the review rather than from an incident.

## Deliberately not claimed

The reel does not assert that the path was discovered or exploited, does not
describe production impact, and does not claim that forging a signature is
feasible. B06 attributes a motive to past code; the narration is hedged to what
the code comment supports and `FACTCHECK.md` marks that row as partly evidenced.

## Invented values

**None.** No token, payload, secret, user identifier or hostname appears in any
frame. Where a token payload is shown it uses the real field names with generic
placeholders in angle brackets: `<any user>`, `<any book>`.

## Generative content

None. No image or video model produced any frame. Every visual is drawn
procedurally with Pillow. See `PROMPTS.md`.
