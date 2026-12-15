# Script — What Your Eyes Say About Your Heart: AI That Reads the Retina

Narration as spoken (Kokoro `am_onyx`, speed 0.9). Spoken spellings for the voice: "A I", "F D A", "Doctor Noon C V D", "Medi whale", "Mesa", "C index", "Wash U", "C E O".

## B00 · ASK · `ClaudeComposerAsk` · 12.3 s

Ola, I'm Yeshwanth Balaji, from Humanitarians AI. Today: an A I that looks at a photo of the back of your eye, and estimates your risk of a first heart attack or stroke.

*On screen:* Claude composer greets "Ola, Yeshwanth" and types the question; three answer lines summarize the film

## B01 · BLUF · `BrutalistHesitantWriter` · 13.1 s

A photo of your eye can't diagnose heart disease. But it can estimate your risk. A I reads the tiny blood vessels in the retina, and your doctor decides what to do with it.

*On screen:* the hesitant writer types "An eye photo can diagnose heart disease.", strikes "diagnose heart disease" and corrects it to "estimate heart risk"; then "AI reads the vessels." and "Your doctor decides."

## B02 · BODY · `RetinaEye` · 15.7 s

Why the eye? At the back of your eye is the retina, and its tiny blood vessels can be photographed directly. No needle, no blood test. Researchers call this field oculomics: using the eye as a window on the rest of the body.

*On screen:* a drawn eye; a camera flash; the view moves through the pupil to a drawn retina whose blood vessels draw on; labels "blood vessels" and "optic disc"; "No needle", "No blood test"; the word "Oculomics" (labelled Illustration)

## B03 · BODY · `RetinaSignals` · 24.0 s

A landmark study came in 2018. A Google team trained a model on retinal photos from two hundred and eighty-four thousand patients. From the eye alone, it estimated age to within about three years on average, and sex, smoking and blood pressure. For major heart events it scored point seven zero, close to a standard risk calculator at point seven two.

*On screen:* Google mark; a drawn retina; "Trained on 284,335 patients"; five predictions land with their published numbers: age 3.26 years average error, sex AUC 0.97, smoking AUC 0.71, systolic blood pressure 11.23 mmHg, major heart events AUC 0.70 (SCORE calculator 0.72)

## B04 · BODY · `RetinaPipeline` · 22.6 s

Now it's a medical device. On November twenty-third, the F D A cleared Doctor Noon C V D, from the Korean company Medi whale. It takes a color photo of the retina, plus age and sex. An A I model reads the retina, a statistical model adds age and sex, and the result is one of three groups: low, moderate or high ten-year risk.

*On screen:* the FDA record card with the Mediwhale logo (Dr. Noon CVD, 510(k) K262958, decision date 11/23/2026); then the flow: color fundus photo + age + sex → AI model (retinal features) → statistical model (age and sex) → Low < 5%, Moderate 5% to < 20%, High ≥ 20% 10-year risk

## B05 · BODY · `RetinaRows` · 20.0 s

Who is it for? Adults forty-five to seventy-nine who have never been diagnosed with this kind of artery disease, photographed on one of two specific cameras. It's prescription only: an extra input for clinicians. And the F D A summary is clear: it's not meant to replace the standard risk tools.

*On screen:* four rows: adults 45 to 79; no prior diagnosis of ASCVD; Topcon TRC-NW400 or Canon CR-2 AF camera; prescription use only; then the FDA summary quote: "The device is not intended to replace established cardiovascular risk assessment tools."

## B06 · BODY · `RetinaBars` · 22.4 s

Does it work? It was tested on four thousand six hundred and twenty-four adults from a long-running U S heart study called Mesa, followed for about nine years, with four hundred and six first events. In the low group, two point eight percent had a first event. Moderate, nine point seven. High, twenty point one. The groups sort people in the right order.

*On screen:* cohort: 4,624 adults aged 45 to 79 (MESA), 9.1 years mean follow-up, 406 first ASCVD events; three bars grow to the observed 10-year event rate by risk group: Low 2.8%, Moderate 9.7%, High 20.1%

## B07 · BODY · `RetinaLimits` · 25.0 s

But it isn't perfect. Its C index is point six nine five. On this scale, point five is a coin flip and one is perfect ranking. It also tends to overestimate risk, especially at the high end, while the American Heart Association's Prevent equations underestimated risk in the same people. And its performance in people with atrial fibrillation or heart failure hasn't been established.

*On screen:* a c-index scale from 0.5 (chance) to 1.0 (perfect); the marker moves to 0.695 (95% CI 0.671–0.718); a calibration axis around 1.0: Dr. Noon CVD 1.12–1.14 overestimates, AHA PREVENT 0.58–0.71 underestimates (n 3,868); "Not established in atrial fibrillation or heart failure."

## B08 · BODY · `RetinaBloom` · 24.5 s

Why could this bloom? Medi whale's C E O points out that retinal cameras are already in primary care clinics across the U S, used every day for diabetic eye exams. So one photo could also flag heart risk. And research is going further: a 2026 Wash U model predicted heart attack, stroke and kidney failure from retinal scans alone. That work is still experimental.

*On screen:* the Mediwhale CEO quote card; a drawn retina with spokes: 10-year heart risk (FDA-cleared); heart attack, stroke, kidney failure (research stage, dashed); "Research: WashU OCTCube-M, 3D retinal scans (OCT), Nature Biomedical Engineering, 24 April 2026"

## B09 · BODY · `RetinaRows` · 23.7 s

So how can you use this? If you're forty-five to seventy-nine and already get retinal photos, for example for diabetes, ask whether a heart-risk read is offered. It's new, so many clinics won't have it yet. If you're told low, that's lower, not zero: two point eight percent still had an event. And high means more checks with your doctor, like blood pressure and cholesterol, not a diagnosis.

*On screen:* three numbered steps: ask if a heart-risk read is offered (ages 45 to 79, still new); low is lower, not zero (2.8% in the low group still had a first event); high means more checks with your doctor; the FDA summary quote on further evaluation

## B10 · VERDICT · `ClaudeVerdictArtifact` · 19.2 s

Recap. A photo of your retina, plus age and sex, now gives an F D A cleared ten-year heart-risk group. In testing it sorted people in the right order, but it isn't perfect, and it errs on the high side. Use A I like this as a scaffold for your doctor, not a substitute. A clue from your eye, not a verdict.

*On screen:* recap artifact page headed "A clue from your eye, not a verdict."

## B11 · HANDOFF · `ClaudeComposerAsk` · 23.0 s

Your turn. Paste this into Claude: I'm, and then your age, and my clinic offers a retinal photo that estimates my ten-year heart risk. Without giving medical advice, explain what a low, moderate or high result would mean, what this test can't tell me, and three questions I should ask my doctor. Then watch two things: does it say low means lower, not zero? And do its questions send you back to your doctor?

*On screen:* Your Turn composer types the suggested prompt; two "look for" lines

## B12 · OUTRO · `ChannelTitleOutro` · 5.9 s

What Your Eyes Say About Your Heart. Humanitarians AI.

*On screen:* title-restate outro with the @HumanitariansAI handle in the Claude serif
