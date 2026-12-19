# FRICTIONAL — Accuracy Is Lying to You

*Draft written from the build session. Edit into your own voice before relying
on it; the facts are accurate, the framing is a starting point.*

---

## 2026-09-18 — the first video, and mostly not about the video

**What I tried and expected.** I expected to clone the toolkit, run the setup
script, and start authoring. I budgeted most of the day for writing.

**Where it resisted.** The toolkit did not run at all on Windows. `./setup`
reported 7/7 features green and then nothing could render. Working through it
took the bulk of the session and turned up seven distinct faults — three
Windows-only (an ffmpeg filter path destroyed by backslashes, text I/O falling
back to a legacy codepage, `npx` invisible to Python's subprocess because it is
a `.cmd` shim), and — more interesting — **two that were broken on every
platform**. The toolkit's own end-to-end smoke test could never have passed for
anyone: the test fixture declared a slug its own validator rejects.

That reframed the day. I had assumed I was the problem because I was on
Windows. Half the time I was not.

**What Claude contributed, and what I accepted or changed.** Claude did the
diagnosis and the fixes; I made the calls on scope. I accepted fixing all of
them rather than working around them, and accepted keeping a bug ledger with
full reproduction detail rather than a summary. I rejected its first instinct
to patch 49 encoding call sites individually — we used a one-line entry-point
fix and recorded the remaining exposure as a known limitation instead of
pretending it was closed.

**On the video itself.** The plan was to build the argument on a famous 1978
study. The paper is paywalled and the widely-quoted figures — participant
counts, the 18% correct rate — trace only to blog restatements. I cut them.
The reel now runs on arithmetic the viewer can check on screen, which is a
better video anyway. `SOURCES.md` records what was cut and why.

**What is understood now.** In this toolkit the dangerous failures are silent.
A crash tells you. A component quietly rendering placeholder text does not —
one beat shipped "Verdict / Evidence line one" from a scene's default props and
looked entirely deliberate. Verifying by looking at frames is not optional
here.

**Still open.** The `ai-explainer` skill and `OUTRO-LOCK.md` contradict each
other on which outro a non-Bear channel should use. I followed the lock, the
lint still complains, and I left it unfixed rather than guess at the owner's
intent.

---

## 2026-09-25 — a false citation, found late

**Where it resisted.** A week later, while building the next pair, I found that
`WantQuote` — a generic-looking pull-quote scene — had a citation hardcoded
into its body with no prop controlling it. Every reel that reused it published
*"Data: Anthropic, What 81,000 People Want from AI (2026)"*. This video was one
of them. It had already been staged as a deliverable.

**What I did.** Made the line a prop defaulting to empty, checked the
consumer index first to be sure nothing else depended on it, re-rendered the
affected beat, and re-mastered. Verified by cropping the frame region rather
than trusting the fix.

**What is understood now.** This is the second component to silently ship
content I never wrote. A scene's *name and props* are not evidence that it is
generic. Grep the body for literal strings before reusing anything.

**Uncomfortable, and worth writing down.** This video argues for cutting
unverifiable claims — and it nearly shipped with an invented source attached.
The argument and the artifact disagreed, and I did not notice for a week.

---

## 2026-09-28 — a stale copy of the old cut

**Where it resisted.** A routine parity check across dates found this folder
229 MB when its siblings were ~65 MB, and holding an `mp4/` archive copy that
predated the citation fix. A frame grab confirmed the false citation was still
in it. Same filename as the good master, one directory down.

**What is understood now.** `compile.py` writes an archive to `mp4/`;
`./art final` writes the master elsewhere. **A re-master does not refresh the
archive.** Fixing a video does not fix every copy of it. Recorded as
authoring-gotcha A8, and `mp4/` is now deleted during cleanup.
