# Frictional log — security review response

Dated entries, appended as the work happened. Earlier entries are never rewritten.

## 2026-11-05 — the header that would have broken the launch

What I expected: the review's framing point would be a documentation problem. The
document says we send `X-Frame-Options: SAMEORIGIN`, so the obvious fix was to
write down that launches open in a new window and move on.

What resisted: the configuration does apply that header to every app page, and the
callback redirects to the sign-in page, which is an app page. Canvas frames a tool
from the platform's own origin. So an iframe placement would have reached sign-in
and rendered nothing. My launches worked because of how I had been opening them,
not because the configuration was right, and I had no way of knowing the difference
from the evidence I had.

What I did: removed the header, since it cannot name a list of permitted parents,
and replaced it with a `frame-ancestors` directive built from an environment
variable. With nothing configured it resolves to `'self'`, which is what the old
header gave, so nothing regresses.

What I take from it: "verified end to end" meant verified in the one placement I
happened to use. A reviewer reading the document could not have caught this either.
It took reading the configuration next to the redirect target.

## 2026-11-05 — the fallback that made the signature optional

What I expected: the review's question about token lifetime was about the twenty
four hours.

What happened: reading the verifier to answer it, the signature check sits in a
`try` with a `catch` that base64-decodes the payload and carries on. Anything that
fails verification is accepted as long as it decodes. A token naming any user id
would pass, and access would then be evaluated for that user. The issuer had the
matching half: with no secret configured it produced an unsigned token rather than
refusing. The document, meanwhile, described the tokens as signed.

What I did: required the signature on both ends and made a missing secret a 503
rather than a degraded mode. I had already listed this fallback as an open defect
in the renewal request, which means I knew about it and shipped a document that
described the system as though it were already fixed.

What I take from it: an open defect I have written down is still an open defect in
the document's claims. Next time the document gets a line saying what is not yet
fixed, in the same pass that files the defect.

## 2026-11-05 — the data I had not inventoried

What I expected: the review's point about conversation history would be answered by
saying it lives in the textbook application, outside the Hub this document covers.

What happened: it does not. `chat_memory_turns` is in the Hub's own database and
holds the full text of every student question and every assistant reply, with no
expiry. `learner_profiles` sits next to it mapping the conversation identifier to
the Clerk user id. Neither had row level security. I had written a document that
inventories launch claims down to the deployment id and omits the most sensitive
table in the schema, because I went looking for tables named after LTI and these
are not.

What I did: enabled row level security on both, added them to the inventory, the
retention table and the coverage statement, and said plainly that no expiry is set.

What I take from it: the data inventory has to come from the schema, not from the
part of the schema the document is about.

Claude's contribution: ran the verification pass across the thirteen points, wrote
the four fixes and version 2 of the document. The first pass told me there were no
conversation tables in the Hub at all, which was wrong because it had searched for
the wrong table name, and it said so when I pushed back. The decision not to
consolidate the three role allow lists in the same pass was mine: it changes
authorization behaviour on paths I have not tested, and it belongs in its own
change.
