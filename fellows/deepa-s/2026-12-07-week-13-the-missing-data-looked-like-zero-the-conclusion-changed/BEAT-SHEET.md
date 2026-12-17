# Beat Sheet — The Missing Data Looked Like Zero. The Conclusion Changed.

Measured audio is the timing clock. Reporting period: November 30–December 6, 2026. Preparation: December 7, 2026.

## B00 — A blank is not a zero

0.000000–24.291667s · 24.291667s · 583 frames

A dashboard reports an average of twenty percent. The number looks precise, but two of the five observations were never available. Someone filled the blanks with zeros. This is Liam, narrating for Deepa at Humanitarians AI. We will follow a small synthetic dataset through three calculations and show why missing information is not evidence of zero activity.

**On-screen:** A blank is not a zero · Research result: 20% … of what?

**Composition:** Native SVG environment: Research result: 20% … of what? See src/redesign/Worlds.tsx.

**Landscape:** Native 1720×600 diagram environment between separate heading and caption bands.

**Portrait:** Native 950×1140 composition with stacked diagrams; not cropped.

**Animation:** Four-second progressive bar/line reveal, eased scene entry and exit, subtle deterministic group drift; workflow connections pulse. Captions follow measured sentence intervals. Final scene remains visible.

**Transition:** Eased 0.32s entry, 0.20s exit; ending retained.

**Evidence:** DEMO

## B01 — Inspect all five records

24.291667–51.208333s · 26.916667s · 646 frames

Our illustrative dataset contains five records. Three values were observed: zero, twenty, and eighty. Two values are missing. All scores are defined on a scale from zero to one hundred. The observed zero is real within this example; the blanks are unknown. We store an observation indicator separately, so a genuine zero cannot be confused with a failed join or an unavailable response.

**On-screen:** Inspect all five records · Observed zero: 0 · Observed 20: 20 · Observed 80: 80 · Unavailable: ? · Unavailable: ? · Available: 33.33%

**Composition:** Native SVG environment: Observed zero: 0; Observed 20: 20; Observed 80: 80; Unavailable: ?; Unavailable: ?; Available: 33.33% See src/redesign/Worlds.tsx.

**Landscape:** Native 1720×600 diagram environment between separate heading and caption bands.

**Portrait:** Native 950×1140 composition with stacked diagrams; not cropped.

**Animation:** Four-second progressive bar/line reveal, eased scene entry and exit, subtle deterministic group drift; workflow connections pulse. Captions follow measured sentence intervals. Final scene remains visible.

**Transition:** Eased 0.32s entry, 0.20s exit; ending retained.

**Evidence:** DEMO

## B02 — Report coverage first

51.208333–78.416667s · 27.208333s · 653 frames

Coverage is three observed records divided by five expected records, or sixty percent. That tells us how much of the intended dataset is available, not whether the available portion is representative. We retain all five identifiers and validate that each observation flag agrees with the stored value. A missing flag paired with a numeric zero is rejected rather than quietly accepted as a complete record.

**On-screen:** Report coverage first · Observed zero: 0 · Observed 20: 20 · Observed 80: 80 · Unavailable: ? · Unavailable: ? · Coverage: 60%

**Composition:** Native SVG environment: Observed zero: 0; Observed 20: 20; Observed 80: 80; Unavailable: ?; Unavailable: ?; Coverage: 60% See src/redesign/Worlds.tsx.

**Landscape:** Native 1720×600 diagram environment between separate heading and caption bands.

**Portrait:** Native 950×1140 composition with stacked diagrams; not cropped.

**Animation:** Four-second progressive bar/line reveal, eased scene entry and exit, subtle deterministic group drift; workflow connections pulse. Captions follow measured sentence intervals. Final scene remains visible.

**Transition:** Eased 0.32s entry, 0.20s exit; ending retained.

**Evidence:** DEMO

## B03 — The available-case average

78.416667–104.833333s · 26.416667s · 634 frames

For the available-case calculation, keep the genuine zero. Add zero, twenty, and eighty, then divide one hundred by the three observed records. The average is thirty-three point three three percent. This answers a question about the observed cases. It does not automatically estimate the missing cases correctly. If hard-to-observe records differ systematically, the observed average can be misleading.

**On-screen:** The available-case average · Observed zero: 0 · Observed 20: 20 · Observed 80: 80 · Unavailable: ? · Unavailable: ? · Available: 33.33%

**Composition:** Native SVG environment: Observed zero: 0; Observed 20: 20; Observed 80: 80; Unavailable: ?; Unavailable: ?; Available: 33.33% See src/redesign/Worlds.tsx.

**Landscape:** Native 1720×600 diagram environment between separate heading and caption bands.

**Portrait:** Native 950×1140 composition with stacked diagrams; not cropped.

**Animation:** Four-second progressive bar/line reveal, eased scene entry and exit, subtle deterministic group drift; workflow connections pulse. Captions follow measured sentence intervals. Final scene remains visible.

**Transition:** Eased 0.32s entry, 0.20s exit; ending retained.

