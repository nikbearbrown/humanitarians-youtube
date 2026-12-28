# FACTCHECK — Why AI Agents Need a Different Kind of Error Message

**Lightweight pass** (per `metadata.source`): this reel describes a
general software/UX design-practice argument about AI agent error
messaging, without naming any specific real company, product, or
incident. No statistic is cited.

## Claims audited

1. **"Traditional software errors are simple, because the action itself
   was simple... a function runs, and it either succeeds or it
   fails... you get a stack trace"** — a standard, widely understood
   description of conventional single-function error handling in
   software engineering. Not attributed to any specific company or
   product.
2. **"An AI agent doesn't do one thing — it does a sequence... each of
   those is its own small action, chained together, and each one can
   succeed or fail independently"** — a standard, well-documented
   description of how agentic/multi-step AI systems operate (tool-calling
   agents executing sequences of sub-actions). Not a claim about any
   specific company's implementation.
3. **"A good agent error needs to say what it was trying to accomplish,
   how far it got, which steps completed, and what state things are in
   right now"** — a design-practice recommendation the reel is making
   (its own thesis), not an empirical/factual claim requiring external
   sourcing.
4. **"If you don't know what already succeeded, retrying blindly becomes
   genuinely dangerous... duplicating something that already went
   through"** — a straightforward logical consequence of retrying a
   multi-step process without state information (e.g. re-sending an
   email, re-booking a flight). A well-understood failure mode in
   distributed-systems/idempotency discussions generally, not an
   empirical claim about a specific product.
5. **"'Error: operation failed' tells you absolutely nothing useful...
   'I checked your calendar and drafted the email, but sending failed —
   nothing was sent, it's safe to retry'"** — illustrative, hypothetical
   example text written for this reel, not a quotation from any real
   product's actual error message.
6. **"A good agent error isn't just admitting that something failed... it's
   a status report"** — the reel's takeaway thesis, a design
   recommendation, not a factual claim requiring a citation.

## Verdict

**PASS.** No real company, product, or incident is named or implied
anywhere in the script. The calendar/email example is explicitly generic
and hypothetical, used consistently as an illustrative running thread
rather than a reference to any specific real agent. DOUBLE-CHECK LAW and
NO-SOURCE-NO-VERDICT are satisfied — nothing in the script requires
external sourcing.
