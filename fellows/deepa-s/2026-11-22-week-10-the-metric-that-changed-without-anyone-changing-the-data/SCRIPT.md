# The Metric That Changed Without Anyone Changing the Data

Liam, narrating for Deepa. New narration: human review pending.

## 1. Two dashboards. One dataset.

Finance walks into a meeting with three hundred forty dollars in sales. Operations reports six hundred fifty. Neither team changed the source records. So which dashboard is wrong? Before blaming the database, ask what each number means. This is Liam, narrating for Deepa, at Humanitarians AI. Our example is synthetic, and every displayed total comes from executable SQL.

## 2. Freeze the records.

The demonstration contains six fictional orders, stored in integer cents. Five belong to January; one belongs to February. January includes a canceled order, discounts, and two refunds. We keep the file unchanged while running different queries. One row represents one order. That grain matters: joining an order to several items and then summing the order total would count the same money repeatedly.

## 3. What does revenue mean?

Operations adds the gross values of all five January orders, including the cancellation. The result is six hundred fifty dollars. Finance excludes the canceled order, subtracts discounts, and subtracts refunds attached to the remaining orders. The result is three hundred forty. Both queries follow their own rules, but calling both results simply revenue hides the disagreement. Gross order value is not the same thing as recognized accounting revenue.

## 4. Make the SQL visible.

Now reconcile the difference one rule at a time. Start with six hundred fifty. Remove one hundred fifty for the canceled order: five hundred remains. Subtract thirty in discounts: four hundred seventy. Subtract one hundred thirty in refunds: three hundred forty. Each intermediate result is checked in SQL and independently in Python. The source file hash stays unchanged. Different definitions, not different data, explain this bridge.

## 5. Dates and grain are rules.

Date filters can create another disagreement. Our query includes order dates from January first up to, but not including, February first. Refunds are assigned to their original order cohort in this fixed snapshot. A cash-flow report might instead use the refund event date. Neither convention should be silently substituted for the other. Write down the period, currency, grain, inclusion rules, and refund timing before comparing dashboards.

## 6. Agree on the contract.

The teams adopt one shared metric: net order sales for completed January orders, after discounts and cohort-attributed refunds. A documented SQL view implements that contract. Both teams now obtain three hundred forty dollars. A semantic layer can make agreed definitions reusable across tools. It still needs ownership, correct inputs, change control, and tests. Centralizing a mistake would only make the same mistake easier to repeat.

## 7. Give AI the definition.

An AI analytics assistant asked for revenue faces the same ambiguity. It may select gross values, ignore refunds, or choose a different date field. Provide the metric contract, the allowed data grain, and executable checks. Ask the assistant to show its query and reconcile the answer. The assistant can help write SQL; it cannot infer an undocumented business agreement or guarantee that its assumptions match yours.

## 8. Define before you compare.

Our final check is simple: one unchanged dataset, explicit rules, and a reconciled result. The synthetic example excludes tax, shipping, and formal revenue recognition; those would need their own definitions. When two dashboards disagree, compare their contracts before changing the data. Consistent metrics begin with shared meaning, and reliable AI analysis begins with making that meaning visible. Humanitarians AI.
