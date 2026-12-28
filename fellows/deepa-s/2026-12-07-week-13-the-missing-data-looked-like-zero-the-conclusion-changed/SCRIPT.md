# The Missing Data Looked Like Zero. The Conclusion Changed.

## A blank is not a zero

A dashboard reports an average of twenty percent. The number looks precise, but two of the five observations were never available. Someone filled the blanks with zeros. This is Liam, narrating for Deepa at Humanitarians AI. We will follow a small synthetic dataset through three calculations and show why missing information is not evidence of zero activity.

## Inspect all five records

Our illustrative dataset contains five records. Three values were observed: zero, twenty, and eighty. Two values are missing. All scores are defined on a scale from zero to one hundred. The observed zero is real within this example; the blanks are unknown. We store an observation indicator separately, so a genuine zero cannot be confused with a failed join or an unavailable response.

## Report coverage first

Coverage is three observed records divided by five expected records, or sixty percent. That tells us how much of the intended dataset is available, not whether the available portion is representative. We retain all five identifiers and validate that each observation flag agrees with the stored value. A missing flag paired with a numeric zero is rejected rather than quietly accepted as a complete record.

## The available-case average

For the available-case calculation, keep the genuine zero. Add zero, twenty, and eighty, then divide one hundred by the three observed records. The average is thirty-three point three three percent. This answers a question about the observed cases. It does not automatically estimate the missing cases correctly. If hard-to-observe records differ systematically, the observed average can be misleading.

## The zero-filled average

Now replace both missing values with zero and divide by all five records. One hundred divided by five is twenty percent. This is not merely a formatting choice. It asserts that both unavailable values are zero. Against an illustrative threshold of thirty percent, the zero-filled result falls below the threshold while the available-case result sits above it. The records did not change; the assumption did.

## Show the sensitivity

Because our score is bounded between zero and one hundred, we can calculate a simple range. Setting both missing values to zero gives twenty percent. Setting both to one hundred gives sixty percent. These are assumption-based bounds for this toy dataset, not a confidence interval. The threshold lies inside the range. The missing observations could change the decision, so the conclusion should remain qualified.

## Exclusion is not a cure

Deleting incomplete records is not automatically unbiased. Missingness can depend on observed conditions or on the unavailable values themselves. The appropriate method depends on the research question and defensible assumptions. Our demonstration does not choose a universal imputation method. It makes the numerator, denominator, coverage, and missingness rule visible, then asks whether the conclusion survives plausible alternatives.

## Keep unknowns visible

The Python example preserves the raw records, validates the input, and reproduces each result. It also checks all-missing and empty inputs, where an available-case average is undefined rather than zero. No published methodological error is claimed. Before trusting a precise number, ask what happened to the blanks. Missing information is not evidence of zero activity, and every denominator deserves an explanation.
