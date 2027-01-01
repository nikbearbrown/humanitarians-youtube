# Heet K.

**Agreement end date (per Fellows roster):** January 31, 2027

**Role:** AI Software Engineer  
**Project:** Medhavy  
**Project Manager:** [Jash S.](../jash-s/)  
**GitHub:** [@heetkanani](https://github.com/heetkanani)

- **Group:** Medhavy. PM [Jash S.](../jash-s/) from Week 16; [Clafacio L.](../clafacio-l/) Weeks 4–15.
- **Channel:** [youtube.com/@MedhavyAI](https://www.youtube.com/@MedhavyAI)
- **Shorts (all published video):** [youtube.com/@MedhavyAI/shorts](https://www.youtube.com/@MedhavyAI/shorts)
- **Weeks 26–27 batch:** [Quantum Computing & Information playlist](https://www.youtube.com/playlist?list=PLKuYyrSS61G0) — the 14 QC&I videos
- **Weeks 28–29 batch (Theme 2):** [Spin & Angular Momentum playlist](https://www.youtube.com/playlist?list=PLRJ4qYmMtFd0) — all 15 Shorts
- **Drive (renders):** [all weeks](https://drive.google.com/drive/folders/1f7r-1Iq3WEzqcWCu6B8TVNQvqt6fBLGo)
- **Kokoro voice:** `am_onyx` ("Onyx") — declared in every `claude-sri` beat sheet as `voice_kokoro`.
  See [voice note](#voice) below.
- **Reporting period covered here:** 17 Aug 2026 – 3 Jan 2027

## What this folder is

Two threads of Medhavy work, kept separate because they reached different states
at different times:

1. **Channel brand identity** — the Medhavy intro and outro stings, from first
   logo-reel passes through professor-confirmed final masters in 16:9, 9:16 and 4K.
2. **The `sri-explainer` skill** — a chapter-to-video explainer that narrates a
   Prof Sridhar textbook chapter in Sridhar's own written register, plus the two
   Quantum Mechanics Vol. 1 chapter videos built as its first real test.

Source, beat sheets, scene code and skill definitions live here. Rendered masters
live in Drive and are linked per week below, per the repo's
[GitHub-for-source / Drive-for-renders rule](../README.md#github-for-source-and-assets-drive-for-renders).

## Brand identity — Medhavy intros and outros

| Week | Work | Result | Evidence | Log |
|---|---|---|---|---|
| [17–30 Aug](./2026-08-17-medhavy-brand-intro/) | Logo reel and ident — intro stings | 16-logo reel, 80 beats, PNG tile-assembly build. First-pass intro set. | [drive](https://drive.google.com/drive/folders/1fZCmWm_aQgs1epDGp085T5Ucs0VcK7XK) · [beat sheet](./2026-08-17-medhavy-brand-intro/beat_sheet.json) · [scene code](./2026-08-17-medhavy-brand-intro/medhavy_logo_reel.py) | [log](./2026-08-17-medhavy-brand-intro/FRICTIONAL.md) |
| [31 Aug – 6 Sep](./2026-09-04-medhavy-brand-outro/) | Intros finalized; more outros created | **Intros professor-confirmed final.** Outros sent for review — not yet approved. | [drive](https://drive.google.com/drive/folders/15BtMVhwD9_A7J0Pt2pc2DHLcuF9RWxl7) | [log](./2026-09-04-medhavy-brand-outro/FRICTIONAL.md) |
| [7–13 Sep](./2026-09-11-intro-outro-final/) | Intro & outro both finalized | **Both professor-confirmed done**, set for use on the channel. Branding arc closed. | [drive](https://drive.google.com/drive/folders/1yKVBYPyQgFm5b8YU5RWBivLH2E-KP4Hy) | [log](./2026-09-11-intro-outro-final/FRICTIONAL.md) |
| [14–20 Sep](./2026-09-17-outro-formats-and-video-fix/) | Final outro in delivery formats; production-video fix | Outro delivered 16:9 + 9:16 + 4K, professor-confirmed. A not-visible video fixed, uploaded, and its link wired into the Medhavy codebase. | [drive](https://drive.google.com/drive/folders/1yKVBYPyQgFm5b8YU5RWBivLH2E-KP4Hy) · [the fixed video](https://www.youtube.com/watch?v=tnxC6LATugU) | [log](./2026-09-17-outro-formats-and-video-fix/FRICTIONAL.md) |
| [28 Sep – 4 Oct](./2026-10-01-intro-outro-brutalist-pass/) | Further intro/outro pass, built through the Brutalist skill + its `CLAUDE.md` | **Self-reviewed, held — not sent, not confirmed.** Does not supersede the Week 15 confirmed set. | [Addams journal](./2026-10-01-intro-outro-brutalist-pass/addams-week-18.html) · skill = `logo-motion` (existing) · [stings in use](https://www.youtube.com/shorts/byO4NcbLcXc) | [log](./2026-10-01-intro-outro-brutalist-pass/FRICTIONAL.md) |
| [5–11 Oct](./2026-10-01-intro-outro-brutalist-pass/) | Modified the held version to final and submitted it | **Professor-confirmed final.** Closes the intro/outro branding. Logged as an appended entry in the same folder. | skill = `logo-motion` (existing) · [stings in use](https://www.youtube.com/shorts/byO4NcbLcXc) | [log](./2026-10-01-intro-outro-brutalist-pass/FRICTIONAL.md) |
| [12–18 Oct](./2026-10-15-first-branded-videos/) | First content videos on the confirmed branding | Two new classical-mechanics Shorts, plus two earlier ones carrying the same intro/outro. **Published.** | [Sliding Puck](https://www.youtube.com/shorts/nJUA8plGrOQ) · [Anything Ever Move](https://www.youtube.com/shorts/e9wJXusS31g) | [log](./2026-10-15-first-branded-videos/FRICTIONAL.md) |
| [19–25 Oct](./2026-10-22-twenty-shorts-upload/) | **Twenty Shorts created and uploaded**, with [Varun N.](../varun-n/) | The pipeline at volume — 2 videos the previous week, 20 this one. **Published.** | [Shorts feed](https://www.youtube.com/@MedhavyAI/shorts) | [log](./2026-10-22-twenty-shorts-upload/FRICTIONAL.md) |
| [26 Oct – 1 Nov](./2026-10-29-video-repo-analysis/) | Analysed the 200+ video repository | Identified **Quantum Computing & Information** as the gap worth filling — derived from the corpus, not decided in discussion. No videos this week. | [what it produced](./2026-11-05-topic-videos-and-skill/) | [log](./2026-10-29-video-repo-analysis/FRICTIONAL.md) |
| [2–8 Nov](./2026-11-05-topic-videos-and-skill/) | First QC&I videos, and a skill to generate more | Output and capability in one week, 10 hrs each. **Both held — not shared, not confirmed.** | [folder](./2026-11-05-topic-videos-and-skill/) | [log](./2026-11-05-topic-videos-and-skill/FRICTIONAL.md) |
| [9–15 Nov](./2026-11-12-qci-videos-refined/) | 5 QC&I videos refined; skill continued | **Still in refinement and still held.** Refinement cost more than creation did — 11 hrs against 10. | [folder](./2026-11-12-qci-videos-refined/) | [log](./2026-11-12-qci-videos-refined/FRICTIONAL.md) |
| [16–22 Nov](./2026-11-19-catalogue-segregated-and-videos/) | Catalogue segregated into sections; 5 new videos; automation skill planned | **Segregation and videos professor-confirmed.** The prompt-to-video skill is planned, not built. | [folder](./2026-11-19-catalogue-segregated-and-videos/) | [log](./2026-11-19-catalogue-segregated-and-videos/FRICTIONAL.md) |
| [23–29 Nov](./2026-11-26-automation-skill-built/) | **Physics-topic automation skill built** — input the topic, get a video — plus ~7 QC&I videos | Skill and videos confirmed by the professor, verbally in the team sync. The Week 25 plan built in one week. | [Quantum Computing & Information playlist](https://www.youtube.com/playlist?list=PLKuYyrSS61G0) · [folder](./2026-11-26-automation-skill-built/) | [log](./2026-11-26-automation-skill-built/FRICTIONAL.md) |
| [30 Nov – 6 Dec](./2026-12-03-fourteen-shorts-published/) | ~7 more videos made using the skill; the 14-video batch uploaded | **Published.** Confirmed by the professor, verbally in the team sync. First production run of the new capability. | [Quantum Computing & Information playlist](https://www.youtube.com/playlist?list=PLKuYyrSS61G0) · [folder](./2026-12-03-fourteen-shorts-published/) | [log](./2026-12-03-fourteen-shorts-published/FRICTIONAL.md) |
| [7–13 Dec](./2026-12-10-spin-angular-momentum/) | **Spin & Angular Momentum** — a second topic through the automation skill; videos analysed, uploaded, and the skill refined on what the run showed | **Published and self-reviewed. No external confirmation claimed.** First week where output fed back into the tool. | [Spin & Angular Momentum playlist](https://www.youtube.com/playlist?list=PLRJ4qYmMtFd0) · [folder](./2026-12-10-spin-angular-momentum/) | [log](./2026-12-10-spin-angular-momentum/FRICTIONAL.md) |
| [14–20 Dec](./2026-12-17-theme2-complete-and-channel-data/) | **Theme 2 completed** — Shorts #11–15 in 4K, all 15 live · Theme 3 planned · `youtube-seo` run on 90 days of channel data | **Published and self-reviewed.** Two recommendations made, not acted on; one tool defect filed, not fixed. No external confirmation claimed. | [Spin & Angular Momentum playlist](https://www.youtube.com/playlist?list=PLRJ4qYmMtFd0) · [folder](./2026-12-17-theme2-complete-and-channel-data/) | [log](./2026-12-17-theme2-complete-and-channel-data/FRICTIONAL.md) |
| [21–27 Dec](./2026-12-24-faster-water-resequenced/) | **A format test on one video** — the Faster Water explainer re-cut: logo held readable, a "what you'll learn" beat, the phenomenon shown before the equation, a one-sentence recap · plus the team meeting on the channel's analytics | **Sent to the professor, not verified by him, and not published** — the live upload is still the original cut. One video, not fifteen: the format is tested before it is applied. | [the sequence, beat by beat](./2026-12-24-faster-water-resequenced/NOTES.md) · [the live original](https://www.youtube.com/shorts/P5afwrxSxrQ) · [folder](./2026-12-24-faster-water-resequenced/) | [log](./2026-12-24-faster-water-resequenced/FRICTIONAL.md) |
| [28 Dec – 3 Jan](./2026-12-31-channel-analytics-and-template/) | **YouTube analytics tool** (views by content) and **video template improvements** — both just started, in progress | **Positive feedback from the professor on the analytics work, not a final sign-off.** Template unreviewed. Nothing claimed as finished. | Nothing openable yet, both are unfinished · [folder](./2026-12-31-channel-analytics-and-template/) | [log](./2026-12-31-channel-analytics-and-template/FRICTIONAL.md) |

## `sri-explainer` — chapter-to-video skill

| Week | Work | Result | Evidence | Log |
|---|---|---|---|---|
| [17–30 Aug](./2026-08-24-sri-explainer-skill/) | Built the skill | Source contract (one chapter in), Sridhar register, two visual looks (cream/parchment and dark "Notebook"), GATE P before any audio spend. | [SKILL.md](./2026-08-24-sri-explainer-skill/SKILL.md) · [register reference](./2026-08-24-sri-explainer-skill/reference/prof-sridhar-style.md) · [Notebook look](./2026-08-24-sri-explainer-skill/reference/notebook-look.md) | [log](./2026-08-24-sri-explainer-skill/FRICTIONAL.md) |
| [31 Aug – 6 Sep](./2026-09-02-claude-sri-why-classical-physics-failed/) | Chapter 1 video — first real test build | 14 beats from `01-why-classical-physics-failed.md`. Rendered in both looks. | [drive](https://drive.google.com/drive/folders/15BtMVhwD9_A7J0Pt2pc2DHLcuF9RWxl7) · [beat sheet](./2026-09-02-claude-sri-why-classical-physics-failed/beat_sheet.json) | [log](./2026-09-02-claude-sri-why-classical-physics-failed/FRICTIONAL.md) |
| [31 Aug – 6 Sep](./2026-09-02-claude-sri-matter-waves/) | Chapter 2 video | 14 beats from `02-matter-waves.md`. Rendered in both looks. | [drive](https://drive.google.com/drive/folders/15BtMVhwD9_A7J0Pt2pc2DHLcuF9RWxl7) · [beat sheet](./2026-09-02-claude-sri-matter-waves/beat_sheet.json) | [log](./2026-09-02-claude-sri-matter-waves/FRICTIONAL.md) |
| [7–13 Sep](./2026-08-24-sri-explainer-skill/FRICTIONAL.md) | Skill finalized | **Professor-reviewed and confirmed; skill committed to GitHub.** First move from in-progress to delivered. | [SKILL.md](./2026-08-24-sri-explainer-skill/SKILL.md) | [log](./2026-08-24-sri-explainer-skill/FRICTIONAL.md) |

## Channel organization

| Week | Work | Result | Evidence | Log |
|---|---|---|---|---|
| [21–27 Sep](./2026-09-24-channel-reorganization/) | Channel cleanup and content plan | Unnecessary videos unlisted/removed — completed. Structure and content plan at **Phase 1**, self-directed, not externally reviewed. | [Addams journal](./2026-09-24-channel-reorganization/addams-week-17.html) · [3 unlisted videos named](./2026-09-24-channel-reorganization/#what-was-unlisted) | [log](./2026-09-24-channel-reorganization/FRICTIONAL.md) |
| [28 Sep – 4 Oct](./2026-09-24-channel-reorganization/) | Content-type planning continued | Still **Phase 1, in progress** after a second week. Self-directed, not finalized, not reviewed. Logged as an appended entry in the same folder, not a new one. | [Addams journal](./2026-10-01-intro-outro-brutalist-pass/addams-week-18.html) · the plan itself still unwritten | [log](./2026-09-24-channel-reorganization/FRICTIONAL.md) |
| [5–11 Oct](./2026-10-08-youtube-video-suggestions/) | A few new YouTube video suggestions | First concrete content proposals. Never written down — two of them became videos the following week. | the [two videos](./2026-10-15-first-branded-videos/) they turned into | [log](./2026-10-08-youtube-video-suggestions/FRICTIONAL.md) |
| [12–18 Oct](./2026-10-15-collaborative-video-plan/) | Channel curated and gaps filled, with [Varun N.](../varun-n/) | Unwanted videos deleted, the rest kept, missing ones made. **Enacted, not written** — no plan document exists. Not solely my work. | the [channel](https://www.youtube.com/@MedhavyAI) as it now stands | [log](./2026-10-15-collaborative-video-plan/FRICTIONAL.md) |

## Voice

The `claude-sri` beat sheets declare `engine: kokoro`, `voice_kokoro: am_onyx`
— the male Kokoro voice, and the only male voice the brutalist toolkit's
`generate_audio_kokoro.py` ships. `sri-explainer` reuses it from `claude-liam`
as an interim default; Prof Sridhar does not yet have a voice of his own, which
would mean extending `ALLOWED_VOICES` first. That has not been done.

Honest exception: the Medhavy logo-reel beat sheet carries an ElevenLabs
`voice_id`, not a Kokoro voice — the brand stings predate the Kokoro-only rule.
Recorded as-is rather than retro-edited.

## Weekly submission format (from Week 27, 30 Nov 2026)

From the week of 30 Nov – 6 Dec 2026 onward, each week's folder README is the
dated weekly report and carries all of the following at the top:

1. A **dated report** under my name — Heet K.
2. **Project** (Medhavy) and **Project Manager** ([Jash S.](../jash-s/)).
3. **What I did that week**, with **links to the actual work** — a pull request
   diff, a file, a deliverable, or a published video — not descriptions alone.
4. **Presentation slides**, or an explicit note on presentation. My work is
   published YouTube video rather than slide material, so I do not present it
   to the group — it is reviewed with the professor in the weekly team meeting,
   and the videos themselves are the deliverable. Each week states this rather
   than leaving the field blank.
5. The Shorts link, [youtube.com/@MedhavyAI/shorts](https://www.youtube.com/@MedhavyAI/shorts),
   where all published video is uploaded.

[Week 27](./2026-12-03-fourteen-shorts-published/) is the first week in this
format. Earlier folders carry items 2, 3 and 5; items 1 and 4 begin at Week 27
and are not backdated onto weeks they did not apply to.

## Hours and renewal

- [Weekly hours](HOURS.md)
- [Renewal request](RENEWAL.md)

## Scope and notes

- **Period.** This package covers 17 Aug 2026 – 3 Jan 2027 (Weeks 14–31). Weeks 4–11 are
  referenced in the weekly reports but predate it.
- **Attribution.** The Week 18–20 reports credit "the skill I created" for the branding.
  The skill is [`logo-motion`](./2026-10-01-intro-outro-brutalist-pass/#attribution--correcting-the-weekly-reports),
  an existing brutalist.art skill. The one skill authored here is
  [`sri-explainer`](./2026-08-24-sri-explainer-skill/). The intro and outro are my own work;
  the two Week 20 content videos were made jointly with [Varun N.](../varun-n/).
  The Week 30 report repeats the pattern — it credits the Brutalist tool and the
  automation skill for a re-cut built by a purpose-written script. Corrected in
  [that week's folder](./2026-12-24-faster-water-resequenced/#attribution--correcting-this-weeks-addams-report).
- **`Medhavy_Cancer_Tutorial_1_4K.mp4`** (Drive, 185.7 MB) is
  [Cancer Biology and Therapeutics – Guided Tutorial](https://www.youtube.com/watch?v=tnxC6LATugU),
  the video fixed in [Week 16](./2026-09-17-outro-formats-and-video-fix/).
- **Dating.** Frictional entries written later than the week they describe say so at the top,
  per the [fellows standard](https://www.humanitarians.ai/fellows). Entries are appended, never
  rewritten; where a later entry corrects an earlier one, both stand.
- **The physics-topic automation skill is still in progress.** Built in
  [Week 26](./2026-11-26-automation-skill-built/), used in
  [Week 27](./2026-12-03-fourteen-shorts-published/), refined in
  [Week 28](./2026-12-10-spin-angular-momentum/) and still being worked on. It
  is described across those folders rather than committed as a `SKILL.md`,
  because it has not settled yet; it goes into the tree as a file, the way
  [`sri-explainer`](./2026-08-24-sri-explainer-skill/SKILL.md) did, once it has.
- **Confirmations** are as reported by the volunteer.

Each work folder states what it holds and what it does not.
