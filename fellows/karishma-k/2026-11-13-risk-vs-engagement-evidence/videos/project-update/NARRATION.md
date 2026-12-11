# Narration — Separating Account Risk from Engagement Evidence

## B00 — OPEN
Hi, I’m Karishma. This week’s Madison update focuses on an important design decision in SignalGuard: keeping the trained account-risk score separate from unvalidated engagement evidence.

## B01 — THE PROFILE MODEL
The current random-forest baseline uses ten account-level features, including profile, follower, following, post, biography, username, and derived ratio signals. It was trained on the existing labeled benchmark dataset.

## B02 — WHAT THE SCORE MEANS
The dashboard translates the model output into lower, mixed, or higher review priority. It is a risk estimate for human review—not proof that an account or person is fake.

## B03 — THE ENGAGEMENT PANEL
I added optional inputs for average likes, average comments, and the number of sampled posts. The dashboard uses them to calculate a like rate and a comments-to-likes ratio.

## B04 — WHY IT STAYS SEPARATE
Those engagement indicators are not passed into the trained profile model. We do not yet have a validated engagement dataset or a trained engagement model, so combining them with the score would make the output look more certain than the evidence supports.

## B05 — REVIEW HEURISTICS
The engagement panel can surface simple review notes for unusually low or high like rates and unusually large comment-to-like ratios. These are transparent heuristics that ask for closer inspection, not automated authenticity judgments.

## B06 — EXPLAINABILITY
The interface also shows the entered account statistics, model feature importance, and review notes. A reviewer can see which evidence came from the trained model and which evidence came from separate engagement checks.

## B07 — HUMAN REVIEW
This separation keeps the human reviewer in control. The system can organize signals and prioritize cases, but context, label quality, and the consequences of a false flag still require judgment.

## B08 — NEXT STEP
The next research step is independent validation: check for duplicate or shared-source records, evaluate on a separate dataset, and only then decide whether engagement features should enter a future model.

## B09 — CLOSE
SignalGuard is becoming more useful by being clear about what it knows and what it does not know. I’m Karishma, with Humanitarians AI.
