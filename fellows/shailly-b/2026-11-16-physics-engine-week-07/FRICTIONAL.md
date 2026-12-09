# Week 07 · 2026-11-16 to 2026-11-22 · Supporting the frontend's history page; sign-in captcha issue

*Written 2026-12-08, reconstructed from my commit history, dated findings log, plan of action and my chats with Claude. Not written at the time.*

**Planned:** 32 hours (plan Week 7: topic and trend charts, CSV export, alert on a spike in Unverified answers, tests). **Meetings:** Mon 16 Nov, Thu 19 Nov.

**Plan for this week:**

| Planned task | Status | Done in |
|---|---|---|
| Topic + trend charts | Not started | Week 09 |
| CSV export | Not started | Week 09 |
| Alert on a spike in Unverified answers | Not started | Week 09 |
| Tests | Not started | Week 09 |

This week was mostly support for the frontend lead's history page and guest access, which merged into main on 18 Nov.

## 1. What I worked on
- 17 Nov: the frontend lead asked for the database server key in chat. I didn't share it in chat; it belongs only on the server's settings.
- 18 Nov: sign-in on the project was blocked with "must have a captcha secret". I checked the actual setting through the sign-in service: captcha was off. The dashboard page kept showing it on (a browser autofill quirk). Turned the toggle off on the page and saved.
- 18 Nov: committed my frictional logs into the shared repository by mistake; the frontend lead removed them from main.
- 19 Nov: Thursday team meeting.
- 19–22 Nov: no further backend changes; the plan week 6–7 tasks moved to week 09.

## 2. What I tried, and what I expected
- Expected the captcha setting shown on the page to be the real one. It wasn't: the page showed a value the browser had filled in.

## 3. Where it resisted, and what I did next
- The captcha page wouldn't let me save. Checked the real value through the service first, then fixed the page.
- Personal logs in the repo: on 30 Nov I moved them out and added them to the ignore list.

## 4. What Claude or another person contributed — accepted, changed, rejected
- Claude helped diagnose the captcha issue and advised against sharing the key in chat. I made the changes on the dashboard.
- The frontend lead built the history page on my admin rules and removed my logs from main.

## 5. What I understand now, and what I still don't
- Secret keys go only into the server's settings, never into chat or code.
- Still open: week 6 and week 7 plan tasks (done in week 09).

## Evidence
- Commit: [51e40c6](https://github.com/jashshah127/humanitariansai/commit/51e40c6) logs added by mistake · [5124035](https://github.com/jashshah127/humanitariansai/commit/5124035) logs moved out of the repo (30 Nov)
