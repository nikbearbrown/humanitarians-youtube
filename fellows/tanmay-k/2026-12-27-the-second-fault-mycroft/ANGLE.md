# Week 37 work video: angle

**Picked by Tanmay, 2026-12-26: "The Second Fault".** Subject: [nikbearbrown/mycroft#124](https://github.com/nikbearbrown/mycroft/pull/124) (110 new files, no edits).

## The claim
A broken step can be hiding a second one. A fix is not finished until what it was covering has had a chance to run.

## The story, measured with the workflow's own code
In an invented sample week the email shows 0.00% because the last step recalculates without the file. The repair tried
in memory lets that step use the number the step before already worked out, and the email then shows +0.80%. On the
summaries file saved in the repository the same repair still gives 0.00: the last line of that file is the end of an
earlier AI reply that the workflow appended, so "yesterday" is not a number.

## What the viewer takes away
After a fix, ask what the old fault kept from mattering, and rerun on what the system has actually written, not only a
clean sample.

## Shape
One output, two layers. The first fault is removed and the same wrong number is still there.

## How the angle was checked against earlier work films
The narration of all 22 earlier work films (Weeks 15 to 36; Weeks 12 to 14 had no video), about 20,000 words, was read.
A first proposal, "What the Wire Carries", did not survive the read: it sat too close to Weeks 24, 26, 27 and 34.

## Claims already taken
| Wk | Claim or move |
|---|---|
| 15, 16 | do two stories share a source; a cost dip after rollout |
| 17 | a finding needs a test where only the cause changes |
| 18 | what the source said against what I added |
| 19 | confirmed, constructed or blank; a gate that cannot fail open |
| 20 | two ideas in the source quietly became one |
| 21 | assert what must not run |
| 22 | what had to be invented |
| 23 | score systems on the same axes, do not average |
| 24 | read the record backwards: which step checked each line |
| 25 | port check; test data must stand where versions differ |
| 26 | what each hand-off takes on trust; a check that cannot fail |
| 27 | what an AI is handed; who had a vote |
| 28 | take a number apart into its terms |
| 29 | one set of facts, a page for a program and one for a person |
| 30 | presence of a secret, never its value |
| 31 | a status is a claim that needs evidence |
| 32 | a stand-in is a loan: give it and the real step one wrong input |
| 33 | predict which checks react to a change |
| 34 | change each input and see what moves the answer |
| 35 | one value, several parsers: what ends each place |
| 36 | a threshold built from the input it judges |

## Nearest films and limits
W25 (better test data) and W33 (effects of a change). Neither is about one fault covering another. The reply's line
breaks stay a detail: making them the point would repeat W35.

n8n was not run. The repair is made in memory, never in the repository's workflow. The saved file is evidence of
earlier runs. The film reports what our build found; it says nothing about the workflow's author and gives no advice.
