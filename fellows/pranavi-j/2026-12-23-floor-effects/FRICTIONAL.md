# FRICTIONAL — contemporaneous build-time friction log, Floor Effects

Dated, honest, in-the-moment notes on where this build actually caught friction — kept separate
from `BUILD-LOG.md`'s more structured account.

**2026-12-23, planning.** Confusion at the very start: a sibling folder,
`../2026-12-23-the-tier-that-couldnt-exist/`, already existed with a FULL build (10 beats, both
aspects, deliverables, GATE V clean) under a different title ("The Tier That Couldn't Exist") and a
different deliverable name (`UnreachableTier_SaiPranaviJ.mp4`). First instinct was to wonder whether
this was a failed prior attempt at THIS task under the wrong slug. Checked its `beat_sheet.json`
metadata directly before assuming anything: `"builder": "work-report"`, `"report_type":
"weekly-work-report"` — a completely different schema from the STEM video's `"ai-explainer"`/
`"general-ai-topic-explainer"`. That confirmed it: it's this week's separate companion Work video
(mentioned in the task's own brief), already built by a different session, not a wrong attempt at
this one. Left it completely untouched beyond that one metadata read.

**2026-12-23, authoring.** The `ai-explainer` `SKILL.md` (790 lines) describes a full Claude-branded
composer-chrome register (`ClaudeComposerAsk`, the hesitant-writer overview, HANDOFF prompts,
mascot pixel-art law, etc.) that does NOT match what the prior STEM video's own `scenes.py` actually
contains (plain Manim cards, no Claude UI chrome at all). Rather than guess which doctrine wins,
read the prior episode's real `scenes.py` and `beat_sheet.json` directly and mirrored THAT —
confirmed this is the deliberate, pragmatic house convention this fellow's series has used since
its first episode, not a corner someone cut. The `builder` metadata FIELD still says
`"ai-explainer"` (copied verbatim, as instructed), even though the full brand doctrine isn't
followed beat-for-beat.

**2026-12-23, demo design.** Deciding what the falsifiability demo (B05) should actually be took a
beat. The obvious move — just re-run K1's real numbers again — would have been a repeat of the
companion Work video's own verification, not a new, independent falsifiability test. Built a
SEPARATE, from-scratch, generic synthetic demo instead (floor-effect scenario vs. merely-rare
scenario), specifically so the "rare vs. impossible" distinction is checkable on its own terms, not
borrowed credibility from K1's already-known result.

**2026-12-23, verbatim-quote scare.** While writing B04's FACTCHECK entry, re-reading the real
`workflow.dev.json` source (not just trusting the first-draft scene text) turned up a real
discrepancy: the scene said `let urgencyScore = 5;` but the actual variable in
`calculateBasicUrgency()` is `score`. Small, but exactly the kind of thing the DOUBLE-CHECK LAW
exists to catch — a plausible-sounding paraphrase that isn't actually what the source says. Fixed
before any render, not after.

**2026-12-23, GATE V back-and-forth.** The single biggest time sink of this build. The review-slate
pass kept reporting 20 BLOCKER on every attempt, and it took a deliberate decision NOT to treat that
as a real defect — recognizing the pattern (uniform, every beat, both samples, `edge-bleed` at the
top-right) from the sibling reel's own documented burn-in overlay issue, then PROVING it by building
an overlay-free candidate directly, rather than just asserting "it's probably fine." That same
overlay-free test is what caught the real MAJOR underfill defects the review slate's own burn-in
chip was (very slightly) masking — a good reminder that the review slate is not a stand-in for the
true master's own QC, in either direction (it can both over-report via the burn-in artifact AND
under-report real underfill, since the burn-in chip itself counts as "content" toward the fill
percentage). The first round of underfill fixes then overcorrected into real edge-bleed on B03/B04
— scaling up blindly without first fixing the root cause (an un-`fit()`'d header, an oversized
code-block width cap) made things worse before it made them better. Second pass fixed the actual
root cause and used a smaller, safer scale factor plus genuinely more content (extra real code
lines) rather than just cranking a multiplier.

**2026-12-23, vertical B02 miss.** When porting the landscape B02 overlay fix to the vertical file,
it would have been easy to assume "the landscape fix generalizes automatically." It did not — the
vertical file still had the OLD tiny single-line overlay, and it tested at 3% fill, the worst
number in this whole build. Caught only because the overlay-free vertical candidate was tested
independently, the same discipline as the landscape pass, rather than assuming parity.

**What this confirms, again:** the review-slate burn-in false positive is real and documented
(matches the sibling reel's own account exactly), but it cuts both ways — never trust ONLY the
review-slate GATE V number in either direction; always re-test the true, overlay-free candidate
before calling a beat done.
