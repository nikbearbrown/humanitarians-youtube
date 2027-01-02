# FRICTIONAL — How AI Text Watermarks Work

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it resisted, what was
done about it and what was learned, appended as the work goes and never rewritten. What an entry contains, and why:
<https://www.humanitarians.ai/fellows#frictional-logs>.

## 2027-01-01 — Hiding a mark in text, then trying to lose it

> Written during the build (1 Jan), for the week of 28 Dec – 1 Jan.

**Working on.** One of two explainers for this week. I picked it by number from a list; the other, on Tailscale, was my own idea.

**Tried, and expected.**
- No prediction was written down before the build. The plan assumed an AI rewrite would remove the mark.
- What was tried: the published watermark on a small open model, 100 marked and 100 ordinary stories, then shorter texts, swapped words and
  rewriting.

**Where it resisted, and what I did next.**
- The rewrite didn't do what the plan said. The mark was still there in most of the texts, because the small model copied whole sentences
  when asked to reword. A trip through French and a retelling from notes were measured too, and the film's ending was rewritten.
- One round of word swaps gave 17 in 100 at three words in ten, and another round gave 33. Ten rounds give 28.
- The model refused a few of the story topics. Spare topics took their place, by a rule that looks at length only.
- The first run was very slow, because the graphics card wasn't being used until its driver file was named directly.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude offered the topics, read the sources, wrote the watermark, the checker and the narration, built the scenes and drafted the docs. I
  picked the topic, agreed to download the test model, and approved the upload and the merge. Review of the 4K finals was pending at the time
  of writing.

**What I understand now, and what I still don't.**
- Now: the mark is a habit in the choices, so it goes only as fast as the choices are replaced.
- Still don't: how Google's own version would do on the same edits, because its key isn't public.

Evidence: [`evidence/run.log`](./evidence/run.log), [MEASUREMENTS](./MEASUREMENTS.txt).
