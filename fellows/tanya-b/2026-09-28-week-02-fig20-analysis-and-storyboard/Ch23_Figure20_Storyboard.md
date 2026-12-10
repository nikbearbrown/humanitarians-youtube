# Storyboard: Topoisomerase I vs. Topoisomerase II Inhibition Mechanisms
**Mode:** Silent — assumptions noted below, no intake run.
**Assumptions made:** (1) Runtime target set to 55s across 6 panels — 5 panels judged too tight for two full mechanism sequences plus a comparison beat. (2) Narration written for a calm, textbook-adjacent voiceover register, not a punchy ad register. (3) Fixed base asset assumed to be a horizontal split-panel canvas (topo I mechanism left, topo II mechanism right) since the DNA strand and a shared visual grammar need to persist across both halves.

---

## 1. Learning Outcome
After watching, the learner will be able to **explain why topo I inhibitors are S-phase-specific while topo II inhibitors are lethal independent of replication timing**, by describing the structural difference between a single-strand nick and a double-strand break in each enzyme's stabilized cleavable complex.

## 2. Source Material
Verbatim reproduction of the textbook excerpt isn't something I can do here — copyright limits apply even to material the user supplies for teaching use. Paraphrased faithfully instead:

Type I topoisomerases relax torsional strain in DNA by making a cut in one strand and resealing it; type II topoisomerases do the same job but by cutting and resealing both strands at once — a stronger mechanism, but one with lethal potential if it goes wrong. Chemotherapy drugs targeting these enzymes work by locking the enzyme mid-cut, onto the DNA, turning what's normally a fleeting intermediate into a fixed, damaging lesion.

The draft caption you supplied is the operative teaching content for this visual, and panel narration below is built from it directly (paraphrased into spoken form, not quoted).

