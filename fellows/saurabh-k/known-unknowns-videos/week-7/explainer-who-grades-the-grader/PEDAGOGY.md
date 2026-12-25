# PEDAGOGY — hai-who-grades-the-grader

## The one thing a viewer should leave with

*A benchmark number is produced jointly by the system and by the rule that marked it, and if
the write-up does not say what that rule was, the number cannot be interpreted.*

The usual framing is "benchmarks are flawed", which gives a viewer nothing to do. This one
is arranged so they leave with a specific thing to look for in any evaluation: the sentence
that says how an answer was judged correct.

## Structure

1. **Two authors** (B00–B01) — the system, and whatever marked it. Same answers, two scores.
2. **What a grader does** (B02) — prose on one side, an exact identifier on the other.
3. **Why it outweighs the result** (B03) — if the rule moves the score more than the systems
   differ, the comparison was never between the systems.
4. **Four terms** (B04) — ground truth, matcher, precision, false positive.
5. **Evidence** (B05–B07) — the generated test statements, what the grader did with each
   kind, and the ambiguity count that makes loose marking unsafe.
6. **The fix** (B08) — constrain the input, not the matcher.
7. **Your turn** (B09) — the transfer.

## The transferable move

Test the instrument on cases whose answer you already know, before using it. The grader was
measured with statements generated from the codebase itself — correct ones in several
phrasings, and wrong ones built specifically to fool a loose rule. That is a method, not a
result, and it works on any judge: a rubric, a classifier, a human rater, an LLM judge.

## What the viewer is asked to do

Open any evaluation they trust and look for the sentence saying how an answer was judged
correct. In most write-ups it is absent. The point is not that the paper is bad — it is that
the number cannot be interpreted, including by the person who published it.
