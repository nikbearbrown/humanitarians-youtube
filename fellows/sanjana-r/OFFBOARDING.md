# Offboarding Report — Sanjana Rao

**Project Manager, YouTube Content and Automation, Humanitarians AI**
Prepared December 9, 2026 · Last day December 11, 2026

## 1. Summary

I served as Project Manager for YouTube Content at Humanitarians AI from August 2026
through December 11, 2026. During this period I ran the fellow video review and publishing
pipeline, authored seven original video essays, onboarded 14 volunteers across content
review and automation workstreams, and initiated two engineering projects aimed at
automating the pre- and post-review stages of the publishing pipeline. This report
summarizes the current state of the team, active workstreams, open items, and recommended
handover actions for whoever picks up the role.

## 2. Role Scope

The role covered two tracks.

- **Content and operations.** Quality assurance on fellow video submissions against the
  publishing standards (4K resolution, 16:9 and 9:16 formats, Brutalist compliance, intro
  line, knowledge takeaway), playlist organization on the HAI YouTube channel, coordination
  with Prof. Brown and Prof. Nina on content direction, and weekly communication with 14
  volunteers.
- **Automation leadership.** Scoping, proposing, and overseeing engineering work to
  streamline the pre- and post-review publishing pipeline, including resolution checking,
  video upload automation, and fellow notification systems.

## 3. Team and Current Assignments

Thirteen volunteers currently report to me. All have been notified of the transition and
asked to raise any access or handover needs before Friday, December 11.

**YouTube Post-Review Automation Team**
- **Akshay Chavan** — building fellow notification automation for post-publish emails.
- **Jainil Shah** — co-leading with Akshay on the notification pipeline. Blocker on the
  fellow dataset; pivot to name and email only in progress.

**YouTube Pre-Review Automation Team**
- **Vikhyat Raghumanda** — built the 4K resolution checker; currently scoping video upload
  automation.
- **Likhith Reddy Rechintala** — co-leading with Vikhyat on upload automation; AppScript
  setup pending.

**Content Review and Project-Assigned Fellows**
- **Usha Sharma** — reviews videos for The Raman Effect; personal research on Quantifying
  Uncertainty and Confidence in Environmental ESG Analysis using AI.
- **Boopesh Mohanraj** — reviews videos for the AI+1 team; personal research on AI in Finance.
- **Ritik Bompilwar** — assigned directly to Prof. Nina and Prof. Brown.
- **Deepa Shenoy** — reviews and uploads videos for the Mycroft project.
- **Rohan Devre** — assigned to Prof. Nina and Prof. Brown; also reviews and uploads videos
  for the Madison project. Recently introduced to Prof. Nina for agent-build work in the spring.
- **Anant Soni** — reviews and uploads videos for the RL Environment project.
- **Harshitha Naren Nimbal** — UI/UX Designer working on a personal project.
- **Sanjiv MC** — AI+1 project; researching Transformers, LLMs, RAG, and AI Agents.
- **Gomathy Selvamuthiah** — Mycroft insider-trading signal agent and Brutalist videos.
- **Keya Goswami** — Software Engineer working on her personal project.

## 4. Active Workstreams and Status

### 4.1 Post-Review Notification Pipeline
- **Owners:** Akshay Chavan and Jainil Shah.
- **Goal:** auto-notify fellows via email when their video is published on the HAI YouTube channel.
- **Status:** Version 2 proposal delivered to Prof. Brown. Blocked on the HR fellow roster;
  pivot underway to work with name and email only.
- **Open requests:** YouTube Data API and Gmail API permissions; access to the HAI YouTube
  Gmail account for sending notifications; and a sender-address decision.
- **Next step:** launch Phase 1 manual video register in Google Sheets.

