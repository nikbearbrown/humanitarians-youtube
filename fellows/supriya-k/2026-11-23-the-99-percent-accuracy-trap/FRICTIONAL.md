# FRICTIONAL.md -- Week 17: The 99% Accuracy Trap

**Date:** 2026-11-23
*(Written retrospectively on 2026-12-05.)*

**What I worked on:** Why accuracy is a misleading score when the thing
you're looking for is rare -- fraud, rare diseases, spam -- and what to
measure instead. Same brief as the last three weeks: no unexplained
jargon, no dumbed-down ideas. The demo had to use real data if at all
possible, with real numbers from a real model, not a made-up example.

**What I tried, and what I expected:** Expected that finding a real
fraud dataset that runs on a laptop might not be possible, and that I
might have to fall back to a synthetic one. I also expected the story to
be simple: the do-nothing model scores 99% and catches nothing, and a
real model scores higher on everything.

**Where it resisted:** A real dataset was available after all: 284,807
card transactions from European cardholders, 492 of them fraud, published
by Worldline and the Machine Learning Group at ULB and hosted on OpenML.
It ran locally in seconds, and its checksum matched the published record.
But at 150 MB it's too large for GitHub, so instead of committing it, the
script downloads it from OpenML and refuses any file whose checksum
doesn't match. The do-nothing model behaved as expected: 99.83%
accurate, and 0 of the 148 frauds in the test set caught. The real model
did not tell the simple story I expected. Moving its cutoff changed how
much fraud it caught (from 70 to 124 of 148) while accuracy barely moved
(99.76% to 99.93%) -- and the setting that caught the most fraud scored
lower accuracy than the model that caught none. Judged by accuracy, the
useless model wins. That became the centre of the video. Smaller things
resisted too. The do-nothing model's precision isn't 0% but undefined,
because it never raised an alarm (0 divided by 0), so the script and the
video say so. The dataset records each transaction's amount but not the
currency, so the money was left out and the video uses counts only. The
dataset describes its fraud share as 0.172% while the exact figure is
0.1727%, so the video says "about 0.17%" and gives the counts. In the
build, a few layouts had to be adjusted to pass the automated checks,
including the portrait grid of 600 squares (one square of fraud at true
scale).

**What Claude contributed:** Investigated what real data was actually
available before proposing anything, downloaded it and verified its
checksum, and ran the models before planning. Spotted the twist in the
first real run. Read the sources at the source and quoted them word for
word -- Google's Machine Learning Crash Course, the fraud-detection
handbook by the same ULB group that published the data, and a PLOS ONE
paper. Caught that the do-nothing model's precision is undefined rather
than 0%, flagged that the dataset doesn't state its currency, and found a
way around GitHub's file-size limit. I made the calls: use the
ULB/Worldline data, leave money out and use counts only, show the four
cutoffs (90%, 50%, 10%, 1%) including the twist, and accept the flags
with the suggested handling.

**What I understand now, and what I still don't:** I understand now that
accuracy counts every answer equally, so when 99.8% of cases are one kind,
getting those right is almost the whole score and the rare misses barely
register. The two questions that matter are how many of the real cases
were caught (recall) and how many of the alarms were real (precision),
and moving the cutoff trades one against the other. Choosing the cutoff
is a decision about costs, not a technical one. I still don't understand
how real fraud teams put numbers on those costs -- how they weigh a
missed fraud against blocking an honest customer when they set the
cutoff in practice.
