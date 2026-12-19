# Medhavy 2.0 — study notes

*Study done Dec 7–11, 2026 (week 5); notes written Dec 19, 2026. Source repositories are private; these are my own summaries.*

## What Medhavy is today
- Medhavy is a set of online science textbooks with an AI tutor.
- A central Hub handles login, access and classes.
- Each textbook runs as its own app: cancer, quantum, electron microscopy, physics. The cancer, quantum and physics books include an AI tutor.

## Goals of Medhavy 2.0
1. **Platform cleanup:** keep accounts, the tutor, memory and analytics working, on a cleaner and safer foundation.
2. **Easy publishing:** today a textbook update needs Git and a technical operator. The goal is that an author edits a chapter in a web page, a reviewer approves it, and it goes live with no Git knowledge needed.
3. **New learning features:** Quiz Me, Case Study, Glimmer (guided reasoning practice), Blueprint (a textbook-planning tool for professors), and per-student mastery tracking.
4. **Lower-cost pilot:** run a pilot on a backend that costs less than the current AWS setup.

## How 2.5 relates
Medhavy 2.5 is the full 2.0 platform plus an MCP interface, so AI agents can find and retrieve book content and teaching materials. This is the part closest to my role.

## Work plan
| Phase | Focus |
| --- | --- |
| 0 | Document existing services and operations |
| 1 | Make releases safe: review gates, automatic content checks, the tested version is the live version, working rollback |
| 2 | Build the publishing system: pilot on one textbook, then the editing site, review flow and publish step, then migrate books one at a time |
| 3 | Learning features, starting with defining the ones that are not yet specified |

There is also a separate track for LMS (Canvas) single sign-on, so students can open a textbook from Canvas without making a new account.

**Why this order:** publishing is the most urgent need and doesn't depend on the features. Safety checks come before automated publishing, because a process should be reversible before it's automated. Undefined features wait until someone specifies them.

## Open questions
- What exactly do Quiz Me, Case Study and mastery tracking do? (not yet defined)
- How will the 2.5 MCP interface expose content once publishing moves to the new system?
