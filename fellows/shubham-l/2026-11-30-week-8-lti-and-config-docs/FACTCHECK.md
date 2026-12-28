# FACTCHECK — Week 8: Documenting Medhavy's LTI Code

Every on-screen and spoken claim, traced to its source. Medhavy paths are relative to `~/Desktop/medhavy/medhavi-hub`. Code outputs are copied verbatim from `code/*.out.txt`.

## B00 · ASK
- Source: bookend (no factual claim beyond the film summary)
- Narration: Hi, I am Shubham L. and this video is about the week I audited the Medhavy docs against the code and documented the L T I and configuration work. The voice you're hearing is Liam, an A I narrator, reading my script. Week eight was documentation week on medhavi-hub.

## B01 · BLUF
- Source: bookend (no factual claim beyond the film summary)
- Narration: I thought writing docs meant describing the code. It really means reading it closely. Documenting every L T I route meant opening each one, and that is how we found four problems that need code fixes, not just words.

## B02 · FRAMEWORK
- Source: medhavi-hub: git show --stat 24c74d6 (branch docs/lti-and-config-reference, PR #30)
- Narration: Here's the main change. Four files, two hundred fifty-five lines, all documentation. Two new reference docs, nineteen missing variables added to the example env file as placeholders, and a README note pointing to the new docs. It merged into the development branch on December fourth, as pull request thirty.

## B03 · MECHANISM
- Source: audit of docs vs code on origin/main and origin/development, 2026-12-04
- Narration: First I compared every doc with the code. Main was in good shape: its routes, variables and tables are all in the developer guide, apart from two broken links and stale deploy notes. I've committed that fix, and its pull request into main is next. Development was the real gap. The L T I and Canvas work added thirteen routes, and five of them appeared in no doc at all.

## B04 · WORKED_EXAMPLE
- Source: docs/lti-reference.md and docs/configuration-reference.md (origin/development)
- Narration: The L T I reference covers all thirteen routes and how each one is protected, the three L T I versions, eleven tables, the env vars and the scripts. The configuration reference lists every variable and what happens when it's missing, every script, the migration order and the deploy workflows. And one more piece of good news: last week's pilot isolation rule merged into main on November twenty-ninth.

## B05 · FALSIFIABILITY
- Source: docs/lti-reference.md, Known issues 1–4 (found by reading code; nothing run live)
- Narration: Reading every route turned up four problems that documentation can't fix. The most urgent: a test route needs no login and hands back a working textbook token, and it's probably reachable on the dev site. Self-registration has no approval step. Private keys are stored in plain text. And one admin route checks the wrong kind of session. We found these by reading the code. Nothing was tested against a live service.

## B06 · VERDICT
- Source: bookend (no factual claim beyond the film summary)
- Narration: Week eight. Pull request thirty added the L T I and configuration references to development. Five of thirteen routes had no doc and nineteen variables were missing. Reading closely found four issues that need code, starting with the open test route. Next, the docs fix for main, and a plan for those fixes.

## B07 · YOUR_TURN
- Source: bookend (no factual claim beyond the film summary)
- Narration: Your turn. Give Claude your project's routes and docs, and ask for every route: its method, who can call it, how it's protected, and whether any doc mentions it. Then ask it to flag anything that needs no login. Open each flagged route yourself before you believe it.

## B08 · OUTRO
- Source: bookend (no factual claim beyond the film summary)
- Narration: That was Week 8: Documenting Medhavy's LTI Code. Shubham L., for Humanitarians A I. Thanks for watching.

## Limits stated in the film
- Claims are limited to what the cited files say; opinions are labelled as proposals on screen.
