# Legal Drift: Which Contract Changes Matter — Narration Draft

## B00A — Presenter intro
Hi, I'm Aishwarya from the Humanitarians AI team.
This video covers Legal Drift, a tool that compares two versions of a contract, finds every clause that changed, and flags which changes carry legal risk.

## B00 — Cold open
A revised contract comes back with a note: just a few small edits. A redline shows every change, including the commas. It doesn't tell you which of those edits move liability onto you.

## B01 — What it does
You give Legal Drift the old version and the new one. It returns a JSON report with one entry per change: the section, the old and new text, whether the clause was added, removed, modified or moved, and a risk level of high, medium or low. Each entry also names a category, explains why the change matters, says which party it hurts, and suggests what to push back on.

## B02 — The diff runs without a model
The first half needs no AI. The tool splits each version into clauses, then matches them by content, not by section number. That matters, because one inserted section renumbers everything after it. In the sample contract, a new section and one moved clause renumber six others. The diff still finds exactly ten real changes, and stays silent about the renumbering. Only one clause is reported as moved: force majeure, because its order actually changed. This step is free and runs offline.

## B03 — Claude reads only what changed
The second half sends only the changed clauses to Claude, in one request, with a rubric. High means rights or exposure shift, like liability caps, indemnities or governing law. Medium means business terms, like payment timing or notice periods. Low means wording. The reply has to match a fixed schema, so it's checked before it's used, not scraped out of free text.

## B04 — The first real run
On the sample contract, one request used about four thousand tokens in and two thousand out. It rated five changes high, two medium and three low, which matches the levels I planted. Two answers went past a plain diff. It rated the payment change high, not because fifteen days is shorter than thirty, but because the customer's right to dispute an invoice disappeared. And it connected three separate edits: a smaller liability cap, a narrower confidentiality definition and a new data-use clause together leave the customer with much less recourse after a data breach.

## B05 — Where it falls short
This run proves the pipeline works end to end. It doesn't prove the ratings are reliable: it's one fictional contract, with changes I planted myself, and I knew the answers. The tool reads only plain text, keeps lettered sub-items inside their parent clause, and treats a clause that was heavily rewritten and renumbered as one removal plus one addition. It also sends contract text to an outside API. And a risk level is a model's judgement, not legal advice. Its job is to tell a reviewer where to look first.

## B06 — Handoff
Your turn. Paste this into Claude: "Here are two versions of a policy I've agreed to. List only the changes that shift rights or obligations, and quote the old and new wording for each." Try it on a terms-of-service update you clicked through without reading. Then check one answer yourself against the full text. That one check tells you more about trusting the tool than any score.

## B07 — Outro
Legal Drift. Built with Claude, for Humanitarians AI.