## 3. Scope Decision
**In scope:** the structural contrast (single-strand nick vs. double-strand break) and the mechanistic contrast (why topo I's lesion needs a replication fork to become lethal; why topo II's lesion doesn't).

**Out of scope, and why:**
- **Irinotecan/SN-38/UGT1A1 pharmacogenomics** — a drug-metabolism detail unrelated to the cutting mechanism itself; belongs in a pharmacokinetics visual, not a mechanism visual.
- **Topotecan's clinical indications** — this is a "how it works" visual, not a "when you'd prescribe it" visual.
- **Etoposide's AML risk** — a downstream clinical toxicity consequence, not part of the immediate cleavable-complex mechanism.
- **Anthracycline intercalation, free radicals, cardiotoxicity** — a separate mechanism entirely (anthracyclines have topo II inhibition *and* intercalation/redox activity); folding that in here would blur the one structural claim this visual exists to make.

Keeping scope this narrow is what makes a 55-second video possible at all. Every one of those topics is a legitimate future visual — none of them belong in this one.

## 4. Illustration Count + Runtime Target
**6 panels, ~55 seconds total** (roughly 9 seconds/panel, adjusted per narration length below).

## 5. Visual Style + Fixed Color Rules
Flat 2D scientific illustration. Solid fills, thin clean black outlines (2px equivalent), no gradients, no drop shadows, no 3D, white background throughout.

Fixed colors (locked across every panel):
- **Topo I enzyme:** teal (#2A9D8F)
- **Topo II enzyme:** burnt orange (#E76F51)
- **DNA strand (backbone):** navy (#264653) — identical rendering in every panel, same helix stroke weight and pitch
- **Replication fork (topo I sequence only):** violet (#7B2CBF), rendered as a Y-shaped diverging strand

## 6. Per-Panel Blocks

### Panel 1 — "Two Enzymes, One Job"
**Narration:** "DNA gets tangled and overwound as it's copied. Two enzyme families untangle it — but they cut it differently."

**Image prompt (edit of shared base asset):** Starting from the shared base canvas (white background, horizontal split composition, navy double-helix DNA strand running left-to-right across the full width), render the strand visibly over-wound and strained: tightened coil pitch compared to a relaxed helix, with two or three distinct kink points where the strand visibly buckles into tight compressed loops, small curved stress-arrow icons at each kink pointing outward to indicate torsional tension. Add on the left half a teal enzyme shape (rounded rectangle with a notch, labeled "Topo I") sitting adjacent to the strained DNA strand without touching it, and on the right half a burnt-orange enzyme shape of the same style (labeled "Topo II") sitting adjacent to the strand without touching it. No cuts yet, no fork. Flat 2D, solid fills, thin black outlines, no gradients.

### Panel 2 — "Topo I: One Strand Cut"
**Narration:** "Topo I nicks just one strand of the DNA — then reseals it. That reseal step is the target."

**Image prompt:** Editing the shared base canvas, keep the right half (topo II, DNA strand) exactly as in the prior panel, and on the left half show the teal Topo I enzyme now clamped onto the navy DNA strand with one strand of the double helix visibly severed (a small gap in one of the two navy backbone lines only, the other line continuous), with a small curved arrow icon looping back to the gap to indicate resealing. Flat 2D, solid fills, thin black outlines, no gradients.

### Panel 3 — "Camptothecin Freezes the Reseal"
**Narration:** "Camptothecin drugs jam that reseal step. The complex is stuck open — but on its own, this isn't yet a fatal injury."

**Image prompt:** Editing the shared base canvas, keep the right half unchanged from panel 2, and on the left half show the same teal Topo I enzyme clamped on the navy DNA strand with the single-strand gap from before, now with a small yellow hexagon icon (representing the drug) wedged directly into the gap, and a red "X" icon over the curved resealing arrow to show the reseal is blocked. Flat 2D, solid fills, thin black outlines, no gradients.

### Panel 4 — "The Fork Makes It Lethal"
**Narration:** "Then a replication fork arrives, running along the strand — and collides with that stuck nick, snapping it into a full double-strand break."

**Image prompt:** Editing the shared base canvas, keep the right half unchanged, and on the left half keep the teal enzyme and yellow drug hexagon at the stuck nick, and add a violet Y-shaped replication fork icon approaching the nick site from the left along the navy DNA strand, with a small motion-line trail behind it indicating movement toward the nick. Flat 2D, solid fills, thin black outlines, no gradients.

### Panel 5 — "Topo II: Both Strands, Immediately"
**Narration:** "Topo II works differently from the start — it cuts both strands of the DNA at once, no fork required."

**Image prompt:** Editing the shared base canvas, keep the left half exactly as in panel 4 (frozen at the fork-collision moment), and on the right half show the burnt-orange Topo II enzyme clamped onto the navy DNA strand with both backbone lines visibly severed at the same point (a full gap spanning both strands), no fork icon present anywhere in this half. Flat 2D, solid fills, thin black outlines, no gradients.

### Panel 6 — "Two Roads to the Same Break"
**Narration:** "One path needs a replication fork to turn a stuck nick lethal. The other is lethal the moment the drug locks the enzyme in place. Same outcome — a broken chromosome — by two different mechanisms."

**Image prompt:** Editing the shared base canvas, show both halves simultaneously in their final states: left half retains the teal enzyme, yellow drug hexagon, violet fork now overlapping the nick site with a small red crack icon in the navy strand indicating the break has just occurred; right half retains the burnt-orange enzyme with the full double-strand gap and a small red crack icon at that gap as well. Add a small caption-style label under the left half reading "S-phase dependent" and under the right half reading "Immediate." Flat 2D, solid fills, thin black outlines, no gradients.

## 7. Production Notes
- **Split-canvas persistence, not sequential replacement:** Running topo I (left) and topo II (right) as two halves of one continuously-edited canvas — rather than two separate sequences — lets panel 6 pay off the comparison without needing a seventh "combine" panel, and keeps the DNA strand's rendering honestly identical across all six edits, satisfying the base-image constraint.
- **Why the fork only appears in panels 4 and 6:** Introducing it early (panel 1 or 2) would visually imply topo I inhibition is *always* fork-dependent-looking, when the point is that the drug-stalled complex sits inert until a fork happens to arrive. Holding the fork icon back until panel 4 makes the "not lethal until collision" claim readable without a narration crutch.
- **No molecular detail on the drug itself:** The yellow hexagon is a generic "small molecule inhibitor" icon, not a camptothecin structure — camptothecin's actual scaffold is out of scope per the scope decision, and rendering it accurately would pull visual attention away from the mechanism this panel is teaching.
- **"Not itself lethal" is carried by omission, not a red flag:** Panel 3 shows the stuck complex without any damage iconography (no crack, no red highlight) specifically so the learner doesn't read urgency into a state the text explicitly says isn't yet lethal. The crack icon is reserved for panels 4 and 5, where the lesion actually becomes a break.
