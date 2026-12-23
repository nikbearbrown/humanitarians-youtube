# PROMPTS — One Defect Behind Another

The three composer beats, verbatim as they appear on screen.

## B00 — cold open

```
claude "validate the shape — and do not withhold anything step 4 still needs"
```

Answered:
- 5 defects caught, exactly the 5 predicted
- 2 posts withheld, 13 promoted
- the two broken ones kept on purpose

## B03 — the week's ask

```
claude "catch step 3's defects, report nothing belonging to steps 4-5, withhold only the unusable"
```

Answered:
- grade against the defect catalogue
- withhold only what nothing can use
- and name what you did not check

## B10 — your turn (the scaffolded task)

```
claude "what rows does our validator drop — and does the next check need any of them?"
```

With the discriminator on screen:
- **GOOD:** drops only what nothing can use
- **BAD:** drops anything that looks wrong
- the next check cannot find what is gone

## Why the task is shaped this way

The first half is easy to answer and almost never asked: most validators have a
drop rule nobody has read since it was written.

The second half is the episode. A row dropped at stage three is invisible to
stage four, so an over-eager validator does not merely lose data — it
manufactures clean results downstream. In this commit two posts with no id were
reported and deliberately kept, because the defect catalogue says those same two
posts are a duplicate pair, and duplicates are step 4's job. Withhold them for
being incomplete and step 4 reports clean, truthfully and uselessly.

The discriminator is deliberately permissive about *reporting* and strict about
*removing*: a validator should say everything it noticed and take away only what
nothing downstream could have used.
