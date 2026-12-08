# Beat Sheet — The Metric That Changed Without Anyone Changing the Data

24 fps; measured narration master clock. Total: 231.000000 seconds / 5544 frames. Both formats share content and timing, with different layouts.

## 1. Two dashboards. One dataset.

| Timing | Value |
|---|---|
| Start | 0.000000 s |
| End | 27.041667 s |
| Duration | 27.041667 s |
| Frames | 649 |

**Narration:** Finance walks into a meeting with three hundred forty dollars in sales. Operations reports six hundred fifty. Neither team changed the source records. So which dashboard is wrong? Before blaming the database, ask what each number means. This is Liam, narrating for Deepa, at Humanitarians AI. Our example is synthetic, and every displayed total comes from executable SQL.

**On-screen text and principal labels:** Two dashboards. One dataset.; Operations / gross: $650; Finance / net: $340; Same records. Different questions.; Humanitarians AI; @HumanitariansAI; Liam, narrating for Deepa.. Full narration is also captioned.

**Composition:** Illustrated meeting table and two people; separate monitor placards contrast the relevant validated metrics. Small frame-driven character/window movement supplies depth.

**Landscape:** Native 1920×1080 composition: illustration left, contextual text right; comparison environments side by side; dedicated caption and source bands.

**Portrait:** Native 1080×1920 composition: illustration above contextual text; comparison environments stacked vertically; dedicated caption and source bands. No landscape crop.

**Animation:** Frame-driven SVG storytelling, sequential reveals and camera movement; independent portrait arrangement.

**Transition:** 0.32-second eased scene fade-in and 0.20-second fade-out; final scene does not fade away.

**Captions:** Full sentence cues measured from synthesized narration; see [captions.json](captions.json).

**Citations/evidence:** [Sources](SOURCES.md), [executed results](ANALYTICS-RESULTS.json) and [metric contract](METRIC-CONTRACT.md).

## 2. Freeze the records.

| Timing | Value |
|---|---|
| Start | 27.041667 s |
| End | 54.333333 s |
| Duration | 27.291667 s |
| Frames | 655 |

**Narration:** The demonstration contains six fictional orders, stored in integer cents. Five belong to January; one belongs to February. January includes a canceled order, discounts, and two refunds. We keep the file unchanged while running different queries. One row represents one order. That grain matters: joining an order to several items and then summing the order total would count the same money repeatedly.

**On-screen text and principal labels:** Freeze the records.; ID / Gross / Discount / Refund; A: $100 / $10 / $0; B: $200 / $0 / $50; C canceled: $150 / $0 / $0; D: $120 / $20 / $0; E: $80 / $0 / $80; F February: $90 / $0 / $0; Humanitarians AI; @HumanitariansAI; Liam, narrating for Deepa.. Full narration is also captioned.

**Composition:** Order-grain table, January cancellation/refund rows and clearly identified February boundary row. Rows reveal sequentially; no row is silently removed.

**Landscape:** Native 1920×1080 composition: illustration left, contextual text right; comparison environments side by side; dedicated caption and source bands.

**Portrait:** Native 1080×1920 composition: illustration above contextual text; comparison environments stacked vertically; dedicated caption and source bands. No landscape crop.

**Animation:** Frame-driven SVG storytelling, sequential reveals and camera movement; independent portrait arrangement.

**Transition:** 0.32-second eased scene fade-in and 0.20-second fade-out; final scene does not fade away.

**Captions:** Full sentence cues measured from synthesized narration; see [captions.json](captions.json).

**Citations/evidence:** [Sources](SOURCES.md), [executed results](ANALYTICS-RESULTS.json) and [metric contract](METRIC-CONTRACT.md).

## 3. What does revenue mean?

| Timing | Value |
|---|---|
| Start | 54.333333 s |
| End | 84.625000 s |
| Duration | 30.291667 s |
| Frames | 727 |

**Narration:** Operations adds the gross values of all five January orders, including the cancellation. The result is six hundred fifty dollars. Finance excludes the canceled order, subtracts discounts, and subtracts refunds attached to the remaining orders. The result is three hundred forty. Both queries follow their own rules, but calling both results simply revenue hides the disagreement. Gross order value is not the same thing as recognized accounting revenue.

**On-screen text and principal labels:** What does revenue mean?; All gross: $650; Completed: $500; Discounted: $470; Net: $340; Humanitarians AI; @HumanitariansAI; Liam, narrating for Deepa.. Full narration is also captioned.

**Composition:** Animated bars of $650, $500, $470 and $340 with labels for each successive business-rule definition.

