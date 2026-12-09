# How narration is written for these videos (study notes)

Narration is written in the storyboard and becomes the spoken audio word for word, so
mistakes here show up much later as odd emphasis or mispronunciation.

## Writing rules
- Full, grammatically complete sentences. Run-ons and comma splices read back with
  unnatural pacing.
- No stray capital letter mid-sentence; it can shift how the voice stresses a word.
- Small numbers as words ("topoisomerase one").
- Present tense, one idea per sentence; each panel differs from the last in one visible way.
- Edit the narration BEFORE generating images or audio; rewriting a sentence is much
  cheaper than regenerating a panel or an audio file.

## Pronunciation (Kokoro)
- Never fix a word with a hyphenated respelling ("fos-for-uh-lay-shun"): every chunk gets
  its own stress and the sentence sounds over-emphasised.
- Diagnose first: run the real sentence through Kokoro's phonemizer and compare the IPA
  with the dictionary pronunciation. Most words are already right.
- Fix a confirmed bug with a `tts_phonemes` patch on that beat; the caption text stays
  correctly spelled.

## What changed in my narration
From the storyboard's short lines ("Topo I nicks just one strand…") to full, spoken
sentences ("Topoisomerase one cuts just one strand of the DNA. It then reseals the cut
to relax the helix."): names said in full, one idea per sentence.
See `Ch23_Figure20_Narration.docx`.
