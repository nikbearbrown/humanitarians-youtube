# Friction log: Testing whether answers change

## Week of 2026-12-08, written afterwards on 2026-12-16

Written after the week, not as the work happened.

- **Tried and expected:** Expected that removing the retracted paper would change the model's answers more often than removing a random paper would.
- **Where it resisted, and what I did next:** Hosted free models turned out to need a payment method or tight daily limits, so I ran a local 8B model instead. Its default context would have silently cut the prompts, so I raised it and added a stop if any prompt neared the limit. The prompts also ran longer than I estimated, about 4,200 tokens on average against my guess of 3,000, which made the run about 2 hours 21 minutes.
- **What AI contributed, and what I accepted, changed or rejected:** AI helped write the test script. I checked it with a dry run and a three-question trial before the full run, and the script asserts the 81 questions and the control's matching drop count. I rejected reading the accuracy differences as findings, because they come to one or two questions.
- **Understood now, and still open:** For this model, removing the retracted paper did not change answers more than removing a random one. Still open: whether the model reads the papers at all. A run with no papers would show that, and it has not been done.