**Landscape:** Native 1920×1080 composition: illustration left, contextual text right; comparison environments side by side; dedicated caption and source bands.

**Portrait:** Native 1080×1920 composition: illustration above contextual text; comparison environments stacked vertically; dedicated caption and source bands. No landscape crop.

**Animation:** Frame-driven SVG storytelling, sequential reveals and camera movement; independent portrait arrangement.

**Transition:** 0.32-second eased scene fade-in and 0.20-second fade-out; final scene does not fade away.

**Captions:** Full sentence cues measured from synthesized narration; see [captions.json](captions.json).

**Citations/evidence:** [Sources](SOURCES.md), [executed results](ANALYTICS-RESULTS.json) and [metric contract](METRIC-CONTRACT.md).

## 4. Make the SQL visible.

| Timing | Value |
|---|---|
| Start | 84.625000 s |
| End | 115.958333 s |
| Duration | 31.333333 s |
| Frames | 752 |

**Narration:** Now reconcile the difference one rule at a time. Start with six hundred fifty. Remove one hundred fifty for the canceled order: five hundred remains. Subtract thirty in discounts: four hundred seventy. Subtract one hundred thirty in refunds: three hundred forty. Each intermediate result is checked in SQL and independently in Python. The source file hash stays unchanged. Different definitions, not different data, explain this bridge.

**On-screen text and principal labels:** Make the SQL visible.; SELECT SUM(gross_cents - discount_cents - refund_cents); FROM orders WHERE status = completed; January half-open filter; 34000 cents = $340; Humanitarians AI; @HumanitariansAI; Liam, narrating for Deepa.. Full narration is also captioned.

**Composition:** Editor types the completed-order net-sales SQL expression and half-open January filter; result displayed as 34000 cents = $340.

**Landscape:** Native 1920×1080 composition: illustration left, contextual text right; comparison environments side by side; dedicated caption and source bands.

**Portrait:** Native 1080×1920 composition: illustration above contextual text; comparison environments stacked vertically; dedicated caption and source bands. No landscape crop.

**Animation:** Frame-driven SVG storytelling, sequential reveals and camera movement; independent portrait arrangement.

**Transition:** 0.32-second eased scene fade-in and 0.20-second fade-out; final scene does not fade away.

**Captions:** Full sentence cues measured from synthesized narration; see [captions.json](captions.json).

**Citations/evidence:** [Sources](SOURCES.md), [executed results](ANALYTICS-RESULTS.json) and [metric contract](METRIC-CONTRACT.md).

## 5. Dates and grain are rules.

| Timing | Value |
|---|---|
| Start | 115.958333 s |
| End | 144.833333 s |
| Duration | 28.875000 s |
| Frames | 693 |

**Narration:** Date filters can create another disagreement. Our query includes order dates from January first up to, but not including, February first. Refunds are assigned to their original order cohort in this fixed snapshot. A cash-flow report might instead use the refund event date. Neither convention should be silently substituted for the other. Write down the period, currency, grain, inclusion rules, and refund timing before comparing dashboards.

**On-screen text and principal labels:** Dates and grain are rules.; Order grain; Unique ID; January dates; Completed only; Discounts; Cohort refunds; Humanitarians AI; @HumanitariansAI; Liam, narrating for Deepa.. Full narration is also captioned.

**Composition:** Six labeled rule nodes cover grain, ID, date, status, discounts and refund cohort; staggered reveal.

**Landscape:** Native 1920×1080 composition: illustration left, contextual text right; comparison environments side by side; dedicated caption and source bands.

**Portrait:** Native 1080×1920 composition: illustration above contextual text; comparison environments stacked vertically; dedicated caption and source bands. No landscape crop.

**Animation:** Frame-driven SVG storytelling, sequential reveals and camera movement; independent portrait arrangement.

**Transition:** 0.32-second eased scene fade-in and 0.20-second fade-out; final scene does not fade away.

**Captions:** Full sentence cues measured from synthesized narration; see [captions.json](captions.json).

**Citations/evidence:** [Sources](SOURCES.md), [executed results](ANALYTICS-RESULTS.json) and [metric contract](METRIC-CONTRACT.md).

## 6. Agree on the contract.

| Timing | Value |
|---|---|
| Start | 144.833333 s |
| End | 174.458333 s |
| Duration | 29.625000 s |
| Frames | 711 |

**Narration:** The teams adopt one shared metric: net order sales for completed January orders, after discounts and cohort-attributed refunds. A documented SQL view implements that contract. Both teams now obtain three hundred forty dollars. A semantic layer can make agreed definitions reusable across tools. It still needs ownership, correct inputs, change control, and tests. Centralizing a mistake would only make the same mistake easier to repeat.