### 4.2 Pre-Review Auto YouTube Upload Automation
- **Owners:** Vikhyat Raghumanda and Likhith Reddy Rechintala.
- **Goal:** automate the YouTube upload flow once videos pass QC, building on Vikhyat's 4K checker.
- **Status:** 4K checker — all done and in production. Links:
  - 4K Checker sheet: https://docs.google.com/spreadsheets/d/1OcMZt_HDlwRGnY21GvfwG4OzdZ0E3IJWrsV68v15CmY/edit?gid=0#gid=0
  - 4K Checker AppScript: https://script.google.com/home/projects/1eIkFIKVe8Gv_YpP_JL39lCtJNORZuUY_YQqRXi4n89g56ZNDQbm90e6Z/edit
  - YouTube Auto-Upload AppScript: https://script.google.com/home/projects/1Lhlqkocbe7i3oTn13D2iiCaf4lgFE16JZWCpBOE6MDa4ny5WgAKeYVAq/edit
  - YouTube Auto-Upload sheet: https://docs.google.com/spreadsheets/d/1tZH5O-liOAdFda4r6ATufkSmxWj2j7RzH2T8eminndM/edit?gid=0#gid=0
- **Next step:** planned sync with Akshay and Jainil to align data flows between the two pipelines.

## 5. Open Items for the Incoming PM

- Confirm with Prof. Brown who owns the two automation workstreams going forward.
- Follow up with HR and PMs on completing the fellow roster sheet.
- Review the backlog of fellow video submissions pending QC.
- Confirm the sender email for notification automation.
- Confirm the cadence for weekly presentations referenced in Prof. Brown's recent email, and
  clarify whether this applies to all fellows or only project-assigned ones.
- Request YouTube channel-manager access and YouTube humanitarians.ai email access.

## 6. Access, Tools, and Documentation

Access I currently hold that will need to be transitioned:
- YouTube Studio access for the Humanitarians AI channel.
- Shared Google Drive folders for fellow video submissions.
- Tracking sheet for PM reviews.
- Google Apps Script project linked to the notification pipeline.
- Write access to github.com/nikbearbrown/humanitarians-youtube.
- Access to communication threads with each of the 13 volunteers above.

Key documents created during my tenure:
- YouTube Video Submission and Review Process document.
- YouTube Pipeline Automation Proposal, Version 2.
- Fellow README and work folders: https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/sanjana-r

## 7. Recommended Actions Before Transition

- Join Prof. Brown's office hours this week to align on the successor PM for each volunteer.
- All attached work documents are in the YouTube HAI Drive:
  - Fellows Video Upload: https://drive.google.com/drive/folders/1yf3ZJ9NfDJvdDAiuPiWEwKDjdkQMEh0g
  - Video Reviews tracking sheet: https://docs.google.com/spreadsheets/d/1ovAQ1N19bqlFgjhSuC8Aw4wnvSKzbTsFxt5qtOYzaY4/edit?gid=1508720866#gid=1508720866
  - YouTube 4K Checker AppScript: https://script.google.com/home/projects/1eIkFIKVe8Gv_YpP_JL39lCtJNORZuUY_YQqRXi4n89g56ZNDQbm90e6Z/edit
  - YouTube Auto-Upload AppScript: https://script.google.com/home/projects/1Lhlqkocbe7i3oTn13D2iiCaf4lgFE16JZWCpBOE6MDa4ny5WgAKeYVAq/edit
  - YouTube Auto-Upload sheet: https://docs.google.com/spreadsheets/d/1tZH5O-liOAdFda4r6ATufkSmxWj2j7RzH2T8eminndM/edit?gid=0#gid=0
  - YouTube 4K Checker sheet: https://docs.google.com/spreadsheets/d/1OcMZt_HDlwRGnY21GvfwG4OzdZ0E3IJWrsV68v15CmY/edit?gid=0#gid=0
- **YouTube HAI Gmail:** youtube@humanitarians.ai — *credentials are shared privately with
  Prof. Brown / HR, not stored in this public repository. Ask Prof. Brown for access.*

## 8. Acknowledgments

Thank you to Prof. Nik Bear Brown and Prof. Nina for the opportunity and the mentorship
throughout this role. Thank you to Cole for the operational support on onboarding,
offboarding, and every question in between. And thank you to the volunteers for their trust,
energy, and patience as we built the YouTube team from the ground up over the past four months.

I remain reachable for any handover questions after December 11.
