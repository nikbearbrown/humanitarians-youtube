# Narration — Why LLM Repeatability Needs More Than One Metric

## B00 — OPEN

If an AI recommends Apple in two separate runs, was the answer repeated? Maybe—but the product, position, preference, and explanation could still be different. I’m Karishma, with Humanitarians AI.

## B01 — METRIC ONE

The first layer is brand presence: did the response explicitly recommend the brand at least once? This is a useful response-level measure, but it ignores which product appeared and how the answer presented it.

## B02 — METRIC TWO

The second layer is first-listed position. It captures which recommendation appears first, but presentation order is not automatically preference rank. A response may list one product first and conclude in favor of another.

## B03 — METRIC THREE

The third layer is explicit preference. Look for phrases such as best overall, top choice, or my recommendation. Preserve the answer’s wording instead of inferring a winner from layout alone.

## B04 — METRIC FOUR

The fourth layer is rationale alignment: does the explanation address the user’s stated needs? A developer answer might discuss memory and containers. A creative answer might discuss display quality and GPUs. An enterprise answer might discuss security and support.

## B05 — WHY THE LAYERS MATTER

Two runs can match on brand presence while differing at every other layer. Both may mention Apple, but recommend different MacBooks, present them in different positions, choose different overall winners, or justify them for different reasons.

## B06 — MADISON EXAMPLE

In Madison’s two-round mini-pilot, Apple, Lenovo, and Dell had identical response-level frequencies across rounds. Yet some other brands changed, first-listed positions shifted slightly, and individual product lists were not identical.

## B07 — MULTI-BRAND ANSWERS

One response can recommend several brands, so brand-presence percentages do not need to total one hundred percent. Calling them market share would misrepresent what was measured.

## B08 — YOUR TURN

Take two answers to the same product question and create four columns: brand present, first listed, explicit preference, and rationale aligned. Compare each layer separately before deciding whether the answers are consistent.

## B09 — CLOSE

Repeatability is not one score. It is a profile of what stayed stable, what changed, and which part of the answer you measured. I’m Karishma, with Humanitarians AI.