**On-screen text and principal labels:** Agree on the contract.; Define metric; Agree owner; Version SQL view; Run checks; Share definition; Reconcile $340; Humanitarians AI; @HumanitariansAI; Liam, narrating for Deepa.. Full narration is also captioned.

**Composition:** Six governance nodes lead from definition/owner/versioning to checks, sharing and $340 reconciliation.

**Landscape:** Native 1920×1080 composition: illustration left, contextual text right; comparison environments side by side; dedicated caption and source bands.

**Portrait:** Native 1080×1920 composition: illustration above contextual text; comparison environments stacked vertically; dedicated caption and source bands. No landscape crop.

**Animation:** Frame-driven SVG storytelling, sequential reveals and camera movement; independent portrait arrangement.

**Transition:** 0.32-second eased scene fade-in and 0.20-second fade-out; final scene does not fade away.

**Captions:** Full sentence cues measured from synthesized narration; see [captions.json](captions.json).

**Citations/evidence:** [Sources](SOURCES.md), [executed results](ANALYTICS-RESULTS.json) and [metric contract](METRIC-CONTRACT.md).

## 7. Give AI the definition.

| Timing | Value |
|---|---|
| Start | 174.458333 s |
| End | 202.625000 s |
| Duration | 28.166667 s |
| Frames | 676 |

**Narration:** An AI analytics assistant asked for revenue faces the same ambiguity. It may select gross values, ignore refunds, or choose a different date field. Provide the metric contract, the allowed data grain, and executable checks. Ask the assistant to show its query and reconcile the answer. The assistant can help write SQL; it cannot infer an undocumented business agreement or guarantee that its assumptions match yours.

**On-screen text and principal labels:** Give AI the definition.; What is our January revenue?; Which metric definition?; Completed orders, after refunds; governed_net_order_sales; Validated result: $340; Humanitarians AI; @HumanitariansAI; Liam, narrating for Deepa.. Full narration is also captioned.

**Composition:** Illustrative AI conversation requests a definition or missing cost context, then names the validated query/result. Not an actual model transcript.

**Landscape:** Native 1920×1080 composition: illustration left, contextual text right; comparison environments side by side; dedicated caption and source bands.

**Portrait:** Native 1080×1920 composition: illustration above contextual text; comparison environments stacked vertically; dedicated caption and source bands. No landscape crop.

**Animation:** Frame-driven SVG storytelling, sequential reveals and camera movement; independent portrait arrangement.

**Transition:** 0.32-second eased scene fade-in and 0.20-second fade-out; final scene does not fade away.

**Captions:** Full sentence cues measured from synthesized narration; see [captions.json](captions.json).

**Citations/evidence:** [Sources](SOURCES.md), [executed results](ANALYTICS-RESULTS.json) and [metric contract](METRIC-CONTRACT.md).

## 8. Define before you compare.

| Timing | Value |
|---|---|
| Start | 202.625000 s |
| End | 231.000000 s |
| Duration | 28.375000 s |
| Frames | 681 |

**Narration:** Our final check is simple: one unchanged dataset, explicit rules, and a reconciled result. The synthetic example excludes tax, shipping, and formal revenue recognition; those would need their own definitions. When two dashboards disagree, compare their contracts before changing the data. Consistent metrics begin with shared meaning, and reliable AI analysis begins with making that meaning visible. Humanitarians AI.

**On-screen text and principal labels:** Define before you compare.; Finance / shared: $340; Operations / shared: $340; Same dataset; Explicit business rules; Comparable results; Humanitarians AI; @HumanitariansAI; Liam, narrating for Deepa.. Full narration is also captioned.

**Composition:** Final takeaway remains visible through the last frame; contextual illustration and three concise summary statements preserve the evidence boundary.

**Landscape:** Native 1920×1080 composition: illustration left, contextual text right; comparison environments side by side; dedicated caption and source bands.

**Portrait:** Native 1080×1920 composition: illustration above contextual text; comparison environments stacked vertically; dedicated caption and source bands. No landscape crop.

**Animation:** Frame-driven SVG storytelling, sequential reveals and camera movement; independent portrait arrangement.

**Transition:** 0.32-second eased scene fade-in and 0.20-second fade-out; final scene does not fade away.

**Captions:** Full sentence cues measured from synthesized narration; see [captions.json](captions.json).

**Citations/evidence:** [Sources](SOURCES.md), [executed results](ANALYTICS-RESULTS.json) and [metric contract](METRIC-CONTRACT.md).
