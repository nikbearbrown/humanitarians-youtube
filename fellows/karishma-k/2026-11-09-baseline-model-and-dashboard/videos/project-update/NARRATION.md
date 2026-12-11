# Narration — From Dataset to SignalGuard: Building the First Authenticity Baseline

## B00 — OPEN

Hi, I’m Karishma. This week, our Madison Instagram authenticity project moved from a prepared dataset to trained baseline models and a working local review dashboard called SignalGuard.

## B01 — TRAINING SETUP

I trained the first models on one thousand one hundred sixty-five deduplicated, labeled account records. The experiment used ten account-level features and a stratified seventy-five–twenty-five train-test split, so both classes remained represented in the evaluation set.

## B02 — TWO BASELINES

I compared logistic regression with a random forest. Logistic regression gives us a simpler and more transparent reference point, while the random forest can capture more complex relationships between profile signals.

## B03 — INITIAL RESULTS

On the offline benchmark, logistic regression reached a ROC AUC of zero point nine two six four. The random forest reached zero point nine nine three one and was the strongest initial model by that measure.

## B04 — CLASS-SPECIFIC RESULTS

The suspicious-class results tell a more useful story. Logistic regression produced zero point eight six five precision and zero point nine recall. Random forest produced zero point nine three three precision and zero point eight four recall. The choice depends on whether false alarms or missed suspicious cases matter more.

## B05 — DASHBOARD

I then built a local Streamlit dashboard. A reviewer can enter publicly observable profile signals and receive a lower, mixed, or higher review-priority estimate instead of a definitive accusation.

## B06 — EXPLANATIONS

The dashboard shows the estimated risk, the entered account statistics, review notes, and the random forest’s most influential features. This makes the output easier to inspect instead of presenting a score without context.

## B07 — ENGAGEMENT EVIDENCE

I also added optional likes, comments, and sampled-post inputs. Their indicators are displayed separately and are not fed into the trained profile score yet, because we have not trained or validated an engagement model.

## B08 — LIMITATIONS AND NEXT STEP

These are offline results from one public benchmark dataset. They do not prove performance on current Instagram accounts. Next, we need an independent dataset, duplicate and provenance checks, broader validation, and careful integration with permitted public-data collection.

## B09 — CLOSE

This week gave us our first explainable baseline and a working review interface. I’m Karishma, with Humanitarians AI.
