# NARRATION (GATE P draft) — The 16 Questions That Did Not Fit (Week 21)

Voice: Kokoro `af_bella`. Numbers spelled out for TTS; digits live in the on-screen props. Reviewer unnamed.

- **B00 (ASK):** "Hello, fellows. Last week, one thousand five hundred sixty-eight of one thousand five hundred
  eighty-four questions fit the reading order. Sixteen did not. The reviewer's feedback came back, and the interesting
  part wasn't that they failed, it was why. So this week I traced all sixteen, and here's what they turned out to be."
- **B01 (two problems):** "The sixteen weren't one problem, they were two. Eight were about where a question belongs,
  its topic was missing from the reading order. Eight were about how a question is stored, the content was fine but the
  shape was wrong. Same symptom, two unrelated causes. So I took them separately."
- **B02 (Problem A):** "Problem A, the missing topic. Eight Chapter 2 questions were filed under a section called
  Defining Cancer, Uncontrolled Growth and Invasion. No current section has that name. The textbook had renamed it
  Introduction to Cancer, and the faculty reviewer confirmed that's their home. The questions were fine; the reading
  order had simply lost the section."
- **B03 (why missing):** "Why did it vanish? When I built the reading order, I skipped every section titled
  Introduction, Overview, Summary, Conclusion or References, as chapter openers and recaps. The question generator
  skips introductions too. The rename turned a real content section into an Introduction, so two rules quietly dropped
  it."
- **B04 (the base):** "And this wasn't a minor section. It's where the textbook explains what cancer even is, and at
  about ten thousand three hundred characters it's the largest of the thirty-eight skipped introductions. Chapter two
  sits near the bottom of the roadmap: four chapters build on it directly, and eleven topics elsewhere depend on it. A
  title rule had removed the foundation."
- **B05 (correct but unreadable):** "Problem B was different. These eight questions are concept-matching, they pair
  numbered items with lettered matches, and the answer says which number goes with which. That's what the quiz expects.
  But these eight were stored as plain lists, no numbers, no letters. Correct science, unreadable shape."
- **B06 (the two shapes):** "There were two broken shapes. In Chapter five, three questions store the answer as a
  sentence, and each match sits in the same position as its item, so a student could score just by going straight
  across. In Chapter thirty-five, five questions store the answer as a single letter, so nothing records which item
  pairs with which."
- **B07 (both right):** "Here's the part I liked. The reviewer had checked these answers with two different models and
  found them correct. My pipeline flagged them as broken. Both were right, about different things. She was checking the
  content; the pipeline was checking the structure. They're two separate checks, and these questions pass one and fail
  the other."
- **B08 (fixes + boundary):** "So, the fixes. Add Introduction to Cancer back as Read this first for the rest of
  Chapter two, and place the eight questions there. Rebuild the eight pairings into the shape the quiz expects. Both
  are planned, not applied, they wait on the faculty meeting and the reviewer's choice. And the honest limits: no
  question wording is ever shown, and no learning claim."
- **B09 (verdict):** "The takeaway: a skip rule needs to check content, not just titles, and a content check needs a
  structure check beside it. Neither problem was a bad question, and the review loop is what surfaced both. This is
  Satwik for Humanitarians AI."