**Evidence:** DEMO

## B04 — The zero-filled average

104.833333–132.666667s · 27.833333s · 668 frames

Now replace both missing values with zero and divide by all five records. One hundred divided by five is twenty percent. This is not merely a formatting choice. It asserts that both unavailable values are zero. Against an illustrative threshold of thirty percent, the zero-filled result falls below the threshold while the available-case result sits above it. The records did not change; the assumption did.

**On-screen:** The zero-filled average · Observed zero: 0 · Observed 20: 20 · Observed 80: 80 · Unavailable: ? · Unavailable: ? · Zero-filled: 20%

**Composition:** Native SVG environment: Observed zero: 0; Observed 20: 20; Observed 80: 80; Unavailable: ?; Unavailable: ?; Zero-filled: 20% See src/redesign/Worlds.tsx.

**Landscape:** Native 1720×600 diagram environment between separate heading and caption bands.

**Portrait:** Native 950×1140 composition with stacked diagrams; not cropped.

**Animation:** Four-second progressive bar/line reveal, eased scene entry and exit, subtle deterministic group drift; workflow connections pulse. Captions follow measured sentence intervals. Final scene remains visible.

**Transition:** Eased 0.32s entry, 0.20s exit; ending retained.

**Evidence:** DEMO

## B05 — Show the sensitivity

132.666667–160.041667s · 27.375000s · 657 frames

Because our score is bounded between zero and one hundred, we can calculate a simple range. Setting both missing values to zero gives twenty percent. Setting both to one hundred gives sixty percent. These are assumption-based bounds for this toy dataset, not a confidence interval. The threshold lies inside the range. The missing observations could change the decision, so the conclusion should remain qualified.

**On-screen:** Show the sensitivity · Available cases: 100 / 3 = 33.33% · Zero-filled: 100 / 5 = 20% · Assumption bounds: 20% to 60%

**Composition:** Native SVG environment: Available cases: 100 / 3 = 33.33%; Zero-filled: 100 / 5 = 20%; Assumption bounds: 20% to 60% See src/redesign/Worlds.tsx.

**Landscape:** Native 1720×600 diagram environment between separate heading and caption bands.

**Portrait:** Native 950×1140 composition with stacked diagrams; not cropped.

**Animation:** Four-second progressive bar/line reveal, eased scene entry and exit, subtle deterministic group drift; workflow connections pulse. Captions follow measured sentence intervals. Final scene remains visible.

**Transition:** Eased 0.32s entry, 0.20s exit; ending retained.

**Evidence:** DEMO

## B06 — Exclusion is not a cure

160.041667–188.291667s · 28.250000s · 678 frames

Deleting incomplete records is not automatically unbiased. Missingness can depend on observed conditions or on the unavailable values themselves. The appropriate method depends on the research question and defensible assumptions. Our demonstration does not choose a universal imputation method. It makes the numerator, denominator, coverage, and missingness rule visible, then asks whether the conclusion survives plausible alternatives.

**On-screen:** Exclusion is not a cure · Available cases: 100 / 3 = 33.33% · Zero-filled: 100 / 5 = 20% · Assumption bounds: 20% to 60%

**Composition:** Native SVG environment: Available cases: 100 / 3 = 33.33%; Zero-filled: 100 / 5 = 20%; Assumption bounds: 20% to 60% See src/redesign/Worlds.tsx.

**Landscape:** Native 1720×600 diagram environment between separate heading and caption bands.

**Portrait:** Native 950×1140 composition with stacked diagrams; not cropped.

**Animation:** Four-second progressive bar/line reveal, eased scene entry and exit, subtle deterministic group drift; workflow connections pulse. Captions follow measured sentence intervals. Final scene remains visible.

**Transition:** Eased 0.32s entry, 0.20s exit; ending retained.

**Evidence:** DEMO

## B07 — Keep unknowns visible

188.291667–215.458333s · 27.166667s · 652 frames

The Python example preserves the raw records, validates the input, and reproduces each result. It also checks all-missing and empty inputs, where an available-case average is undefined rather than zero. No published methodological error is claimed. Before trusting a precise number, ask what happened to the blanks. Missing information is not evidence of zero activity, and every denominator deserves an explanation.

**On-screen:** Keep unknowns visible · Available cases: 100 / 3 = 33.33% · Zero-filled: 100 / 5 = 20% · Assumption bounds: 20% to 60%

**Composition:** Native SVG environment: Available cases: 100 / 3 = 33.33%; Zero-filled: 100 / 5 = 20%; Assumption bounds: 20% to 60% See src/redesign/Worlds.tsx.

**Landscape:** Native 1720×600 diagram environment between separate heading and caption bands.

**Portrait:** Native 950×1140 composition with stacked diagrams; not cropped.

**Animation:** Four-second progressive bar/line reveal, eased scene entry and exit, subtle deterministic group drift; workflow connections pulse. Captions follow measured sentence intervals. Final scene remains visible.

**Transition:** Eased 0.32s entry, 0.20s exit; ending retained.

**Evidence:** DEMO
